"""
Net Buy Trend Strategy
----------------------
Logic:
  - Calculate daily net buying pressure (buys minus sells, approximated from OHLCV)
  - If net buy pressure increases for 3 consecutive days  → BUY on day 3
  - Sell when net buy reverses after a run (momentum exhaustion)

Net buy pressure per day:
  buy_vol  = ((close - low)  / (high - low)) * volume
  sell_vol = ((high - close) / (high - low)) * volume
  net_buy  = buy_vol - sell_vol   (positive = buyers winning)
"""

from dataclasses import dataclass, field
from concurrent.futures import ThreadPoolExecutor, as_completed
import pandas as pd
import numpy as np
try:
    import yfinance as yf
except ImportError:
    yf = None  # cloud sandbox — cache path skips yfinance

TOP_N_RESULTS = 20        # show top N buy/sell signals from full scan
PARALLEL_WORKERS = 30     # concurrent yfinance downloads
BUY_SURGE_MIN = 0.05      # 5% intraday buy-volume surge threshold


@dataclass
class NetBuySignal:
    ticker: str
    action: str           # "BUY" | "SELL" | "HOLD"
    price: float
    net_buy_d1: float     # net buy 3 days ago
    net_buy_d2: float     # net buy 2 days ago
    net_buy_d3: float     # net buy yesterday (most recent)
    trend_days: int       # consecutive days of increasing net buy
    obv_slope: float      # OBV 5-day slope (positive = rising)
    reason: str
    score: float = field(default=0.0)   # ranking score (higher = stronger signal)
    buy_vol_d2: float = field(default=0.0)   # buy volume prior day
    buy_vol_d3: float = field(default=0.0)   # buy volume most recent day
    buy_surge_pct: float = field(default=0.0)  # (buy_vol_d3 - buy_vol_d2) / buy_vol_d2


def _fetch_daily(ticker: str, period: str = "30d") -> pd.DataFrame:
    df = yf.download(ticker, period=period, interval="1d",
                     auto_adjust=True, progress=False)
    if df.empty:
        raise ValueError(f"No data for {ticker}")
    df.columns = [c.lower() if isinstance(c, str) else c[0].lower() for c in df.columns]
    return df


def _net_buy_series(df: pd.DataFrame) -> pd.Series:
    spread = (df["high"] - df["low"]).replace(0, np.nan)
    buy_vol  = ((df["close"] - df["low"])  / spread) * df["volume"]
    sell_vol = ((df["high"]  - df["close"]) / spread) * df["volume"]
    return (buy_vol - sell_vol).fillna(0)


def _obv(df: pd.DataFrame) -> pd.Series:
    direction = np.sign(df["close"].diff().fillna(0))
    return (direction * df["volume"]).cumsum()


def _consecutive_increasing(series: pd.Series, n: int = 5) -> int:
    """Length of the *trailing* run of consecutive increases.

    Fixed 2026-11-29: the old `(diff>0).cumprod().sum()` counted increases
    anywhere in the window (and broke after the first decrease), so a series
    that rose, fell, then rose once could report a 3+ "streak" it did not
    have -- feeding false BUY signals. Now count backwards from the end
    and stop at the first non-increase.
    """
    s = series.iloc[-n:]
    diffs = s.diff().dropna()
    streak = 0
    for inc in reversed(diffs.tolist()):
        if inc > 0:
            streak += 1
        else:
            break
    return streak


def _score(sig: NetBuySignal) -> float:
    """
    Rank buy signals by quality:
      - longer streak = better
      - faster OBV growth = better
      - larger net buy D3 vs D1 = better acceleration
    """
    if sig.action == "BUY":
        acceleration = (sig.net_buy_d3 - sig.net_buy_d1) / (abs(sig.net_buy_d1) + 1)
        return sig.trend_days * 10 + (sig.obv_slope / 1e6) + acceleration / 1e6
    if sig.action == "SELL":
        reversal = (sig.net_buy_d2 - sig.net_buy_d3) / (abs(sig.net_buy_d2) + 1)
        return reversal / 1e6
    return 0.0


def _analyze_daily_df(ticker: str, df: pd.DataFrame) -> NetBuySignal:
    """Core net buy analysis on a daily OHLCV DataFrame."""
    net_buy = _net_buy_series(df)
    obv     = _obv(df)

    nb = net_buy.iloc[-3:].values
    if len(nb) < 3:
        raise ValueError("Not enough data")
    d1, d2, d3 = float(nb[0]), float(nb[1]), float(nb[2])

    trend_days = _consecutive_increasing(net_buy, n=5)

    obv_vals  = obv.iloc[-5:].values
    obv_slope = float(np.polyfit(range(len(obv_vals)), obv_vals, 1)[0])

    price = float(df["close"].iloc[-1])

    # Buy volume surge fields
    spread = (df["high"] - df["low"]).replace(0, np.nan)
    buy_vol_series = ((df["close"] - df["low"]) / spread * df["volume"]).fillna(0)
    bv2 = float(buy_vol_series.iloc[-2]) if len(buy_vol_series) >= 2 else 0.0
    bv3 = float(buy_vol_series.iloc[-1])
    surge_pct = (bv3 - bv2) / bv2 if bv2 > 0 else 0.0

    if trend_days >= 3 and obv_slope > 0 and d1 < d2 < d3:
        reason = (
            f"Net buy ↑ {trend_days}d streak: "
            f"{d1/1e6:.2f}M → {d2/1e6:.2f}M → {d3/1e6:.2f}M | OBV +{obv_slope/1e6:.1f}M/day"
        )
        sig = NetBuySignal(ticker, "BUY", price, d1, d2, d3, trend_days, obv_slope, reason,
                           buy_vol_d2=bv2, buy_vol_d3=bv3, buy_surge_pct=surge_pct)
        sig.score = _score(sig)
        return sig

    if trend_days == 0 and d2 > d3 and obv_slope < 0:
        reason = (
            f"Net buy reversed: {d2/1e6:.2f}M → {d3/1e6:.2f}M | OBV {obv_slope/1e6:.1f}M/day"
        )
        sig = NetBuySignal(ticker, "SELL", price, d1, d2, d3, trend_days, obv_slope, reason,
                           buy_vol_d2=bv2, buy_vol_d3=bv3, buy_surge_pct=surge_pct)
        sig.score = _score(sig)
        return sig

    reason = f"{trend_days}d streak | latest {d3/1e6:.2f}M | OBV {obv_slope/1e6:.1f}M/day"
    return NetBuySignal(ticker, "HOLD", price, d1, d2, d3, trend_days, obv_slope, reason,
                        score=0.0, buy_vol_d2=bv2, buy_vol_d3=bv3, buy_surge_pct=surge_pct)


def analyze_net_buy(ticker: str) -> NetBuySignal:
    """Fetch daily data via yfinance and analyze net buy trend."""
    return _analyze_daily_df(ticker, _fetch_daily(ticker))


def analyze_net_buy_from_df(ticker: str, df_hourly: pd.DataFrame) -> NetBuySignal:
    """Analyze net buy trend from a pre-fetched hourly DataFrame (no yfinance)."""
    daily = df_hourly.resample("D").agg(
        {"open": "first", "high": "max", "low": "min", "close": "last", "volume": "sum"}
    ).dropna(subset=["close"])
    return _analyze_daily_df(ticker, daily)


def run_net_buy_scan(
    tickers: list[str],
    workers: int = PARALLEL_WORKERS,
    top_n: int = TOP_N_RESULTS,
    verbose: bool = True,
    data_cache: dict | None = None,
) -> list[NetBuySignal]:
    """
    Scan *tickers* in parallel. Returns ALL signals: BUYs ranked by score,
    then SELLs, then HOLDs. (top_n is retained for signature compatibility
    but no longer truncates -- see the note at the return.)

    data_cache: optional dict of {ticker: hourly_df} from Robinhood historicals.
    When provided, skips yfinance and uses pre-fetched data instead.
    """
    total = len(tickers)
    results: list[NetBuySignal] = []
    errors = 0

    if verbose:
        src = "cached data" if data_cache else f"{workers} parallel workers"
        print(f"  Scanning {total} tickers ({src})...")

    def _fetch_one(ticker):
        if data_cache and ticker in data_cache:
            return analyze_net_buy_from_df(ticker, data_cache[ticker])
        return analyze_net_buy(ticker)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {pool.submit(_fetch_one, t): t for t in tickers}
        done = 0
        for future in as_completed(futures):
            done += 1
            if verbose and done % 50 == 0:
                print(f"  [{done}/{total}] scanned...", flush=True)
            try:
                results.append(future.result())
            except Exception:
                errors += 1

    if verbose:
        buys  = sum(1 for r in results if r.action == "BUY")
        sells = sum(1 for r in results if r.action == "SELL")
        print(f"  Done. {len(results)} scanned | {buys} BUY | {sells} SELL | {errors} errors")

    buys  = sorted([r for r in results if r.action == "BUY"],  key=lambda x: x.score, reverse=True)
    sells = sorted([r for r in results if r.action == "SELL"], key=lambda x: x.score, reverse=True)
    holds = [r for r in results if r.action == "HOLD"]

    # Return EVERYTHING (fixed 2026-12-04): the old `buys[:top_n] + sells +
    # holds[:5]` truncation was a display concern leaking into logic --
    # run.py builds its actionable list and the surge scan from this return
    # value, so net-buy signals past #20 and surge candidates sitting in
    # HOLD territory were silently dropped. Callers slice for display.
    return buys + sells + holds
