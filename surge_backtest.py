#!/usr/bin/env python3
"""
Backtest for the SURGE strategy — the strategy actually responsible for the
live Dec 2026 trades, which backtest.py never modeled (it only tests the
RSI+BB+EMA strategy).

Surge rules as documented in strategy/run.py: buy when the day's buy-volume
surges >= BUY_SURGE_MIN vs the prior day with positive net buying, sell the
next trading day. This script measures that signal's expectancy and compares
entry gates and exit rules (2x2):

  gate=old : EMA BULLISH only (pre-2026-12-04 live rule)
  gate=new : EMA BULLISH + ATR% <= ATR_VOLATILITY_THRESHOLD + RSI signal != SELL
  exit=old : sell next day ONLY if green, else hold to the ATR trail stop /
             +10% take-profit (the equity prompt's old Step 4a condition)
  exit=new : sell next trading day, win or lose (2026-12-04 prompt fix)

Entries at the surge day's close (live entries are intraday; close is the
standard approximation). Flat $40 per trade, per-ticker non-overlapping.

Usage: python surge_backtest.py [--days 90]
"""

import sys
import numpy as np
import pandas as pd

from strategy.market_data import fetch_ohlcv
from strategy.indicators import compute_all
from strategy.signals import generate_signal, _ema_trend
from strategy.net_buy import _net_buy_series, BUY_SURGE_MIN
from strategy.config import WATCHLIST, ATR_VOLATILITY_THRESHOLD, TAKE_PROFIT_PCT

TEST_DAYS = 90
for i, arg in enumerate(sys.argv):
    if arg == "--days" and i + 1 < len(sys.argv):
        TEST_DAYS = int(sys.argv[i + 1])
WARMUP_DAYS = 60
AMOUNT = 40.0
MAX_HOLD_DAYS = 10


def daily_from_hourly(df: pd.DataFrame) -> pd.DataFrame:
    return df.resample("D").agg(
        {"open": "first", "high": "max", "low": "min", "close": "last", "volume": "sum"}
    ).dropna(subset=["close"])


def buy_vol_series(daily: pd.DataFrame) -> pd.Series:
    spread = (daily["high"] - daily["low"]).replace(0, np.nan)
    return ((daily["close"] - daily["low"]) / spread * daily["volume"]).fillna(0)


def run_variant(raw: dict, gate: str, exit_rule: str) -> list[dict]:
    trades = []
    for tk, df in raw.items():
        daily = daily_from_hourly(df)
        if len(daily) < 30:
            continue
        bv = buy_vol_series(daily)
        nb = _net_buy_series(daily)
        closes = daily["close"]
        # test window: last TEST_DAYS calendar days
        cutoff = daily.index[-1] - pd.Timedelta(days=TEST_DAYS)
        held_until = -1
        for t in range(2, len(daily) - 1):
            if t <= held_until:
                continue
            day = daily.index[t]
            if day < cutoff:
                continue
            if bv.iloc[t - 1] <= 0:
                continue
            surge = (bv.iloc[t] - bv.iloc[t - 1]) / bv.iloc[t - 1]
            if surge < BUY_SURGE_MIN or nb.iloc[t] <= 0:
                continue
            # indicators at the last hourly bar of day t
            hourly_slice = df.loc[:day + pd.Timedelta(hours=23)]
            if hourly_slice.empty:
                continue
            row = hourly_slice.iloc[-1]
            if _ema_trend(row) != "BULLISH":
                continue
            atr_pct = float(row["atr_pct"])
            if gate == "new":
                if atr_pct > ATR_VOLATILITY_THRESHOLD:
                    continue
                sig = generate_signal(tk, hourly_slice)
                if sig.action == "SELL":
                    continue
            entry = float(closes.iloc[t])
            qty = AMOUNT / entry
            exit_price, exit_t, reason = None, None, None
            if exit_rule == "new":
                exit_t = t + 1
                exit_price = float(closes.iloc[exit_t])
                reason = "NEXT_DAY"
            else:
                stop = entry * (1 - 2.0 * atr_pct)
                for u in range(t + 1, min(t + 1 + MAX_HOLD_DAYS, len(daily))):
                    c = float(closes.iloc[u])
                    if u == t + 1 and c > entry:
                        exit_price, exit_t, reason = c, u, "NEXT_DAY_GREEN"
                        break
                    if c <= stop:
                        exit_price, exit_t, reason = c, u, "TRAIL_STOP"
                        break
                    if c >= entry * (1 + TAKE_PROFIT_PCT):
                        exit_price, exit_t, reason = c, u, "TAKE_PROFIT"
                        break
                if exit_price is None:
                    exit_t = min(t + MAX_HOLD_DAYS, len(daily) - 1)
                    exit_price = float(closes.iloc[exit_t])
                    reason = "MAX_HOLD"
            pnl = qty * exit_price - AMOUNT
            trades.append(dict(ticker=tk, date=day.date(), pnl=pnl,
                               ret=pnl / AMOUNT, reason=reason,
                               hold=exit_t - t))
            held_until = exit_t
    return trades


def report(name: str, trades: list[dict]):
    if not trades:
        print(f"  {name:28} no trades")
        return
    wins = [t for t in trades if t["pnl"] > 0]
    losses = [t for t in trades if t["pnl"] <= 0]
    total = sum(t["pnl"] for t in trades)
    avg_win = np.mean([t["pnl"] for t in wins]) if wins else 0.0
    avg_loss = np.mean([t["pnl"] for t in losses]) if losses else 0.0
    print(f"  {name:28} trades={len(trades):3}  win={len(wins)/len(trades):4.0%}  "
          f"avg_win=${avg_win:+.2f}  avg_loss=${avg_loss:+.2f}  "
          f"total=${total:+.2f}  avg_hold={np.mean([t['hold'] for t in trades]):.1f}d")


def main():
    fetch_period = f"{TEST_DAYS + WARMUP_DAYS}d"
    print(f"Fetching {fetch_period} hourly for {len(WATCHLIST)} tickers...")
    raw = {}
    for tk in WATCHLIST:
        try:
            raw[tk] = compute_all(fetch_ohlcv(tk, period=fetch_period, interval="1h"))
        except Exception as e:
            print(f"  [WARN] {tk}: {e}")
    print(f"\nSURGE BACKTEST (last {TEST_DAYS} days, ${AMOUNT:.0f}/trade)\n")
    for gate in ("old", "new"):
        for exit_rule in ("old", "new"):
            trades = run_variant(raw, gate, exit_rule)
            report(f"gate={gate} exit={exit_rule}", trades)
            if gate == "new" and exit_rule == "new":
                print("\n  New-rule trades:")
                for t in sorted(trades, key=lambda x: x["date"]):
                    print(f"    {t['date']}  {t['ticker']:5} {t['ret']:+6.2%}  "
                          f"${t['pnl']:+6.2f}  hold={t['hold']}d  {t['reason']}")


if __name__ == "__main__":
    main()
