"""Fetch OHLCV market data — yfinance (local) or Robinhood historicals cache (cloud)."""

import json
try:
    import yfinance as yf
except ImportError:
    yf = None  # cloud sandbox — use --from-cache path instead
import pandas as pd
from datetime import datetime, timezone, timedelta
from .config import (
    DATA_PERIOD, DATA_INTERVAL, WATCHLIST,
    MARKET_OPEN_HOUR, MARKET_OPEN_MINUTE, MARKET_CLOSE_HOUR,
    AVOID_FIRST_MINUTES, AVOID_LAST_MINUTES,
)


def fetch_ohlcv(ticker: str, period: str = DATA_PERIOD, interval: str = DATA_INTERVAL) -> pd.DataFrame:
    """Return OHLCV DataFrame for *ticker*. Raises on empty data."""
    if yf is None:
        raise ImportError("yfinance not available; use --from-cache instead")
    df = yf.download(ticker, period=period, interval=interval,
                     auto_adjust=True, progress=False)
    if df.empty:
        raise ValueError(f"No data returned for {ticker}")
    df.index = pd.to_datetime(df.index, utc=True)
    df.columns = [c.lower() if isinstance(c, str) else c[0].lower() for c in df.columns]
    return df


def fetch_all_watchlist(watchlist: list[str] = WATCHLIST) -> dict[str, pd.DataFrame]:
    """Fetch OHLCV for every ticker in *watchlist*. Skips failures."""
    result = {}
    for ticker in watchlist:
        try:
            result[ticker] = fetch_ohlcv(ticker)
        except Exception as exc:
            print(f"[WARN] {ticker}: {exc}")
    return result


def rh_json_to_df(data_points: list[dict]) -> pd.DataFrame:
    """Convert Robinhood get_equity_historicals data_points to an OHLCV DataFrame.

    Expects each element to have: begins_at, open_price, high_price, low_price,
    close_price, volume (strings/numbers as returned by the MCP tool).
    """
    rows = [
        {
            "open":   float(dp["open_price"]),
            "high":   float(dp["high_price"]),
            "low":    float(dp["low_price"]),
            "close":  float(dp["close_price"]),
            "volume": float(dp.get("volume", 0) or 0),
        }
        for dp in data_points
        if float(dp.get("close_price", 0) or 0) > 0  # skip empty bars
    ]
    index = pd.to_datetime(
        [dp["begins_at"] for dp in data_points
         if float(dp.get("close_price", 0) or 0) > 0],
        utc=True,
    )
    df = pd.DataFrame(rows, index=index)
    return df.sort_index()


def fetch_all_from_cache(cache_path: str) -> dict[str, pd.DataFrame]:
    """Load pre-fetched Robinhood historicals from a JSON cache file.

    The file must be a dict mapping ticker → list[data_point], where each
    data_point is a Robinhood historicals object (begins_at, *_price, volume).
    """
    with open(cache_path) as f:
        cache = json.load(f)
    result = {}
    for ticker, data_points in cache.items():
        try:
            df = rh_json_to_df(data_points)
            if df.empty:
                print(f"[WARN] {ticker}: empty after conversion")
            else:
                result[ticker] = df
        except Exception as exc:
            print(f"[WARN] {ticker}: {exc}")
    return result


try:
    from zoneinfo import ZoneInfo
    _ET = ZoneInfo("America/New_York")
except Exception:  # pragma: no cover - zoneinfo is stdlib on py3.9+
    _ET = timezone(timedelta(hours=-5))


def _et_now() -> datetime:
    """Current time in America/New_York (real DST rules via zoneinfo)."""
    return datetime.now(timezone.utc).astimezone(_ET)


def _nth_weekday(year: int, month: int, weekday: int, n: int):
    from datetime import date as _date
    d = _date(year, month, 1)
    offset = (weekday - d.weekday()) % 7
    return d + timedelta(days=offset + 7 * (n - 1))


def _last_weekday(year: int, month: int, weekday: int):
    from datetime import date as _date
    if month == 12:
        d = _date(year, 12, 31)
    else:
        d = _date(year, month + 1, 1) - timedelta(days=1)
    return d - timedelta(days=(d.weekday() - weekday) % 7)


def _observed(d):
    """NYSE observed-holiday shift: Sat -> Fri, Sun -> Mon."""
    from datetime import date as _date
    if d.weekday() == 5:
        return d - timedelta(days=1)
    if d.weekday() == 6:
        return d + timedelta(days=1)
    return d


def _easter(year: int):
    # Anonymous Gregorian computus
    a = year % 19; b = year // 100; c = year % 100
    dd = b // 4; e = b % 4; f = (b + 8) // 25; g = (b - f + 1) // 3
    h = (19 * a + b - dd - g + 15) % 30; i = c // 4; k = c % 4
    l = (32 + 2 * e + 2 * i - h - k) % 7; m = (a + 11 * h + 22 * l) // 451
    month = (h + l - 7 * m + 114) // 31; day = ((h + l - 7 * m + 114) % 31) + 1
    from datetime import date as _date
    return _date(year, month, day)


def nyse_holidays(year: int) -> set:
    """NYSE full-day holidays for *year* (with observed shifts)."""
    from datetime import date as _date
    hols = {
        _observed(_date(year, 1, 1)),          # New Year's Day
        _nth_weekday(year, 1, 0, 3),           # MLK Day (3rd Mon Jan)
        _nth_weekday(year, 2, 0, 3),           # Washington's Birthday
        _easter(year) - timedelta(days=2),     # Good Friday
        _last_weekday(year, 5, 0),             # Memorial Day (last Mon May)
        _observed(_date(year, 6, 19)),         # Juneteenth
        _observed(_date(year, 7, 4)),          # Independence Day
        _nth_weekday(year, 9, 0, 1),           # Labor Day
        _nth_weekday(year, 11, 3, 4),          # Thanksgiving (4th Thu Nov)
        _observed(_date(year, 12, 25)),        # Christmas
    }
    # New Year's Day falling on Saturday is observed the Friday of the
    # *previous* year by NYSE (market was closed 2021-12-31, not 2022-01-??).
    jan1_next = _date(year + 1, 1, 1)
    if jan1_next.weekday() == 5:
        hols.add(_date(year, 12, 31))
    return hols


def is_nyse_holiday(d) -> bool:
    return d in nyse_holidays(d.year)


def early_close_time(d):
    """Return 13:00 ET close datetime for early-close days, else None."""
    from datetime import date as _date
    early_dates = {
        _nth_weekday(d.year, 11, 3, 4) + timedelta(days=1),  # day after Thanksgiving
        _date(d.year, 12, 24),                               # Christmas Eve
        _date(d.year, 7, 3),                                 # day before Independence Day
    }
    # Early close only applies when the date is a trading day and, for
    # Jul 3 / Dec 24, when the holiday itself falls on the next weekday.
    if d not in early_dates:
        return None
    if is_nyse_holiday(d) or d.weekday() >= 5:
        return None
    if d.month == 12 and _date(d.year, 12, 25).weekday() >= 5:
        return None
    if d.month == 7 and _date(d.year, 7, 4).weekday() >= 5:
        return None
    return datetime(d.year, d.month, d.day, 13, 0, tzinfo=_ET)


def _close_for(local: datetime) -> datetime:
    ec = early_close_time(local.date())
    if ec is not None:
        return ec
    return local.replace(hour=MARKET_CLOSE_HOUR, minute=0, second=0, microsecond=0)


def is_market_open(now: datetime | None = None) -> bool:
    """True if NYSE is currently open (real ET, holidays + early closes)."""
    local = now.astimezone(_ET) if now is not None else _et_now()
    if local.weekday() >= 5:
        return False
    if is_nyse_holiday(local.date()):
        return False
    open_time = local.replace(hour=MARKET_OPEN_HOUR, minute=MARKET_OPEN_MINUTE, second=0, microsecond=0)
    return open_time <= local <= _close_for(local)


def in_trade_window(now: datetime | None = None) -> bool:
    """True if the market is open AND outside the volatile first/last N minutes.

    This is the actual gate BUY signals should respect -- CLAUDE.md and
    config.py (AVOID_FIRST_MINUTES / AVOID_LAST_MINUTES) have documented this
    rule from the start, but until now nothing outside backtest.py's separate
    in_trade_window() actually enforced it live: run.py only ever checked
    is_market_open(), so the live system was willing to buy in the first/last
    30 minutes even though the backtest that validated the strategy never did.
    """
    if not is_market_open(now):
        return False
    local = now.astimezone(_ET) if now is not None else _et_now()
    open_time = local.replace(hour=MARKET_OPEN_HOUR, minute=MARKET_OPEN_MINUTE, second=0, microsecond=0)
    close_time = _close_for(local)
    return (open_time + timedelta(minutes=AVOID_FIRST_MINUTES)) <= local <= (close_time - timedelta(minutes=AVOID_LAST_MINUTES))


