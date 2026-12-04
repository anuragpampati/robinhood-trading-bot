#!/usr/bin/env python3
"""
Walk-forward backtest — RSI+VWAP+EMA strategy on hourly bars.

Usage:
    python backtest.py          # last 30 days, WATCHLIST (103 tickers)
    python backtest.py --days 7 # last 7 days
    python backtest.py --full-universe --days 30   # S&P 500 (~550 tickers incl. WATCHLIST)

No look-ahead bias: indicators are causal (EWM adjust=False, VWAP uses
cumsum per day). Signal at bar i only sees data up to bar i.
"""

import sys
import numpy as np
import pandas as pd
from datetime import timedelta

from strategy.market_data import fetch_ohlcv
from strategy.indicators import compute_all
from strategy.signals import generate_signal
from strategy.universe import full_universe
from strategy.config import (
    WATCHLIST, CASH_BUFFER, MIN_TRADE_SIZE,
    MAX_OPEN_POSITIONS, STOP_LOSS_PCT, TAKE_PROFIT_PCT, MARKET_REGIME_RSI_MIN,
    ATR_STOP_MULTIPLIER, TRAIL_LOCK1_PROFIT, TRAIL_LOCK1_STOP,
    TRAIL_LOCK2_PROFIT, TRAIL_LOCK2_STOP,
    BEARISH_EMA_SIZE_FRACTION, BEARISH_EMA_MIN_CONFIDENCE, MIN_HOLD_BARS, REGIME_TREND_DAYS,
    DAILY_LOSS_HALT, WEEKLY_LOSS_HALT, TOTAL_CAPITAL,
    MARKET_OPEN_HOUR, MARKET_OPEN_MINUTE, MARKET_CLOSE_HOUR,
    AVOID_FIRST_MINUTES, AVOID_LAST_MINUTES,
)

TEST_DAYS = 30
EXPORT_RL = "--export-rl" in sys.argv or "--train-rl" in sys.argv
FULL_UNIVERSE = "--full-universe" in sys.argv
# --atr-sizing: size positions so hitting the ATR stop always costs the same
# fixed fraction of account (common pattern in other open-source trading bots,
# e.g. Omriarusi/trading-bot) instead of flat confidence-tier dollar amounts.
# Tested 2026-09-15 across 30/90/180d: consistently flat-to-slightly-better on
# max drawdown (6.54%->6.24% at 90d, 7.71%->7.42% at 180d), negligible return
# difference. Real but marginal -- left as an opt-in flag, not the default,
# since it adds a tunable knob (RISK_PER_TRADE_PCT) for a small win.
ATR_RISK_SIZING = "--atr-sizing" in sys.argv
RISK_PER_TRADE_PCT = 0.006   # 0.6% of TOTAL_CAPITAL risked per trade if the ATR stop is hit
for i, arg in enumerate(sys.argv):
    if arg == "--days" and i + 1 < len(sys.argv):
        TEST_DAYS = int(sys.argv[i + 1])

WARMUP_DAYS = 60   # extra history for indicator warmup (RSI needs ~14+ bars)
INITIAL_CASH = TOTAL_CAPITAL   # was hardcoded 500.0 -- drifted from config after the real
                                # account turned out to be $250, not $500
# WATCHLIST always included so SPY (regime anchor) is present even when
# scanning the full universe -- SPY isn't itself an S&P 500 constituent.
TICKERS = list(dict.fromkeys(WATCHLIST + full_universe())) if FULL_UNIVERSE else WATCHLIST


def in_trade_window(ts: pd.Timestamp) -> bool:
    """Avoids the volatile first/last N minutes of the session (config.py:
    AVOID_FIRST_MINUTES / AVOID_LAST_MINUTES) -- derived from config instead of
    hardcoded 10:00-15:30, so this can't silently drift from what
    market_data.in_trade_window() enforces live."""
    et = ts.tz_convert("America/New_York")
    if et.weekday() >= 5:
        return False
    open_min  = MARKET_OPEN_HOUR * 60 + MARKET_OPEN_MINUTE + AVOID_FIRST_MINUTES
    close_min = MARKET_CLOSE_HOUR * 60 - AVOID_LAST_MINUTES
    now_min   = et.hour * 60 + et.minute
    return open_min <= now_min <= close_min


def run():
    fetch_period = f"{TEST_DAYS + WARMUP_DAYS}d"
    print(f"Fetching {fetch_period} of hourly data for {len(TICKERS)} tickers...")
    raw = {}
    for ticker in TICKERS:
        try:
            df = fetch_ohlcv(ticker, period=fetch_period, interval="1h")
            raw[ticker] = compute_all(df)
            print(f"  {ticker}: {len(df)} bars")
        except Exception as e:
            print(f"  [WARN] {ticker}: {e}")

    if "SPY" not in raw:
        sys.exit("ERROR: SPY required for regime filter")

    # Test window: last TEST_DAYS calendar days
    spine = raw["SPY"].index
    test_start = spine[-1] - timedelta(days=TEST_DAYS)
    test_bars = [ts for ts in spine if ts >= test_start and in_trade_window(ts)]
    print(f"\nBacktest: {test_bars[0].strftime('%Y-%m-%d')} → "
          f"{test_bars[-1].strftime('%Y-%m-%d')}  ({len(test_bars)} tradeable bars)\n")

    # ── Buy-and-hold SPY baseline ─────────────────────────────────────────────
    spy_prices = raw["SPY"]["close"]
    spy_start  = float(spy_prices.loc[:test_bars[0]].iloc[-1])
    spy_end    = float(spy_prices.loc[:test_bars[-1]].iloc[-1])
    bah_return = (spy_end - spy_start) / spy_start

    # ── Portfolio state ───────────────────────────────────────────────────────
    cash = INITIAL_CASH
    positions: dict[str, dict] = {}   # ticker → {qty, entry_price, cost, bars_held}
    trades: list[dict] = []

    peak_pv = INITIAL_CASH
    max_dd  = 0.0

    # ── Circuit breaker tracking ──────────────────────────────────────────────
    day_open_pv:  dict[str, float] = {}  # date_str → account value at first bar of that day
    week_open_pv: dict[str, float] = {}  # iso_week  → account value at first bar of that week
    cb_halts = 0  # count bars where buys were halted by circuit breaker

    for bar_ts in test_bars:
        # current prices for all tickers (last close at or before this bar)
        prices = {}
        for tk in TICKERS:
            if tk in raw:
                slice_ = raw[tk].loc[:bar_ts]
                if not slice_.empty:
                    prices[tk] = float(slice_["close"].iloc[-1])

        # regime filter — SPY RSI + 200 EMA at this bar
        spy_slice = raw["SPY"].loc[:bar_ts]
        spy_rsi = float(spy_slice["rsi"].iloc[-1]) if not spy_slice.empty else 50.0
        market_bearish = spy_rsi < MARKET_REGIME_RSI_MIN
        spy_close_now  = float(spy_slice["close"].iloc[-1]) if not spy_slice.empty else 0.0
        # Regime anchor matches live run.py (2026-12-04): SPY daily close vs
        # REGIME_TREND_DAYS EMA on daily bars resampled from the hourly series
        # (the old code used the ema200 column on hourly bars here too).
        _spy_daily = spy_slice["close"].resample("D").last().dropna()
        if len(_spy_daily) >= 10:
            spy_regime_ema = float(_spy_daily.ewm(span=REGIME_TREND_DAYS, adjust=False).mean().iloc[-1])
            market_bearish_ema = float(_spy_daily.iloc[-1]) < spy_regime_ema
        else:
            market_bearish_ema = False

        # ── SELL: stop-loss / take-profit / signal ────────────────────────────
        for tk in list(positions):
            if tk not in prices:
                continue
            pos   = positions[tk]
            price = prices[tk]
            entry = pos["entry_price"]

            # Ratchet trailing stop up (stop only moves up, never down)
            profit_pct = (price - entry) / entry
            trail = pos["trail_stop"]
            if profit_pct >= TRAIL_LOCK2_PROFIT:
                trail = max(trail, entry * (1 + TRAIL_LOCK2_STOP))
            elif profit_pct >= TRAIL_LOCK1_PROFIT:
                trail = max(trail, entry * (1 + TRAIL_LOCK1_STOP))
            pos["trail_stop"] = trail

            if price <= trail and pos["bars_held"] >= MIN_HOLD_BARS:
                reason = f"TRAIL_STOP {price/entry-1:+.1%} (stop=${trail:.2f})"
            elif price >= entry * (1 + TAKE_PROFIT_PCT):
                reason = f"TAKE_PROFIT {price/entry-1:+.1%}"
            else:
                sig = generate_signal(tk, raw[tk].loc[:bar_ts], market_bearish=market_bearish,
                                      market_bearish_ema=market_bearish_ema)
                reason = f"SIGNAL SELL" if sig.action == "SELL" else None

            if reason:
                proceeds = pos["qty"] * price
                pnl      = proceeds - pos["cost"]
                cash    += proceeds
                trades.append(dict(
                    ts=bar_ts, ticker=tk, side="SELL", price=price,
                    pnl=pnl, reason=reason, bars=pos["bars_held"],
                ))
                del positions[tk]

        # ── Circuit breaker: compute current pv, record day/week open, check halts ──
        pv_now = cash + sum(positions[tk]["qty"] * prices.get(tk, positions[tk]["entry_price"])
                            for tk in positions)
        day_key  = bar_ts.strftime("%Y-%m-%d")
        week_key = bar_ts.strftime("%Y-W%W")
        day_open_pv.setdefault(day_key, pv_now)
        week_open_pv.setdefault(week_key, pv_now)
        daily_dd  = (day_open_pv[day_key]  - pv_now) / day_open_pv[day_key]
        weekly_dd = (week_open_pv[week_key] - pv_now) / week_open_pv[week_key]
        circuit_breaker_active = daily_dd >= DAILY_LOSS_HALT or weekly_dd >= WEEKLY_LOSS_HALT
        if circuit_breaker_active:
            cb_halts += 1

        # ── BUY: signal-based (skipped if circuit breaker active) ────────────────
        if not circuit_breaker_active:
            for tk in TICKERS:
                if tk in positions or tk not in prices:
                    continue
                if len(positions) >= MAX_OPEN_POSITIONS:
                    break

                sig = generate_signal(tk, raw[tk].loc[:bar_ts], market_bearish=market_bearish,
                                      market_bearish_ema=market_bearish_ema)
                if sig.action != "BUY":
                    continue

                # No fixed per-position dollar cap (2026-09-27, explicit user decision) --
                # sizing scales with the CURRENT cash balance instead of a static dollar
                # figure tied to the original $250, so a STRONG (3/3) signal in a normal
                # regime can use the whole investable balance.
                amount = cash - CASH_BUFFER
                # Per-position cap restored 2026-11-29 -- backtest must match live.
                from strategy.config import MAX_POSITION_SIZE_USD
                amount = min(amount, MAX_POSITION_SIZE_USD)
                if market_bearish_ema:
                    amount *= BEARISH_EMA_SIZE_FRACTION
                if sig.confidence < 3:
                    amount *= 0.6   # weaker (2/3) signals get smaller size -- they're the
                                      # ones that make up most of the trailing-stop losers
                if ATR_RISK_SIZING:
                    stop_dist = ATR_STOP_MULTIPLIER * sig.atr_pct if sig.atr_pct > 0 else STOP_LOSS_PCT
                    atr_amount = (TOTAL_CAPITAL * RISK_PER_TRADE_PCT) / stop_dist
                    amount = min(amount, atr_amount)
                if amount < MIN_TRADE_SIZE:
                    continue

                price    = prices[tk]
                qty      = amount / price
                atr_stop = price * (1 - ATR_STOP_MULTIPLIER * sig.atr_pct) if sig.atr_pct > 0 else price * (1 - STOP_LOSS_PCT)
                cash -= amount
                positions[tk] = dict(
                    qty=qty, entry_price=price, cost=amount, bars_held=0,
                    trail_stop=atr_stop, atr_pct=sig.atr_pct,
                )
                rl_obs = dict(
                    rsi=round(sig.rsi, 2), ema_trend=sig.ema_trend,
                    bb_signal=sig.bb_signal,
                    vol_ratio=round(1.0 + (sig.confidence - 1) * 0.3, 2),
                    atr_pct=round(sig.atr_pct, 4),
                    regime="bearish_ema" if market_bearish_ema else "normal",
                ) if EXPORT_RL else None
                trades.append(dict(
                    ts=bar_ts, ticker=tk, side="BUY", price=price,
                    pnl=None, reason=sig.reason, bars=None,
                    amount=amount, rl_obs=rl_obs,
                ))

        for pos in positions.values():
            pos["bars_held"] += 1

        pv      = cash + sum(positions[tk]["qty"] * prices.get(tk, positions[tk]["entry_price"])
                             for tk in positions)
        peak_pv = max(peak_pv, pv)
        max_dd  = max(max_dd, (peak_pv - pv) / peak_pv)

    # Mark open positions to market at last bar
    last_prices = {tk: float(raw[tk]["close"].iloc[-1]) for tk in TICKERS if tk in raw}
    final_value = cash + sum(
        pos["qty"] * last_prices.get(tk, pos["entry_price"])
        for tk, pos in positions.items()
    )
    for tk, pos in positions.items():
        price = last_prices.get(tk, pos["entry_price"])
        trades.append(dict(
            ts=test_bars[-1], ticker=tk, side="OPEN", price=price,
            pnl=pos["qty"] * price - pos["cost"],
            reason="still held", bars=pos["bars_held"],
        ))

    # ── Report ────────────────────────────────────────────────────────────────
    total_return = (final_value - INITIAL_CASH) / INITIAL_CASH
    closed = [t for t in trades if t["side"] == "SELL"]
    buys   = [t for t in trades if t["side"] == "BUY"]
    open_  = [t for t in trades if t["side"] == "OPEN"]
    wins   = [t for t in closed if t["pnl"] > 0]
    losses = [t for t in closed if t["pnl"] <= 0]
    win_rate = len(wins) / len(closed) if closed else 0

    print("=" * 62)
    print(f"  BACKTEST RESULTS  (last {TEST_DAYS} days, hourly bars)")
    print("=" * 62)
    print(f"  Strategy return   : {total_return:+.2%}  (${INITIAL_CASH:.0f} → ${final_value:.2f})")
    print(f"  Buy-and-hold SPY  : {bah_return:+.2%}")
    print(f"  Max drawdown      : {max_dd:.2%}")
    print(f"  Circuit breaker   : {cb_halts} bars halted ({DAILY_LOSS_HALT:.0%} daily / {WEEKLY_LOSS_HALT:.0%} weekly limits)")
    print(f"  Trades            : {len(buys)} buys → {len(closed)} closed, {len(open_)} still open")
    print(f"  Win rate          : {win_rate:.0%}  ({len(wins)}W / {len(losses)}L)")
    if wins:
        print(f"  Avg win P&L       : ${np.mean([t['pnl'] for t in wins]):.2f}")
    if losses:
        print(f"  Avg loss P&L      : ${np.mean([t['pnl'] for t in losses]):.2f}")
    if closed:
        rr = abs(np.mean([t['pnl'] for t in wins]) / np.mean([t['pnl'] for t in losses])) if wins and losses else 0
        print(f"  Actual R:R        : 1:{rr:.1f}")

    if closed or open_:
        print(f"\n  {'DATE':10}  {'TKR':4}  {'SIDE':5}  {'PRICE':>8}  {'P&L':>8}  {'BARS':>5}  REASON")
        print(f"  {'-'*10}  {'-'*4}  {'-'*5}  {'-'*8}  {'-'*8}  {'-'*5}  {'-'*30}")
        for t in trades:
            if t["side"] == "BUY":
                continue
            pnl_str  = f"${t['pnl']:+.2f}" if t["pnl"] is not None else "—"
            bars_str = str(t["bars"]) if t["bars"] is not None else "—"
            print(f"  {t['ts'].strftime('%Y-%m-%d'):10}  {t['ticker']:4}  {t['side']:5}  "
                  f"${t['price']:>7.2f}  {pnl_str:>8}  {bars_str:>5}  {t['reason'][:40]}")

    if buys:
        print(f"\n  BUY signals fired:")
        for t in buys:
            print(f"  {t['ts'].strftime('%Y-%m-%d %H:%M')}  {t['ticker']:4}  ${t['price']:.2f}  {t['reason'][:55]}")

    if not buys:
        print("\n  No buy signals fired in this period.")
        print("  (Check regime filter, RSI threshold, ATR gate in config.py)")

    # ── RL training data export ───────────────────────────────────────────────
    if EXPORT_RL:
        import json
        from pathlib import Path
        rl_path = Path("logs/rl_training_data.jsonl")
        rl_path.parent.mkdir(exist_ok=True)

        # Load existing trade IDs to avoid duplicates
        existing_ids: set[str] = set()
        if rl_path.exists():
            for line in rl_path.read_text().splitlines():
                try:
                    existing_ids.add(json.loads(line)["trade_id"])
                except Exception:
                    pass

        # Pair BUY→SELL/OPEN trades; add counterfactual HOLD for losing trades
        buy_map: dict[str, dict] = {}
        rl_rows = []
        for t in trades:
            if t["side"] == "BUY" and t.get("rl_obs"):
                buy_map[t["ticker"]] = t
            elif t["side"] in ("SELL", "OPEN") and t["ticker"] in buy_map:
                buy_t = buy_map.pop(t["ticker"])
                reward = round((t["pnl"] / buy_t["amount"]) * 100, 4) if t["pnl"] is not None else 0.0
                trade_id = f"{t['ticker']}|{buy_t['ts'].strftime('%Y-%m-%d')}|BT"
                if trade_id not in existing_ids:
                    rl_rows.append({
                        "trade_id": trade_id,
                        "timestamp": buy_t["ts"].isoformat(),
                        "ticker":    t["ticker"],
                        "action":    "BUY",
                        "price":     buy_t["price"],
                        "obs":       buy_t["rl_obs"],
                        "reward":    reward,
                    })
                # Counterfactual HOLD: if we lost money, teach model "not buying = 0 loss"
                if reward < 0:
                    hold_id = f"{t['ticker']}|{buy_t['ts'].strftime('%Y-%m-%d')}|HOLD"
                    if hold_id not in existing_ids:
                        rl_rows.append({
                            "trade_id": hold_id,
                            "timestamp": buy_t["ts"].isoformat(),
                            "ticker":    t["ticker"],
                            "action":    "HOLD",
                            "price":     buy_t["price"],
                            "obs":       buy_t["rl_obs"],
                            "reward":    0.0,
                        })

        if rl_rows:
            with rl_path.open("a") as f:
                for row in rl_rows:
                    f.write(json.dumps(row) + "\n")
        total_rl = sum(1 for _ in rl_path.open()) if rl_path.exists() else 0
        print(f"\n[RL] Exported {len(rl_rows)} new training rows → {total_rl} total in {rl_path}")

        if "--train-rl" in sys.argv:
            from strategy.rl_agent import train as rl_train
            print("[RL] Training Q-agent on accumulated data...")
            rl_train(epochs=5)


if __name__ == "__main__":
    run()
