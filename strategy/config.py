"""Trading strategy configuration for a $250 Robinhood agentic account."""

# ── Capital & position sizing ─────────────────────────────────────────────────
# Matches the live "Agentic" account (837287598) balance as of 2026-09-13: $248.49
# cash, zero open positions. Re-check via get_portfolio before trusting this if
# it's been a while -- this constant drifts from reality, it doesn't sync to it.
TOTAL_CAPITAL = 250.0          # USD funded in agentic account
CASH_BUFFER = 50.0             # always keep this much uninvested (20%)
TRADEABLE_CAPITAL = TOTAL_CAPITAL - CASH_BUFFER  # $200

# No fixed per-position dollar cap (removed 2026-09-27, explicit user decision: "buy as
# much as you can in the available balance which you think can bring up profits"). A
# STRONG buy signal can now use the entire investable balance (buying_power/cash minus
# CASH_BUFFER); weaker signals and a bearish regime scale that down (see run.py /
# backtest.py -- the discount fractions live next to where they're applied, not here).
# Sizing tracks the CURRENT balance, not the original $250, so it compounds automatically
# as the user adds capital -- no config change needed when that happens.
# Explicit tradeoff accepted: concentration risk is much higher now -- a single bad
# STRONG-tier trade can go a long way toward the -20% kill switch on its own, where before
# it was capped at 20% of capital. User is fine with this at the current small account
# size and plans to add more capital once the strategy proves itself.
MIN_TRADE_SIZE = 15.0          # don't place orders smaller than this
# Per-position cap RESTORED 2026-11-29 (user directed fixing critical defects,
# reversing the 2026-09-27 no-cap decision below in the comment history):
# 20% of the original $250 account. No signal, however strong, may put more
# than this into one name -- the no-cap era let a single STRONG trade use the
# whole investable balance and go a long way toward the -20% kill switch on
# its own, in a strategy whose live win rate did not justify that concentration.
MAX_POSITION_SIZE_USD = 50.0
MAX_OPEN_POSITIONS = 5         # rarely binds now -- a STRONG buy uses ~all investable
                                # capital, so this mostly just caps MODERATE-tier
                                # diversification, not a routine constraint

# ── Hard kill switch (does not reset -- unlike DAILY/WEEKLY_LOSS_HALT below) ──
# Permanently blocks new BUYs once account_value drops this fraction below
# TOTAL_CAPITAL. Tripped state is persisted to docs/positions.json and stays
# tripped across runs/restarts until a human sets trading_enabled back to true
# there. See strategy/circuit_breaker.py.
ACCOUNT_KILL_SWITCH_PCT = 0.20   # 20% drawdown from $250 = $200 floor

# ── Watchlist ─────────────────────────────────────────────────────────────────
# 103 tickers: core + sector themes (Space, Quantum, Drones, Nuclear, Photonics,
# CPU, Physical AI, AI Utilities, AI Power, AI Connectivity, AI Hardware, AI Applications)
WATCHLIST = [
    # Market ETFs
    "SPY", "QQQ", "IWM",
    # Mega-cap tech
    "AAPL", "MSFT", "NVDA", "AMD", "INTC", "QCOM", "AVGO", "MU", "CRM",
    # Big tech / growth
    "AMZN", "GOOGL", "META", "TSLA", "NFLX", "UBER", "COIN", "SNAP",
    # Robinhood-popular
    "PLTR", "SOFI", "HOOD", "RIVN", "ARM",
    # Finance
    "JPM", "BAC", "GS", "C", "WFC",
    # Healthcare
    "JNJ", "PFE", "MRNA",
    # Consumer
    "DIS", "SBUX", "MCD", "WMT", "TGT",
    # Industrial / Auto
    "BA", "GE", "F", "GM",
    # Energy
    "XOM", "CVX",
    # Fintech / payments
    "PYPL", "SQ",
    # High-growth
    "SHOP", "RBLX", "DKNG", "ORCL",
    # AI & data companies
    "SNOW", "AI", "SOUN",
    # AI data center infrastructure
    "SMCI", "VRT", "DELL", "EQIX",
    # Semiconductor equipment & advanced chips
    "AMAT", "LRCX", "KLAC", "MRVL", "TXN", "ASML",
    # Space
    "RKLB", "ASTS", "PL", "RDW",
    # Physical AI — robotics, autonomous driving, industrial automation
    "ISRG", "SYM", "MBLY", "TER", "ROK", "AUR", "LAZR",
    # Quantum computing
    "IONQ", "RGTI", "QBTS", "INFQ",
    # Drones & defense
    "ONDS", "AVAV", "KTOS", "MRCY",
    # Nuclear energy
    "OKLO", "UUUU", "GEV", "LEU",
    # Photonics
    "AAOI", "LITE", "COHR", "AEHR",
    # CPU / advanced packaging
    "AMKR", "TSM",
    # AI Utilities (compute/mining)
    "IREN", "NBIS", "CIFR", "CRWV",
    # AI Power
    "EOSE", "BE", "NVTS",
    # AI Connectivity
    "ALAB", "CRDO",
    # AI Applications
    "NOW", "CRWD",
]

# ── Fibonacci target levels (upside Fibonacci levels by ticker) ───────────────
# Reference price targets for dashboard display. NOT used for automated exits.
FIB_TARGETS: dict[str, float] = {
    # Space
    "RKLB": 92, "ASTS": 79, "PL": 26, "RDW": 8,
    # Quantum
    "IONQ": 44, "RGTI": 16, "QBTS": 20, "INFQ": 10,
    # Drones
    "ONDS": 7, "AVAV": 174, "KTOS": 52, "MRCY": 104,
    # Nuclear
    "OKLO": 50, "UUUU": 12, "GEV": 906, "LEU": 132,
    # Photonics
    "AAOI": 103, "LITE": 636, "COHR": 311, "AEHR": 59,
    # CPU
    "AMD": 515, "INTC": 120, "ARM": 304, "AMKR": 64,
    # Physical AI
    "TSLA": 382, "AMZN": 230, "GOOGL": 357, "ISRG": 397,
    # AI Utilities
    "IREN": 31, "NBIS": 213, "CIFR": 17, "CRWV": 67,
    # AI Power
    "EOSE": 4, "BE": 265, "NVTS": 13, "VRT": 282,
    # AI Connectivity
    "AVGO": 334, "ALAB": 341, "CRDO": 210, "MRVL": 225,
    # AI Hardware
    "NVDA": 192, "TSM": 419, "ASML": 1732, "MU": 869,
    # AI Applications
    "PLTR": 121, "NOW": 104, "CRWD": 171, "SNOW": 181,
}

# ── Sector groups (for dashboard Sectors panel) ───────────────────────────────
SECTOR_GROUPS: dict[str, list[str]] = {
    "Space":          ["RKLB", "ASTS", "PL", "RDW"],
    "Quantum":        ["IONQ", "RGTI", "QBTS", "INFQ"],
    "Drones":         ["ONDS", "AVAV", "KTOS", "MRCY"],
    "Nuclear":        ["OKLO", "UUUU", "GEV", "LEU"],
    "Photonics":      ["AAOI", "LITE", "COHR", "AEHR"],
    "CPU":            ["AMD", "INTC", "ARM", "AMKR"],
    "Physical AI":    ["TSLA", "AMZN", "GOOGL", "ISRG"],
    "AI Utilities":   ["IREN", "NBIS", "CIFR", "CRWV"],
    "AI Power":       ["EOSE", "BE", "NVTS", "VRT"],
    "AI Connectivity":["AVGO", "ALAB", "CRDO", "MRVL"],
    "AI Hardware":    ["NVDA", "TSM", "ASML", "MU"],
    "AI Applications":["PLTR", "NOW", "CRWD", "SNOW"],
}

# ── RSI parameters ───────────────────────────────────────────────────────────
RSI_PERIOD = 14
RSI_OVERSOLD = 35              # restored 2026-11-29: the raise to 40 was fitted to
                                # just 8 trades (25% win rate) on 2026-10-30/11-02 --
                                # classic small-sample overfitting, and RSI<40 is not
                                # "oversold" by any standard definition. Back to the
                                # original, literature-standard 35 used in HOW_IT_WORKS.
RSI_OVERBOUGHT = 70            # sell signal threshold (let winners run past 65)

# ── EMA parameters ───────────────────────────────────────────────────────────
EMA_FAST = 9
EMA_SLOW = 21

# ── ATR parameters ───────────────────────────────────────────────────────────
ATR_PERIOD = 14
ATR_VOLATILITY_THRESHOLD = 0.03  # skip trade if ATR/price > 3% (too volatile)

# ── Risk management ───────────────────────────────────────────────────────────
STOP_LOSS_PCT = 0.05           # 5% below entry → exit
TAKE_PROFIT_PCT = 0.10         # 10% above entry → exit
MIN_SIGNALS_TO_TRADE = 2       # need at least 2/3 indicators aligned

# ── Circuit breakers ──────────────────────────────────────────────────────────
# Halt all new buys if account drops this much from prior reference value.
# CCR writes peak_value + week_start_value to positions.json each cycle.
DAILY_LOSS_HALT   = 0.03   # 3 % drop from prior-day close → no new buys today
WEEKLY_LOSS_HALT  = 0.05   # 5 % drop from Monday open → no new buys this week
# NOTE: single-position concentration is no longer capped (see the position-sizing
# comment above) -- these daily/weekly halts are now the main brake on a bad STRONG-tier
# trade, along with the hard -20% kill switch. They don't prevent one trade from being
# large; they stop new buys once the damage from one shows up in account value.

# ── Momentum signal thresholds — never wired in, tested 2026-09-13 ───────────
# Idea: catch EMA-trending stocks with elevated volume (e.g. META) as a BUY
# alongside RSI mean-reversion, using these thresholds. Backtested as an extra
# BUY path in strategy/signals.py: net negative in 3 of 4 windows (30d, 60d,
# 90d worse; only 180d better) — it added trade volume that diluted returns
# more often than not. Left unwired. Re-test with real data before reviving,
# don't just re-enable on intuition.
MOMENTUM_RSI_MIN = 45   # must have some upside momentum already
MOMENTUM_RSI_MAX = 62   # not yet overbought
MOMENTUM_VOL_MIN = 1.3  # volume ≥ 30% above 20-bar average confirms real buying interest

# ── Surge strategy switch ─────────────────────────────────────────────────────
# DISABLED 2026-12-04. The surge strategy (buy a >=5% buy-volume spike, sell
# next day) produced every live trade in Dec 2026 but had never been
# backtested. surge_backtest.py (90d, $40/trade, 787-948 signals) found it
# negative-expectancy in EVERY variant: -$0.30/trade with the original gate
# and exit, improving to -$0.13/trade with the 2026-12-04 gate/exit fixes --
# better, but still a losing signal in a falling market. run.py emits no
# surge_signals while this is False, which also idles the prompt's
# intraday-surge tracker. Re-enable only with a positive out-of-sample
# backtest, not on a good week.
SURGE_ENABLED = False

# ── Market data ───────────────────────────────────────────────────────────────
DATA_PERIOD = "60d"            # lookback window for indicator warmup
DATA_INTERVAL = "1h"           # 1-hour bars
VOLUME_LOOKBACK = 20           # days for avg-volume filter

# ── Market regime filter ──────────────────────────────────────────────────────
# RSI panic filter (extreme only)
MARKET_REGIME_RSI_MIN = 30
# 200-period EMA regime: if SPY close < SPY EMA200 → bearish trend
# Effect: position size halved, require 3/3 signal confidence
EMA200_PERIOD = 200   # still used for crypto's BTC anchor (daily bars = a true
                      # 200-day EMA there). Equities no longer use this column
                      # for the regime -- see REGIME_TREND_DAYS below.
# Equity regime anchor (2026-12-04): SPY daily close vs a 50-day EMA computed
# on daily bars resampled from the hourly series. The old anchor was the
# ema200 column on HOURLY bars (~30 trading days) -- mislabeled as a 200-day
# trend, it kept the account in the halved-size / 3-of-3 regime almost
# continuously. 50 daily bars is also the longest honest trend the 60-day
# data window can support in both the yfinance and Robinhood-cache paths.
REGIME_TREND_DAYS = 50
BEARISH_EMA_SIZE_FRACTION = 0.5   # halves whatever normal-regime sizing would be
BEARISH_EMA_MIN_CONFIDENCE = 3    # require 3/3 vs normal 2/3

# ── ATR trailing stop ─────────────────────────────────────────────────────────
ATR_STOP_MULTIPLIER = 2.0   # initial stop = entry − ATR_STOP_MULTIPLIER × ATR (wider = less whipsaw on hourly bars)
MIN_HOLD_BARS = 3           # don't fire ATR stop in first N bars — gives trade room to breathe
TRAIL_LOCK1_PROFIT  = 0.04 # when profit ≥ +4 %, ratchet stop to entry + 1.5 % (widened 2026-12-01: 90d backtest avg win $1.18→$2.26, return −3.46%→−2.98%)
TRAIL_LOCK1_STOP    = 0.015
TRAIL_LOCK2_PROFIT  = 0.07 # when profit ≥ +7 %, ratchet stop to entry + 4 % (widened 2026-12-01, same backtest)
TRAIL_LOCK2_STOP    = 0.04

# ── Market hours (ET) ─────────────────────────────────────────────────────────
MARKET_OPEN_HOUR = 9
MARKET_OPEN_MINUTE = 30
MARKET_CLOSE_HOUR = 16
AVOID_FIRST_MINUTES = 30       # skip first 30 min (volatile open)
AVOID_LAST_MINUTES = 30        # skip last 30 min (volatile close)
