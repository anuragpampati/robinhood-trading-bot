"""
Main signal runner — scans full S&P 500 + NASDAQ 100 universe.

Usage:
    python -m strategy.run            # full universe scan
    python -m strategy.run --quick   # watchlist only (5 tickers, fast)
"""

import json
import os
import sys
from datetime import datetime, timezone
from tabulate import tabulate

from .market_data import fetch_all_watchlist, fetch_all_from_cache, is_market_open, in_trade_window
from .indicators import compute_all
from .signals import generate_signal
from .net_buy import run_net_buy_scan, NetBuySignal, BUY_SURGE_MIN
from .risk import risk_summary
from .universe import full_universe
from .circuit_breaker import check as check_kill_switch
from .config import (
    WATCHLIST, TOTAL_CAPITAL, CASH_BUFFER, TRADEABLE_CAPITAL, MARKET_REGIME_RSI_MIN,
    BEARISH_EMA_SIZE_FRACTION, FIB_TARGETS, SECTOR_GROUPS, MIN_TRADE_SIZE,
    ATR_VOLATILITY_THRESHOLD, REGIME_TREND_DAYS, SURGE_ENABLED,
)
# RL filter REMOVED from the live path 2026-11-29. It was declared disabled
# 2026-11-06 in CLAUDE.md / equity_prompt.txt after boosted trades showed a
# 23% win rate vs 67% unboosted, but run.py kept importing rl_agent and
# publishing rl_action/rl_confidence into signals.json, and the local
# auto_trade.sh prompt never said to ignore them. Do not re-wire this without
# a retrained, validated model and an explicit human decision. The JSON
# fields are still emitted (always null) for dashboard compatibility.
_RL_LIVE = False

# Default is now the curated watchlist (--quick). The full-universe scan was
# backtested at -4.8% vs +5.9% for the watchlist over the same 90d window
# (CLAUDE.md, 2026-09-15) and was kept only by explicit choice at the time;
# the 2026-11-29 fix restores the better-tested default. Pass --full to opt
# back into the S&P 500 + NASDAQ-100 scan.
QUICK_MODE = "--full" not in sys.argv

# --from-cache <path>: use pre-fetched Robinhood historicals instead of yfinance
_CACHE_FILE = None
for _i, _arg in enumerate(sys.argv):
    if _arg == "--from-cache" and _i + 1 < len(sys.argv):
        _CACHE_FILE = sys.argv[_i + 1]
        break


def _merged_action(rsi_action: str, nb_action: str) -> str:
    if rsi_action == nb_action:
        return rsi_action
    if rsi_action != "HOLD":
        return rsi_action
    return nb_action


def _nb_buy_blocked(ticker: str, rs) -> bool:
    """Guards for a BUY that comes from the net-buy strategy alone.

    _merged_action() lets a net-buy BUY override an RSI HOLD -- including
    HOLDs that are actually safety suppressions ("ATR too high", "own EMA
    trend BEARISH / falling knife"). Before 2026-12-04 those guards only
    bound the RSI strategy, so the riskiest names could re-enter through
    the net-buy side door. A net-buy-only BUY is now blocked when the
    ticker's own EMA trend is BEARISH or its ATR%% exceeds the volatility
    gate -- the same two guards the RSI path enforces. SPY exempt (it is
    the regime anchor), mirroring generate_signal().
    """
    if rs is None or ticker == "SPY":
        return False
    return rs.ema_trend == "BEARISH" or rs.atr_pct > ATR_VOLATILITY_THRESHOLD


def _surge_eligible(nb, rs) -> bool:
    """Surge-entry gate (tightened 2026-12-04).

    Previously a surge candidate needed only EMA BULLISH -- it bypassed the
    ATR volatility gate entirely, so the Dec 3-4 live surge buys (AMKR,
    NBIS) entered names at ~4-6% ATR that the RSI strategy would have
    skipped as too volatile, and both stopped out at -7.6% / -11.8%. It
    could also fire while the ticker's own RSI signal was SELL (overbought)
    -- buying the exact condition the SELL rules exit on. Now: EMA BULLISH,
    ATR within the gate, and the RSI signal must not be SELL.
    """
    if rs is None:
        return False
    return (nb.buy_surge_pct >= BUY_SURGE_MIN and nb.net_buy_d3 > 0
            and rs.ema_trend == "BULLISH"
            and rs.atr_pct <= ATR_VOLATILITY_THRESHOLD
            and rs.action != "SELL")


def _regime_bearish(spy_hourly_df) -> tuple[bool, float, float]:
    """Market-regime anchor: SPY daily close vs its REGIME_TREND_DAYS EMA.

    Replaces the old check against the 'ema200' column, which is a
    200-period EMA *on hourly bars* (~30 trading days) despite the
    200-day name -- it flipped the account into the halved-size / 3-of-3
    regime far more often than a real 200-day trend would, and had been
    near-continuously 'bearish' since late Oct 2026. Daily bars are
    resampled from the hourly series so this works identically for the
    yfinance path and the Robinhood cache path. (Crypto's BTC anchor in
    crypto_engine.py is a true 200-day EMA on daily bars and is unchanged.)
    """
    daily = spy_hourly_df["close"].resample("D").last().dropna()
    if len(daily) < 10:
        return False, float(daily.iloc[-1]) if len(daily) else 0.0, 0.0
    ema = daily.ewm(span=REGIME_TREND_DAYS, adjust=False).mean()
    close_now, ema_now = float(daily.iloc[-1]), float(ema.iloc[-1])
    return close_now < ema_now, close_now, ema_now


def run_analysis() -> dict:
    market_open = is_market_open()
    tradeable_window = in_trade_window()
    timestamp = datetime.now(timezone.utc).isoformat()
    mode = "QUICK (curated watchlist, default)" if QUICK_MODE else "FULL UNIVERSE (S&P 500 + NASDAQ 100, --full)"
    trading_allowed, halt_reason = check_kill_switch()

    print(f"\n{'='*65}")
    print(f"  Robinhood Agentic Trading Signal Report")
    print(f"  {timestamp}")
    print(f"  Mode        : {mode}")
    print(f"  Market open : {market_open}")
    print(f"{'='*65}\n")

    if not market_open:
        print("[INFO] Market is currently closed. No trades will be placed.\n")
    elif not tradeable_window:
        print("[INFO] Within 30 min of open/close (volatile window) — BUYs suppressed below,")
        print("       existing positions may still be sold.\n")

    if not trading_allowed:
        print(f"{'!'*65}")
        print(f"  TRADING HALTED — {halt_reason}")
        print(f"  New BUYs are suppressed below. Existing positions may still")
        print(f"  be sold (stop-loss / take-profit / SELL signal still apply).")
        print(f"{'!'*65}\n")

    # ── Determine universe ────────────────────────────────────────────────────
    if QUICK_MODE:
        universe = WATCHLIST
        print(f"[1/4] Using watchlist ({len(universe)} tickers)...")
    else:
        print("[1/4] Fetching full stock universe (S&P 500 + NASDAQ 100)...")
        universe = full_universe()
        print(f"      {len(universe)} tickers loaded.\n")

    # ── Strategy 1: RSI + BB + EMA ────────────────────────────────────────────
    # Always includes WATCHLIST (SPY/QQQ/IWM live there, needed for the regime
    # filter below) union'd with `universe` -- in quick mode universe==WATCHLIST
    # so this is a no-op; in full mode this was the bug: RSI signals used to be
    # computed on WATCHLIST only even in "full universe" mode, while Strategy 2
    # (below) correctly scanned the whole universe. Now both do.
    fetch_universe = list(dict.fromkeys(WATCHLIST + universe))
    if _CACHE_FILE:
        print(f"[2/4] Loading watchlist data from cache: {_CACHE_FILE}")
        data_map = fetch_all_from_cache(_CACHE_FILE)
        if QUICK_MODE:
            # Defense in depth (2026-12-01): the cache may contain the full
            # ~543-symbol fetch, but quick mode must only ever signal on the
            # curated watchlist. Before this filter, RSI signals were computed
            # for every cached symbol and non-watchlist names could become
            # actionable BUYs in "quick" runs.
            keep = set(fetch_universe) | {"SPY"}
            dropped = len(data_map) - len(keep & set(data_map))
            data_map = {t: df for t, df in data_map.items() if t in keep}
            if dropped:
                print(f"      Quick mode: ignored {dropped} non-watchlist symbols from cache.")
    else:
        print(f"[2/4] Computing RSI / BB / EMA on {len(fetch_universe)} tickers...")
        data_map = fetch_all_watchlist(fetch_universe)
    rsi_signals = {}

    # Compute SPY first to determine market regime
    spy_rsi = None
    market_bearish_ema = False
    if "SPY" in data_map:
        try:
            spy_df = compute_all(data_map["SPY"])
            spy_sig = generate_signal("SPY", spy_df)
            rsi_signals["SPY"] = spy_sig
            spy_rsi = spy_sig.rsi
            market_bearish_ema, spy_close, spy_regime_ema = _regime_bearish(data_map["SPY"])
            regime_tag = f"BEARISH (SPY below {REGIME_TREND_DAYS}-day EMA)" if market_bearish_ema else f"BULLISH (SPY above {REGIME_TREND_DAYS}-day EMA)"
            print(f"  [REGIME] SPY ${spy_close:.2f} vs {REGIME_TREND_DAYS}-day EMA ${spy_regime_ema:.2f} → {regime_tag}")
            if market_bearish_ema:
                print(f"  [REGIME] Position size halved, 3/3 confidence required")
        except Exception as exc:
            print(f"  [WARN] SPY: {exc}")

    market_bearish = spy_rsi is not None and spy_rsi < MARKET_REGIME_RSI_MIN
    if market_bearish:
        print(f"  [REGIME] SPY RSI={spy_rsi:.1f} < {MARKET_REGIME_RSI_MIN} — BUY signals suppressed on individual stocks")

    for ticker, df in data_map.items():
        if ticker == "SPY":
            continue  # already computed above
        try:
            df_ind = compute_all(df)
            # SPY itself is always evaluated without the regime filter
            suppress = market_bearish
            rsi_signals[ticker] = generate_signal(ticker, df_ind, market_bearish=suppress,
                                                  market_bearish_ema=market_bearish_ema)
        except Exception as exc:
            print(f"  [WARN] {ticker}: {exc}")

    # ── Strategy 2: Net Buy Trend scan on full universe ───────────────────────
    print(f"[3/4] Scanning 3-day net buy trends across {len(universe)} tickers...")
    nb_results = run_net_buy_scan(universe, verbose=True,
                                  data_cache=data_map if _CACHE_FILE else None)
    nb_by_ticker = {s.ticker: s for s in nb_results}

    print("\n[4/4] Building report...\n")

    # ── RL predictions ────────────────────────────────────────────────────────
    regime_label = "bearish_ema" if market_bearish_ema else "normal"
    rl_preds: dict[str, tuple[str, float]] = {}
    rl_stats_payload: dict = {"live": _RL_LIVE, "states": 0, "training_samples": 0}
    if _RL_LIVE:
        try:
            from pathlib import Path as _P
            import json as _j
            _q = _P("logs/q_table.json")
            _dt = _P("logs/rl_training_data.jsonl")
            if _q.exists():
                rl_stats_payload["states"] = len(_j.loads(_q.read_text()))
            if _dt.exists():
                rl_stats_payload["training_samples"] = sum(1 for _ in _dt.open())
        except Exception:
            pass
        for ticker, s in rsi_signals.items():
            obs = {
                "rsi": s.rsi, "ema_trend": s.ema_trend, "bb_signal": s.bb_signal,
                "vol_ratio": round(1.0 + (s.confidence - 1) * 0.3, 2),
                "atr_pct": s.atr_pct, "regime": regime_label,
            }
            try:
                act, conf = _rl_predict(obs)
                if act is not None:
                    rl_preds[ticker] = (act, conf)
            except Exception:
                pass

    # ── Table 1: RSI signals on watchlist ─────────────────────────────────────
    print("STRATEGY 1 — RSI + BB + EMA  [watchlist]")
    rows1 = []
    for s in rsi_signals.values():
        rows1.append([s.ticker, s.action, f"${s.price:.2f}",
                      f"{s.rsi:.1f}", s.ema_trend, s.bb_signal,
                      f"{s.confidence}/3", f"{s.atr_pct:.1%}"])
    print(tabulate(rows1,
                   headers=["Ticker", "Action", "Price", "RSI", "EMA", "BB", "Conf", "ATR%"],
                   tablefmt="rounded_outline"))

    # ── Table 2: Top Net Buy signals from full universe ───────────────────────
    buy_signals  = [s for s in nb_results if s.action == "BUY"]
    sell_signals = [s for s in nb_results if s.action == "SELL"]

    print(f"\nSTRATEGY 2 — 3-Day Net Buy Trend  [{len(universe)} stocks scanned]")
    print(f"  Top BUY candidates ({len(buy_signals)} found, showing top 15):")
    rows2 = []
    for s in buy_signals[:15]:
        rows2.append([
            s.ticker, f"${s.price:.2f}",
            f"{s.net_buy_d1/1e6:.1f}M",
            f"{s.net_buy_d2/1e6:.1f}M",
            f"{s.net_buy_d3/1e6:.1f}M",
            f"{s.trend_days}d",
            "↑" if s.obv_slope > 0 else "↓",
            f"{s.score:.1f}",
        ])
    print(tabulate(rows2,
                   headers=["Ticker", "Price", "NetBuy D-2", "NetBuy D-1", "NetBuy D0", "Streak", "OBV", "Score"],
                   tablefmt="rounded_outline"))

    if sell_signals:
        print(f"\n  SELL signals from full universe ({len(sell_signals)} found):")
        rows3 = []
        for s in sell_signals[:10]:
            rows3.append([
                s.ticker, f"${s.price:.2f}",
                f"{s.net_buy_d2/1e6:.1f}M → {s.net_buy_d3/1e6:.1f}M",
                "↓", f"{s.score:.1f}",
            ])
        print(tabulate(rows3,
                       headers=["Ticker", "Price", "NetBuy D-1 → D0", "OBV", "Score"],
                       tablefmt="rounded_outline"))

    # ── Combined actionable signals ───────────────────────────────────────────
    print("\n── COMBINED Actionable Signals ──")
    actionable = []
    all_tickers = set(rsi_signals) | set(nb_by_ticker)
    for ticker in all_tickers:
        rs = rsi_signals.get(ticker)
        nb = nb_by_ticker.get(ticker)
        rsi_act = rs.action if rs else "HOLD"
        nb_act  = nb.action if nb else "HOLD"
        merged  = _merged_action(rsi_act, nb_act)
        both_agree = rsi_act == nb_act and rsi_act != "HOLD"
        if merged == "BUY" and rsi_act != "BUY" and _nb_buy_blocked(ticker, rs):
            continue  # net-buy side door closed: BEARISH own-trend or ATR over gate
        if merged in ("BUY", "SELL"):
            price = rs.price if rs else (nb.price if nb else 0)
            tag = "STRONG" if both_agree else "MODERATE"
            actionable.append((ticker, merged, price, tag, rs, nb))

    # (Removed 2026-11-29: a second loop re-appended net-buy-only tickers
    # that the loop above already added via all_tickers, duplicating them.)

    # Per-position cap restored 2026-11-29 (reverses the 2026-09-27 no-cap
    # decision, at the user's direction to fix critical defects): no single
    # position may exceed MAX_POSITION_SIZE_USD, however strong the signal.
    # Preview figures only -- the executing agent recomputes from *live*
    # buying_power, applying the same cap (see instructions block below).
    from .config import MAX_POSITION_SIZE_USD
    strong_amt   = min(TRADEABLE_CAPITAL, MAX_POSITION_SIZE_USD)
    moderate_amt = max(MIN_TRADE_SIZE, min(round(TRADEABLE_CAPITAL * 0.5, 2), MAX_POSITION_SIZE_USD))

    buy_gate_open = trading_allowed and tradeable_window

    if not actionable:
        print("  No actionable signals right now. HOLD all positions.")
    else:
        for ticker, action, price, tag, rs, nb in actionable:
            if action == "BUY" and not buy_gate_open:
                continue  # kill switch or open/close buffer active — SELL-side info below still prints
            print(f"\n  [{tag}] {action} {ticker} @ ${price:.2f}")
            if rs and rs.action == action:
                print(f"    RSI strategy : {rs.reason}")
            if nb and nb.action == action:
                print(f"    Net buy trend: {nb.reason}")
            if action == "BUY":
                dollar_amt = strong_amt if tag == "STRONG" else moderate_amt
                rr = risk_summary(price, dollar_amt)
                print(f"    Amount       : ${dollar_amt}  |  Stop: ${rr['stop_loss']:.2f}  |  Target: ${rr['take_profit']:.2f}  |  R:R 1:{rr['risk_reward']}")

    # ── Save JSON ─────────────────────────────────────────────────────────────
    report = {
        "timestamp": timestamp,
        "mode": "quick" if QUICK_MODE else "full_universe",
        "universe_size": len(universe),
        "market_open": market_open,
        "in_trade_window": tradeable_window,
        "trading_halted": not trading_allowed,
        "halt_reason": halt_reason or None,
        "market_regime": "bearish_ema" if market_bearish_ema else "normal",
        "rsi_signals": [
            {"ticker": s.ticker, "action": s.action, "price": s.price,
             "rsi": round(s.rsi, 2), "ema_trend": s.ema_trend,
             "bb_signal": s.bb_signal, "confidence": s.confidence,
             "atr_pct": round(s.atr_pct, 4), "reason": s.reason,
             "fib_target": FIB_TARGETS.get(s.ticker),
             "rl_action": rl_preds[s.ticker][0] if s.ticker in rl_preds else None,
             "rl_confidence": rl_preds[s.ticker][1] if s.ticker in rl_preds else None}
            for s in rsi_signals.values()
        ],
        "fib_targets": FIB_TARGETS,
        "sector_groups": SECTOR_GROUPS,
        "rl_stats": rl_stats_payload,
        "net_buy_buy_signals": [
            {"ticker": s.ticker, "price": s.price,
             "net_buy_d1": round(s.net_buy_d1), "net_buy_d2": round(s.net_buy_d2),
             "net_buy_d3": round(s.net_buy_d3), "trend_days": s.trend_days,
             "obv_slope": round(s.obv_slope), "score": round(s.score, 2),
             "reason": s.reason}
            for s in buy_signals[:20]
        ],
        "net_buy_sell_signals": [
            {"ticker": s.ticker, "price": s.price,
             "net_buy_d2": round(s.net_buy_d2), "net_buy_d3": round(s.net_buy_d3),
             "obv_slope": round(s.obv_slope), "score": round(s.score, 2),
             "reason": s.reason}
            for s in sell_signals[:10]
        ],
        # Surge strategy: buy vol spike ≥5% vs prior day → buy now, sell next trading day
        # Require EMA BULLISH to avoid buying volume spikes in downtrends (e.g. PYPL bearish EMA)
        # Emission gated by SURGE_ENABLED (2026-12-04): negative expectancy in
        # backtest in every variant -- see config.py. Empty list idles both the
        # prompt's surge buy tier and its intraday-surge tracker.
        "surge_signals": [] if not SURGE_ENABLED else [
            {"ticker": s.ticker, "price": s.price,
             "buy_surge_pct": round(s.buy_surge_pct, 4),
             "buy_vol_d2": round(s.buy_vol_d2), "buy_vol_d3": round(s.buy_vol_d3),
             "net_buy_d3": round(s.net_buy_d3),
             "reason": f"Buy vol ↑{s.buy_surge_pct:.1%} vs prior day | {s.reason}"}
            for s in nb_results
            if _surge_eligible(s, rsi_signals.get(s.ticker))
        ],
    }

    with open("logs/latest_signals.json", "w") as f:
        json.dump(report, f, indent=2)
    # Mirror to docs/ so the GitHub Pages dashboard always reflects the latest run
    os.makedirs("docs", exist_ok=True)
    with open("docs/signals.json", "w") as f:
        json.dump(report, f, indent=2)
    print("\n[OK] Full report saved → logs/latest_signals.json + docs/signals.json")

    print("\n── CLAUDE AGENT INSTRUCTIONS ──")
    if not trading_allowed:
        print(f"  TRADING HALTED — {halt_reason}")
        print("  DO NOT place any new BUY orders this cycle.")
    elif not market_open:
        print("  MARKET CLOSED — DO NOT place any new BUY orders this cycle.")
    elif not tradeable_window:
        print("  WITHIN 30 MIN OF OPEN/CLOSE — volatile window, DO NOT place any new BUY orders this cycle.")
    else:
        from .config import MAX_POSITION_SIZE_USD as _CAP
        print(f"  Per-position cap ${_CAP:.0f} applies to EVERY buy -- use LIVE buying_power (Step 3), not the")
        print(f"  ${strong_amt:.0f}/${moderate_amt:.0f} preview above (computed from a stale $250 assumption):")
        print(f"  STRONG BUY  → buy min(buying_power − ${CASH_BUFFER:.0f} cash buffer, ${_CAP:.0f} cap)")
        print(f"  NET-BUY     → buy min(50% of (buying_power − ${CASH_BUFFER:.0f}), ${_CAP:.0f} cap)")
        print(f"  MODERATE BUY→ buy min(50% of (buying_power − ${CASH_BUFFER:.0f}), ${_CAP:.0f} cap)")
        print(f"  BEARISH EMA REGIME → halve whatever the above would be (on top of the 3/3-confidence gate)")
    print("  Any SELL on a held position → sell full position immediately (kill switch does not block exits)")
    print("  DO NOT trade if market_open is False.\n")

    return report


if __name__ == "__main__":
    run_analysis()
