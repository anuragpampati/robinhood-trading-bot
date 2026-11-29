"""
Standalone Options Signal Engine — completely independent of equity system.

Uses DAILY bars and its own indicator set. Never imports from the equity
strategy (signals.py, indicators.py, run.py). Can be run as a standalone
module by its own CCR on a separate schedule.

Signals:
  BUY_CALL  — price above 50-day EMA (uptrend) + daily RSI oversold (<37)
  BUY_PUT   — price below 50-day EMA (downtrend) + daily RSI overbought (>63)
  HOLD      — neither condition met

IV proxy: HV20 vs HV90 — when short-term vol < long-term vol, options are
relatively cheap; adds +1 to confidence when true.

Usage:
    python -m strategy.options_engine
    python -m strategy.options_engine --quick   # print only, no file save
"""

import json
import math
import os
import sys
from datetime import datetime, timezone

import numpy as np
import pandas as pd

try:
    from tabulate import tabulate
    _HAS_TABULATE = True
except ImportError:
    _HAS_TABULATE = False

from .market_data import fetch_ohlcv, is_market_open
from .circuit_breaker import check as check_kill_switch
# Shared risk parameters live in options_signals.py -- options_backtest.py reads
# the same names from there. This file used to redefine them locally too, so a
# change here silently didn't reach the backtest. Import instead of duplicate.
from .options_signals import (
    OPTIONS_TICKERS, MAX_SPEND, MAX_POSITIONS, TARGET_DTE, OTM_PCT,
    TAKE_PROFIT_PCT, STOP_LOSS_PCT, MIN_DTE,
)

OPTIONS_CONFIG_FILE = "docs/options_config.json"

# ── Signal thresholds — RSI + Bollinger Band double-confirmation ─────────────
# Entry requires BOTH RSI extreme AND price at BB extreme (2 std-dev band).
# RSI alone in a trending market generates too many false signals (NVDA Jul-Aug
# 2025: RSI overbought but never hit upper BB → gradual trend, not blow-off).
RSI_CALL_STRONG = 30   # extreme oversold → +1 confidence
RSI_CALL_MOD    = 40   # moderate oversold threshold
RSI_PUT_STRONG  = 70   # extreme overbought → +1 confidence
RSI_PUT_MOD     = 60   # moderate overbought threshold
BB_PERIOD       = 20   # Bollinger Band lookback
BB_STD          = 2.0  # Bollinger Band width (standard deviations)


# ── Indicator helpers (self-contained, no equity dependency) ──────────────────

def _rsi(close: pd.Series, period: int = 14) -> pd.Series:
    delta = close.diff()
    gain  = delta.clip(lower=0).ewm(com=period - 1, adjust=False).mean()
    loss  = (-delta.clip(upper=0)).ewm(com=period - 1, adjust=False).mean()
    rs    = gain / loss.replace(0, np.nan)
    return 100 - 100 / (1 + rs)


def _hv(close: pd.Series, window: int) -> float:
    """Annualised historical vol from daily log-returns."""
    rets = np.log(close / close.shift(1)).dropna()
    return float(rets.tail(window).std() * math.sqrt(252)) if len(rets) >= window else 0.25


# ── Core signal function ──────────────────────────────────────────────────────

def analyse_ticker(ticker: str) -> dict:
    """Fetch daily bars, compute indicators, return options signal dict."""
    df    = fetch_ohlcv(ticker, period="300d", interval="1d")
    close = df["close"].dropna()   # drop partial/missing bars
    if close.empty:
        raise ValueError(f"No valid close data for {ticker}")
    if len(close) < 30:
        raise ValueError(f"Insufficient history for {ticker} ({len(close)} bars, need 30)")
    price = float(close.iloc[-1])

    rsi    = float(_rsi(close, 14).iloc[-1])
    ema50  = float(close.ewm(span=50,  adjust=False).mean().iloc[-1])
    hv20   = _hv(close, 20)
    hv90   = _hv(close, 90)

    # Bollinger Bands (20-day, 2 std dev)
    bb_mid   = float(close.rolling(BB_PERIOD).mean().iloc[-1])
    bb_std   = float(close.rolling(BB_PERIOD).std().iloc[-1])
    lower_bb = bb_mid - BB_STD * bb_std
    upper_bb = bb_mid + BB_STD * bb_std
    at_lower_bb = price <= lower_bb
    at_upper_bb = price >= upper_bb

    cheap_iv = hv20 < hv90
    uptrend  = price > ema50   # informational display only

    action     = "HOLD"
    confidence = 0
    reason     = "no directional signal"

    # BUY_CALL: RSI oversold AND price at/below lower BB
    if rsi < RSI_CALL_MOD and at_lower_bb:
        action     = "BUY_CALL"
        confidence = 2
        reason     = f"RSI {rsi:.1f} oversold + price at lower BB ({lower_bb:.2f}) — mean-reversion call"
        if rsi < RSI_CALL_STRONG:
            confidence += 1
            reason     += " (extreme RSI)"
        if cheap_iv:
            confidence  = min(confidence + 1, 4)
            reason     += " + cheap IV"

    # BUY_PUT: RSI overbought AND price at/above upper BB
    elif rsi > RSI_PUT_MOD and at_upper_bb:
        action     = "BUY_PUT"
        confidence = 2
        reason     = f"RSI {rsi:.1f} overbought + price at upper BB ({upper_bb:.2f}) — mean-reversion put"
        if rsi > RSI_PUT_STRONG:
            confidence += 1
            reason     += " (extreme RSI)"
        if cheap_iv:
            confidence  = min(confidence + 1, 4)
            reason     += " + cheap IV"

    elif rsi < RSI_CALL_MOD:
        reason = f"RSI {rsi:.1f} oversold but price ${price:.2f} not at lower BB (${lower_bb:.2f}) — waiting"
    elif rsi > RSI_PUT_MOD:
        reason = f"RSI {rsi:.1f} overbought but price ${price:.2f} not at upper BB (${upper_bb:.2f}) — waiting"

    return {
        "ticker":      ticker,
        "action":      action,
        "confidence":  confidence,
        "price":       round(price, 2),
        "rsi":         round(rsi, 2),
        "ema50":       round(ema50, 2),
        "lower_bb":    round(lower_bb, 2),
        "upper_bb":    round(upper_bb, 2),
        "hv20":        round(hv20, 4),
        "hv90":        round(hv90, 4),
        "cheap_iv":    cheap_iv,
        "uptrend":     uptrend,
        "reason":      reason,
        # execution params for CCR
        "target_dte":      TARGET_DTE,
        "otm_pct":         OTM_PCT,
        "max_spend":       MAX_SPEND,
        "take_profit_pct": TAKE_PROFIT_PCT,
        "stop_loss_pct":   STOP_LOSS_PCT,
        "min_dte":         MIN_DTE,
    }


# ── Main ──────────────────────────────────────────────────────────────────────

def _strategy_gate() -> tuple[bool, str]:
    """docs/options_config.json's trading_enabled -- set false when a backtest
    doesn't clear the quality bar (min_win_rate / min_rr / min_trades_to_qualify).
    Was previously decorative (nothing read this file); now enforced here."""
    try:
        cfg = json.loads(open(OPTIONS_CONFIG_FILE).read())
    except (OSError, json.JSONDecodeError) as exc:
        # Fail CLOSED (fixed 2026-11-29): a missing/corrupt strategy gate
        # previously defaulted to trading allowed.
        return False, f"options_config unreadable ({exc}) -- failing closed"
    if cfg.get("trading_enabled") is False:
        return False, cfg.get("disabled_reason") or "trading_enabled=false in docs/options_config.json"
    return True, ""


def run_analysis() -> dict:
    market_open = is_market_open()
    timestamp   = datetime.now(timezone.utc).isoformat()
    quick       = "--quick" in sys.argv

    account_ok, account_halt_reason = check_kill_switch()
    strategy_ok, strategy_halt_reason = _strategy_gate()
    trading_allowed = account_ok and strategy_ok
    halt_reason = account_halt_reason or strategy_halt_reason

    print(f"\n{'='*60}")
    print(f"  Options Signal Engine  {timestamp[:16]} UTC")
    print(f"  System   : INDEPENDENT (daily bars, not derived from equity)")
    print(f"  Tickers  : {OPTIONS_TICKERS}")
    print(f"  Market   : {'OPEN' if market_open else 'CLOSED'}")
    print(f"{'='*60}\n")

    if not trading_allowed:
        print(f"  TRADING HALTED — {halt_reason}")
        print(f"  Signals below are for reference only. Do not open new positions.\n")

    signals = []
    for ticker in OPTIONS_TICKERS:
        try:
            print(f"  Analysing {ticker}...", end=" ", flush=True)
            sig = analyse_ticker(ticker)
            signals.append(sig)
            print(f"{sig['action']} (conf={sig['confidence']}) "
                  f"RSI={sig['rsi']:.1f}  "
                  f"{'↑ uptrend' if sig['uptrend'] else '↓ downtrend'}  "
                  f"IV {'cheap' if sig['cheap_iv'] else 'rich'}")
        except Exception as e:
            print(f"ERROR: {e}")

    print()
    actionable = [s for s in signals if s["action"] != "HOLD" and s["confidence"] >= 2]
    if not trading_allowed:
        actionable = []

    if _HAS_TABULATE:
        rows = [
            [s["ticker"],
             s["action"],
             f"{s['confidence']}/4",
             f"${s['price']:.2f}",
             f"{s['rsi']:.1f}",
             "↑ UP" if s["uptrend"] else "↓ DN",
             "CHEAP" if s["cheap_iv"] else "RICH",
             f"HV20={s['hv20']:.1%} HV90={s['hv90']:.1%}"]
            for s in signals
        ]
        print(tabulate(rows,
                       headers=["Ticker", "Signal", "Conf", "Price", "RSI",
                                 "Trend", "IV", "Vol"],
                       tablefmt="rounded_outline"))

    print(f"\n  Actionable (conf≥2): {len(actionable)}")
    for s in actionable:
        opt = "CALL" if s["action"] == "BUY_CALL" else "PUT"
        est_premium = s["price"] * OTM_PCT * 0.35  # rough delta * OTM dist
        print(f"  → {s['ticker']} {opt}  | "
              f"est. contract ~${est_premium*100:.0f}  | "
              f"{s['reason']}")

    if not market_open:
        print("\n  [INFO] Market closed — signals generated for reference only. "
              "No orders will be placed.")

    report = {
        "timestamp":     timestamp,
        "market_open":   market_open,
        "trading_halted": not trading_allowed,
        "halt_reason":   halt_reason or None,
        "tickers":       OPTIONS_TICKERS,
        "signals":       signals,
        "actionable":    actionable,
        "max_positions": MAX_POSITIONS,
        "rules": {
            "max_spend_per_contract": MAX_SPEND,
            "target_dte":             TARGET_DTE,
            "otm_pct":                OTM_PCT,
            "take_profit_pct":        TAKE_PROFIT_PCT,
            "stop_loss_pct":          STOP_LOSS_PCT,
            "min_dte_to_hold":        MIN_DTE,
        },
    }

    if not quick:
        os.makedirs("docs", exist_ok=True)
        os.makedirs("logs", exist_ok=True)
        with open("docs/options_signals.json", "w") as f:
            json.dump(report, f, indent=2)
        with open("logs/options_signals.json", "w") as f:
            json.dump(report, f, indent=2)
        print("\n[OK] Saved → docs/options_signals.json  logs/options_signals.json")

    return report


if __name__ == "__main__":
    run_analysis()
