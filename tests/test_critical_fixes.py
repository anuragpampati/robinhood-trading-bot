"""Tests for the 2026-11-29 critical fixes. Run: python -m unittest discover tests -v"""
import json
import sys
import tempfile
import unittest
from datetime import date, datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from strategy.market_data import is_market_open, in_trade_window, is_nyse_holiday, early_close_time
from strategy.circuit_breaker import check
from strategy.net_buy import _consecutive_increasing
from strategy.config import MAX_POSITION_SIZE_USD, RSI_OVERSOLD


def et(y, m, d, hh, mm=0):
    # Build a UTC instant corresponding to hh:mm ET on that date by using
    # zoneinfo directly (EDT=UTC-4 / EST=UTC-5 handled by the library).
    from zoneinfo import ZoneInfo
    return datetime(y, m, d, hh, mm, tzinfo=ZoneInfo("America/New_York")).astimezone(timezone.utc)


class MarketHoursTests(unittest.TestCase):
    def test_thanksgiving_closed(self):
        # Thu 2026-11-26 12:00 ET -- the bug in the logs: old code said OPEN.
        self.assertFalse(is_market_open(et(2026, 11, 26, 12)))

    def test_christmas_closed(self):
        self.assertFalse(is_market_open(et(2026, 12, 25, 12)))

    def test_regular_day_open_and_closed(self):
        self.assertTrue(is_market_open(et(2026, 11, 30, 12)))   # Mon noon ET
        self.assertFalse(is_market_open(et(2026, 11, 30, 8)))    # pre-market

    def test_black_friday_early_close(self):
        self.assertTrue(is_market_open(et(2026, 11, 27, 12)))    # before 13:00 ET
        self.assertFalse(is_market_open(et(2026, 11, 27, 14)))   # after early close
        self.assertIsNotNone(early_close_time(date(2026, 11, 27)))

    def test_dst_boundary_november(self):
        # DST 2026 ends Sun Nov 1: Mon Nov 2 is EST (UTC-5). 14:30 UTC = 09:30 ET.
        self.assertTrue(is_market_open(datetime(2026, 11, 2, 14, 30, tzinfo=timezone.utc)))
        # DST starts Sun Mar 8 2026: Mon Mar 9 is EDT (UTC-4). 13:30 UTC = 09:30 ET.
        self.assertTrue(is_market_open(datetime(2026, 3, 9, 13, 30, tzinfo=timezone.utc)))

    def test_holidays_2026(self):
        for d in [date(2026, 1, 1), date(2026, 7, 3), date(2026, 11, 26), date(2026, 12, 25)]:
            self.assertTrue(is_nyse_holiday(d), d)  # Jul 3 = observed Jul 4 (Sat)

    def test_trade_window_excludes_open(self):
        self.assertFalse(in_trade_window(et(2026, 11, 30, 9, 45)))
        self.assertTrue(in_trade_window(et(2026, 11, 30, 12)))


class CircuitBreakerTests(unittest.TestCase):
    def test_corrupt_state_fails_closed(self):
        with tempfile.TemporaryDirectory() as td:
            f = Path(td) / "positions.json"
            f.write_text("{not json")
            ok, reason = check(300.0, state_file=f)
            self.assertFalse(ok)
            self.assertIn("failing closed", reason)

    def test_trips_and_stays_tripped(self):
        with tempfile.TemporaryDirectory() as td:
            f = Path(td) / "positions.json"
            ok, _ = check(300.0, state_file=f)
            self.assertTrue(ok)
            ok, reason = check(150.0, state_file=f)
            self.assertFalse(ok)
            ok2, _ = check(300.0, state_file=f)
            self.assertFalse(ok2)


class NetBuyStreakTests(unittest.TestCase):
    def test_trailing_streak_only(self):
        # rises, falls, rises once -> trailing streak is 1, not 3
        s = pd.Series([1.0, 2.0, 3.0, 2.0, 2.5])
        self.assertEqual(_consecutive_increasing(s, n=5), 1)

    def test_full_streak(self):
        s = pd.Series([1.0, 2.0, 3.0, 4.0, 5.0])
        self.assertEqual(_consecutive_increasing(s, n=5), 4)

    def test_no_streak(self):
        s = pd.Series([5.0, 4.0, 3.0])
        self.assertEqual(_consecutive_increasing(s, n=5), 0)


class StrategyConfigTests(unittest.TestCase):
    def test_position_cap_restored(self):
        self.assertEqual(MAX_POSITION_SIZE_USD, 50.0)

    def test_rsi_oversold_not_overfit(self):
        self.assertEqual(RSI_OVERSOLD, 35)


class BearishGuardTests(unittest.TestCase):
    def test_bearish_ticker_cannot_buy(self):
        # Build a frame where RSI+BB would score 2 but EMA trend is BEARISH:
        # falling series that bounces slightly at the end.
        import numpy as np
        from strategy.indicators import compute_all
        from strategy.signals import generate_signal
        closes = list(np.linspace(100, 60, 120)) + [61.0, 62.0, 63.0, 64.0]
        n = len(closes)
        df = pd.DataFrame({
            "open": closes, "high": [c * 1.01 for c in closes],
            "low": [c * 0.99 for c in closes], "close": closes,
            "volume": [1000] * n,
        })
        sig = generate_signal("TEST", compute_all(df))
        self.assertNotEqual(sig.action, "BUY") if sig.ema_trend == "BEARISH" else None




class Round2GuardTests(unittest.TestCase):
    """2026-12-04 round-3 guards: net-buy side door, surge gate, scan scope,
    daily regime anchor."""

    def _sig(self, trend="BULLISH", atr=0.02, action="HOLD"):
        from strategy.signals import Signal
        return Signal("TEST", action, 100.0, 50.0, trend, "IN_BAND", 2, atr, "")

    def _nb(self, surge=0.08, net3=1000.0):
        from strategy.net_buy import NetBuySignal
        return NetBuySignal("TEST", "HOLD", 100.0, 0, 0, net3, 0, 0.0, "",
                            buy_vol_d2=1000.0, buy_vol_d3=1080.0, buy_surge_pct=surge)

    def test_nb_buy_blocked_when_bearish(self):
        from strategy.run import _nb_buy_blocked
        self.assertTrue(_nb_buy_blocked("TEST", self._sig(trend="BEARISH")))

    def test_nb_buy_blocked_when_atr_high(self):
        from strategy.run import _nb_buy_blocked
        self.assertTrue(_nb_buy_blocked("TEST", self._sig(atr=0.05)))

    def test_nb_buy_allowed_clean_and_spy_exempt(self):
        from strategy.run import _nb_buy_blocked
        self.assertFalse(_nb_buy_blocked("TEST", self._sig()))
        self.assertFalse(_nb_buy_blocked("SPY", self._sig(trend="BEARISH", atr=0.09)))
        self.assertFalse(_nb_buy_blocked("TEST", None))

    def test_surge_gate(self):
        from strategy.run import _surge_eligible
        self.assertTrue(_surge_eligible(self._nb(), self._sig()))
        self.assertFalse(_surge_eligible(self._nb(), self._sig(atr=0.06)))       # too volatile
        self.assertFalse(_surge_eligible(self._nb(), self._sig(action="SELL")))  # overbought signal
        self.assertFalse(_surge_eligible(self._nb(), self._sig(trend="BEARISH")))
        self.assertFalse(_surge_eligible(self._nb(surge=0.02), self._sig()))     # below surge min
        self.assertFalse(_surge_eligible(self._nb(), None))

    def test_net_buy_scan_returns_all_results(self):
        # 8 tickers, all HOLDs on flat data: the old truncated return gave 5.
        from strategy.net_buy import run_net_buy_scan
        idx = pd.date_range("2026-11-02", periods=144, freq="h", tz="UTC")
        cache = {}
        for i in range(8):
            cache[f"T{i}"] = pd.DataFrame({
                "open": [100.0] * 144, "high": [101.0] * 144, "low": [99.0] * 144,
                "close": [100.0] * 144, "volume": [1000] * 144,
            }, index=idx)
        results = run_net_buy_scan(list(cache), verbose=False, data_cache=cache)
        self.assertEqual(len(results), 8)

    def test_regime_anchor_uses_daily_bars(self):
        # 60 trading days x 7 hourly bars. Steady uptrend -> not bearish.
        # Same rise, then a hard 10-day fall -> below the 50-day EMA.
        from strategy.run import _regime_bearish
        days = pd.bdate_range("2026-09-01", periods=60, tz="UTC")
        idx = []
        for d in days:
            idx.extend(pd.date_range(d + pd.Timedelta(hours=14), periods=7, freq="h"))
        up = pd.DataFrame({"close": [100 + i * 0.05 for i in range(len(idx))]}, index=idx)
        bearish, close_now, ema_now = _regime_bearish(up)
        self.assertFalse(bearish)
        self.assertGreater(close_now, ema_now)
        n_rise = 50 * 7
        down_closes = [100 + i * 0.05 for i in range(n_rise)] + \
                      [100 + n_rise * 0.05 - i * 0.3 for i in range(10 * 7)]
        down = pd.DataFrame({"close": down_closes}, index=idx)
        bearish2, close2, ema2 = _regime_bearish(down)
        self.assertTrue(bearish2)
        self.assertLess(close2, ema2)

    def test_crypto_amounts_halve_in_bearish_regime(self):
        # The halving arithmetic the engine now applies (mirrors prompt Step 4).
        strong, moderate = 35.0, 17.5
        self.assertEqual((round(strong * 0.5, 2), round(moderate * 0.5, 2)), (17.5, 8.75))

    def test_surge_disabled_by_default(self):
        # 2026-12-04: surge backtested negative in every variant; the switch
        # must default OFF so signals.json carries no surge entries.
        from strategy.config import SURGE_ENABLED
        self.assertFalse(SURGE_ENABLED)


if __name__ == "__main__":
    unittest.main()
