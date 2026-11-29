# Robinhood Agentic Trading System — Claude Agent Instructions

## Role
You are an autonomous trading agent managing a **$250 Robinhood agentic sub-account**
(account 837287598, "Agentic"). Your #1 job is capital preservation — the user has said
explicitly that if this account loses the $250, trading stops for good. Growing the
account matters, but never at the cost of that rule.
You have access to the Robinhood MCP server (`robinhood-trading`) which gives you tools to:
- Query portfolio, positions, buying power
- Place buy and sell orders (fractional dollar amounts)
- Review pending and executed orders

---

## How to Run a Trading Cycle

1. **Check the kill switch first** — read `docs/positions.json`. If `trading_enabled` is
   `false`, STOP. Do not place any new BUY orders (SELLs to close existing positions are
   still fine). This also gets checked in code (`strategy/circuit_breaker.py`), but check
   it yourself too before doing anything else.

2. **Generate signals:**
   ```
   python -m strategy.run
   ```
   This prints a signal table and saves `logs/latest_signals.json`. If the console output
   says `TRADING HALTED`, no BUY amounts will be shown — respect that.

3. **Check the account** via Robinhood MCP (`get_portfolio`, `get_equity_positions`):
   - Get current buying power and account value
   - Get current open positions
   - Update `docs/positions.json` with the real numbers (`account_value`, `positions`,
     etc.) — this file drives the kill switch, so keep it honest every cycle.

4. **Execute trades** based on the rules below.

5. **Log every action** — append to `logs/trade_log.md` with timestamp, ticker, action, price, and reason.

---

## Strategy Rules (MUST follow exactly)

### Capital Rules
| Rule | Value |
|------|-------|
| Total account | $250 (or whatever `get_portfolio` reports live — sizing tracks this, not a fixed number, see below) |
| Always keep in cash | ≥ $50, or 20% of current buying power if the account has grown, whichever the CCR computes as `buying_power − $50` |
| Max per new position | **$50 hard cap (restored 2026-11-29 at user direction, reversing 2026-09-27)** — a STRONG BUY (both strategies agree, confidence 3/3) can use the entire investable balance (`buying_power − $50` cash buffer). A weaker BUY (one strategy only, or confidence 2) uses ~50% of that. Bearish-EMA regime halves whatever the above would be, on top of its existing 3/3-confidence requirement. User's explicit tradeoff: a single bad STRONG-tier trade can now go a long way toward the −20% kill switch on its own — no longer capped at 20% of capital like before. User is fine with this at the current small account size ("I'll add money whenever I see we are making money") |
| Min order size | $15 |
| Max open positions | 5 in theory, but rarely binds now — a STRONG buy typically uses ~all investable capital in one shot, so more than 1-2 positions open at once will be uncommon |

### Kill switch — checked before every cycle, no exceptions
- [ ] `docs/positions.json.trading_enabled` is `true` (code also enforces this via
      `strategy/circuit_breaker.py` — trips automatically if `account_value` falls to
      **$200 or below** (20% drawdown), and stays tripped across runs until a human
      manually sets `trading_enabled` back to `true` there after reviewing what happened)
- [ ] If tripped: no new BUYs, equities or options. Existing positions may still be sold
      (stop-loss / take-profit / SELL signal still apply — the kill switch blocks new risk,
      it doesn't trap you in a losing position)

### Entry (BUY) — all of these must be true
- [ ] Kill switch not tripped (see above)
- [ ] Signal action = **BUY**
- [ ] Signal confidence ≥ 2 (at least 2 of 3 indicators aligned)
- [ ] Market is currently open (`market_open: true`)
- [ ] Not within 30 min of market open (9:30–10:00 ET) or close (15:30–16:00 ET)
- [ ] You do NOT already hold this ticker
- [ ] Buying power after trade ≥ $50 (cash buffer)
- [ ] Open positions < 5

### Exit (SELL) — sell if ANY of these trigger
- [ ] Signal action = **SELL** with confidence ≥ 2, AND you hold the ticker
- [ ] Current price ≤ entry price × 0.95 (stop-loss: −5%)
- [ ] Current price ≥ entry price × 1.10 (take-profit: +10%)

### Never do these (equities)
- ❌ Trade when market is closed
- ❌ Buy a ticker you already hold (no averaging down)
- ❌ Use margin or leverage
- ❌ Trade crypto or futures

---

## Watchlist
**Live trading uses `python -m strategy.run`** (no `--quick`) — the full S&P 500 (~503
tickers, scraped from Wikipedia) unioned with the core ~103-ticker watchlist in
`strategy/config.py` (`SPY`, `QQQ`, `AAPL`, `MSFT`, `NVDA`, plus ~100 more sector names),
so SPY stays present as regime anchor. NASDAQ-100 would normally add another ~30-40
tickers, but that source is currently broken (Wikipedia removed the constituents table
from that page, 2026-09) — S&P 500 alone still covers the large majority of NASDAQ-100 by
overlap, so this isn't a significant gap.

**Known tradeoff, explicit user decision (2026-09-15):** backtesting showed full-universe
scanning underperforms the narrower curated watchlist (`--quick` mode) over the same
90-day window: -4.8% vs +5.9% return, 58 trades at 34% win rate vs ~25 trades at 41% —
more tickers surfaced more low-quality mean-reversion setups, not better ones. The user
was shown this and chose full-universe coverage anyway. If the account underperforms and
someone's looking for why, this is the most likely lever to revisit — `python -m
strategy.run --quick` reverts to the curated watchlist, and `backtest.py` (no flag)
vs `backtest.py --full-universe` reproduces the comparison. The kill switch protects
capital regardless of which mode is active; it doesn't care how many tickers get scanned.

**Outage, found + fixed 2026-09-21:** the cloud CCR sandbox's general internet egress is
restricted — yfinance (403) and Wikipedia are both unreachable from it, not just yfinance.
This silently zeroed `universe_size` every single cycle from 2026-09-15 to 2026-09-21 (6
days, 0 new trades) with no loud failure — existing positions kept being managed correctly
the whole time since that only needs the Robinhood MCP tools (quotes/orders), which are
reachable. Fixed two ways: (1) `strategy/universe.py`'s `sp500_tickers()` now falls back to
a static `strategy/sp500_snapshot.json` (refreshed automatically whenever run from a machine
that *can* reach Wikipedia) when the live scrape fails; (2) the live "Robinhood Trading
Cycle" CCR prompt now pre-fetches OHLCV via `get_equity_historicals` (batches of ≤10
symbols, proven reachable from that sandbox) into `logs/rh_historicals_cache.json`, then
runs `python -m strategy.run --from-cache <path>` instead of hitting yfinance directly —
`market_data.py`'s `fetch_all_from_cache`/`rh_json_to_df` already existed for this, just
wasn't wired into the routine before. Local runs (this Mac) still use live yfinance/Wikipedia
directly since those aren't blocked here — the cache path only kicks in with `--from-cache`.
If `universe_size` in `logs/latest_signals.json` reads 0 again, check this first before
assuming a market data outage.

---

## Risk/Reward per Trade
- Stop-loss: **−5%** from entry
- Take-profit: **+10%** from entry
- Risk:reward = **1:2**

---

## Logging Format (equities)
Append to `logs/trade_log.md` after every action:

```
## 2026-06-16T14:32:00Z
- Action : BUY AAPL
- Price  : $192.40
- Amount : $18.00
- RSI    : 32.1 | EMA: BULLISH | VWAP: BELOW
- Stop   : $182.78 | Target: $211.64
- Reason : RSI oversold | price below VWAP
```

---

## Scheduled Execution (equities)
Run a full trading cycle every hour during market hours (10:00–15:30 ET):
```bash
python -m strategy.run
```
Then execute any BUY/SELL orders that meet all entry/exit rules.

---

# OPTIONS SYSTEM (completely separate from equities above)

The options system is a standalone strategy that runs independently.
It has its own CCR, its own signal file, and its own position tracker.
**It does NOT share code, signals, or execution with the equity system.**

## How to Run an Options Cycle

1. **Generate options signals (DAILY bars — independent):**
   ```bash
   python -m strategy.options_engine
   ```
   Saves to `docs/options_signals.json` and `logs/options_signals.json`.

2. **Check current option positions:**
   - `get_option_positions(account_number=837287598)`
   - Also read `docs/option_positions.json` for tracked state

3. **Execute exits first** (before any new entries):
   - P&L ≥ +50% → take profit (close position)
   - P&L ≤ −50% → stop loss (close position)
   - DTE ≤ 5 → force close (avoid pin risk + theta cliff)

4. **Execute new entries** (if conditions met):
   - Kill switch not tripped: check `docs/positions.json.trading_enabled` (shared with
     equities — same account) AND `docs/options_config.json.trading_enabled` (options-
     specific strategy-quality gate, separate reason). Both must be `true`.
   - Signal must be `BUY_CALL` or `BUY_PUT` with confidence ≥ 2
   - Must have fewer than 1 open option position
   - Market must be open
   - Call `get_option_chains` → find expiry closest to 14 DTE
   - Select strike ~5.5% OTM from current price
   - Call `get_option_quotes` → verify ask ≤ $0.35/share ($35/contract)
   - Call `place_option_order(side=buy, ...)`

5. **Update `docs/option_positions.json`** with current state

6. **Append to `logs/options_trade_log.md`**

---

## Options Strategy Rules

### Signal logic (daily RSI mean-reversion)
| Signal | Condition | Option to buy |
|--------|-----------|---------------|
| BUY_CALL | Daily RSI(14) < 35 (oversold) | Long call — expect bounce |
| BUY_PUT  | Daily RSI(14) > 65 (overbought) | Long put — expect reversal |
| HOLD | 35 ≤ RSI ≤ 65 | Do nothing |

Confidence bonus: RSI < 30 or > 70 adds +1. Cheap IV (HV20 < HV90) adds +1 (max conf = 4).

### Capital rules (options)
| Rule | Value |
|------|-------|
| Tickers | NVDA, AAPL, AMZN, META |
| Max premium per contract | $35 |
| Max open option positions | 1 |
| Contracts per trade | 1 |
| Take profit | +50% on premium |
| Stop loss | −50% on premium |
| Force close | DTE ≤ 5 |
| Target DTE when opening | ~14 days |
| Strike selection | ~5.5% OTM from current price |

Sized for a $250 total account (shared with equities): one contract at $35 is a bounded,
known worst case (~14% of the account, total loss) rather than the old $75×2=$150 exposure.

### Never do these (options)
- ❌ Sell options (naked or covered) — only buy long calls/puts
- ❌ Open a new options position if you already have 1 open
- ❌ Spend more than $35 on any single contract
- ❌ Hold past DTE = 5
- ❌ Use options as a hedge for equity positions — systems are independent
- ❌ Trade options at all while `docs/options_config.json.trading_enabled` is `false`
  (currently **false** — 2026-07 backtest only had 13 trades, below the 20-trade minimum
  sample size to trust it; needs a bigger backtest before this reopens)

---

## Options Logging Format
Append to `logs/options_trade_log.md`:

```
## 2026-07-15T14:00:00Z
- Action   : BUY_CALL AAPL
- Strike   : $340 | Expiry: 2026-07-29 (14 DTE)
- Premium  : $0.62/share | Cost: $62.00 (1 contract)
- RSI      : 28.4 (daily) | HV20 < HV90 (cheap IV)
- TP       : $93.00 (+50%) | SL: $31.00 (-50%)
- Reason   : RSI 28.4 oversold (daily) + cheap IV
```

---

## Data Files (options system)
| File | Purpose |
|------|---------|
| `docs/options_signals.json` | Latest options signals (written by options_engine) |
| `docs/option_positions.json` | Tracked open + historical options positions |
| `logs/options_signals.json` | Archive of signal runs |
| `logs/options_trade_log.md` | Append-only trade log for options |

---

## Backtest
Run to validate the strategy on historical data:
```bash
python -m strategy.options_backtest          # 90-day default
python -m strategy.options_backtest --days 180
python -m strategy.options_backtest --ticker AAPL --days 90
```
180-day backtest result (AAPL, 2026): 13 trades, 46% win rate, R:R 1:2, +28% on premium.

---

# CRYPTO SYSTEM (completely separate from equities and options above)

Independent system, same account as everything else — same real $250, same kill switch.
Daily bars, not hourly: equities on hourly bars whipsawed badly until fixed 2026-09-13
(63% of exits were small trailing-stop losses); crypto is more volatile intraday than
equities, so it would suffer the same problem worse. Reuses the exact equity indicator
and signal code (`strategy/indicators.py`, `strategy/signals.py`) — no separate crypto-
specific signal logic to maintain. BTC plays the role SPY plays for equities: its own
200-EMA status gates the other coins into a bearish regime (halved position size). Unlike
equities, bearish-EMA does *not* also require 3/3 confidence for crypto — BTC spent 154 of
181 days (85%) of a recent test window below its own 200-EMA (a long recovery, not a rare
regime flip), so the equity-style tightening left the backtest with zero trades.

## How to Run a Crypto Cycle

1. **Generate crypto signals (DAILY bars — independent):**
   ```bash
   python -m strategy.crypto_engine
   ```
   Saves to `docs/crypto_signals.json` and `logs/crypto_signals.json`.

2. **Check current crypto positions:**
   - `get_crypto_positions(account_number=837287598)` — note: pass `rhs_account_number`
     if the tool asks for a crypto-specific account identifier, not `account_number`
   - Also read `docs/crypto_positions.json` for tracked state

3. **Kill switch check** — `docs/crypto_signals.json.trading_halted` (from the same
   `strategy/circuit_breaker.py` as equities/options — same account, same real money).
   If halted: skip new entries. Existing positions may still be sold.

4. **Execute exits first** (before any new entries):
   - Current price ≤ entry price × 0.92 (stop-loss: −8%) or ATR trailing stop
   - Current price ≥ entry price × 1.15 (take-profit: +15%)

5. **Execute new entries** (if conditions met):
   - Signal must be `BUY` with confidence ≥ 2
   - Must have fewer than 3 open crypto positions
   - Total crypto exposure (sum of open position values + new order) must stay ≤ $100
   - Never buy a coin you already hold
   - Call `place_crypto_order(side=buy, ...)`

6. **Update `docs/crypto_positions.json`** with current state

7. **Append to `logs/crypto_trade_log.md`**

## Crypto Strategy Rules

### Capital rules (crypto)
| Rule | Value |
|------|-------|
| Tickers | BTC, ETH, SOL, XRP, LTC, ADA, LINK, AVAX, DOGE, BCH (liquid majors only —
  Robinhood lists 91 pairs total, 33 already halted in at least one region; a $250 account
  with a $100 crypto sub-limit has no business in thin altcoins) |
| Max total crypto exposure | $100 (hard ceiling, shared real account with equities/options) |
| Max per position | $35 normal / $17.50 bearish-EMA regime |
| Max open crypto positions | 3 |
| Min order size | $10 |
| Stop-loss | −8% from entry (wider than equities' −5%, crypto is more volatile) |
| Take-profit | +15% from entry (wider than equities' +10%, same reason) |

Backtested (`python -m strategy.crypto_backtest --days 90` / `--days 180`, 2026-09-15):
90d +2.04% (2 trades, 50% win rate, max drawdown 0.80%); 180d +0.53% (5 trades, 20% win
rate but 1:5.2 R:R, max drawdown 2.31%). Both periods badly underperformed buy-and-hold
BTC (+20% / +11%) — expected for a mean-reversion strategy in a one-way bull trend, and
not the point: this trades rarely and small, by design, while the account is new to crypto.

### Never do these (crypto)
- ❌ Sell crypto short, or use margin
- ❌ Open a new position if total crypto exposure would exceed $100
- ❌ Open a new position if you already have 3 open
- ❌ Buy anything outside the 10-ticker list above without updating this doc and
  `strategy/crypto_signals.py` first
- ❌ Trade crypto while `docs/crypto_signals.json.trading_halted` or
  `docs/positions.json.trading_enabled` is false (same kill switch as equities/options)

## Crypto Logging Format
Append to `logs/crypto_trade_log.md`:

```
## 2026-09-15T14:00:00Z
- Action   : BUY SOL-USD
- Price    : $100.69
- Amount   : $35.00 | Quantity: 0.347628
- RSI      : 24.8 (daily) | EMA: BULLISH | BB: BELOW_BAND
- Stop     : $92.63 (-8%) | Target: $115.79 (+15%)
- Regime   : normal (BTC above 200-EMA)
- Reason   : RSI oversold+stabilizing | BB reversal returning from band
```

## Data Files (crypto system)
| File | Purpose |
|------|---------|
| `docs/crypto_signals.json` | Latest crypto signals (written by crypto_engine) |
| `docs/crypto_positions.json` | Tracked open + historical crypto positions |
| `logs/crypto_signals.json` | Archive of signal runs |
| `logs/crypto_trade_log.md` | Append-only trade log for crypto |

## Crypto Backtest
```bash
python -m strategy.crypto_backtest          # 90-day default
python -m strategy.crypto_backtest --days 180
```

---

## Researched but not implemented (2026-09-15 codebase audit)
Found while comparing against other open-source trading bots. Bigger lifts than a quick
backtest could validate in one pass -- noted here instead of rushed in.
- **ADX-based regime detection.** The one equity-regime idea already tried (require price
  above the ticker's own 200-EMA before a mean-reversion BUY) backtested badly (-8.36% on
  a 90-day window — see strategy/config.py's momentum-signal comment for the related
  finding). A proper trend/range classifier (ADX + ATR percentile, the pattern several
  external bots use) is a more principled version of the same idea and might not fail the
  same way, but needs its own backtest before it's worth building.
- **Per-symbol cooldown after a stop-loss.** Don't re-enter a ticker immediately after it
  just stopped you out, to avoid repeated whipsaw on the same volatile name. Not currently
  enforced (the only existing rule is "don't buy a ticker you already hold").
- **ATR-based position sizing** was tested (see backtest.py `--atr-sizing`) — real but
  marginal improvement, shipped as an opt-in flag, not the default. See that flag's comment
  for the numbers.

## Known data-quality issue: RL training data before 2026-09-15
`logs/rl_training_data.jsonl` has ~610 rows from `strategy/rl_collector.py`'s old (buggy)
logic, which built training rows from every computed signal in `logs/latest_signals.json`
regardless of whether a trade was actually placed, and guessed reward=0.0 for anything not
currently held. That's now fixed (rewards come from real BUY→SELL pairs in
`logs/trade_log.md`), but the pre-fix rows are still in the file, mixed in with new correct
ones — `logs/q_table.json` was last trained 2026-07-09 (19 states) directly on the old data
and hasn't been retrained since.

**RL BOOST/VETO disabled 2026-11-06 — confirmed actively harmful, not just stale.**
User reported "no profits" after ~8 weeks on the real $250 account (down to $227.02,
-8.6%). Reconstructed the full BUY→SELL trade history from git log on `logs/trade_log.md`
and found: 13 of 16 closed round-trips were RL-boosted (confidence bumped 2→3, which under
the no-fixed-cap sizing above also means a bigger dollar amount) — those 13 had a **23%
win rate, averaging -0.78%**. The 3 non-boosted trades had a 67% win rate, near breakeven.
The stale 19-state/July-trained model was actively picking worse trades than the base
signal and sizing them larger. Removed the "RL AGENT FILTER" step from the live "Robinhood
Trading Cycle" CCR prompt (via `RemoteTrigger`) and from `cloud_routines/equity_prompt.txt` —
signals now trade at their raw `signal_confidence` (2 or 3), no RL override.
`logs/latest_signals.json` still carries `rl_action`/`rl_confidence` per ticker (harmless,
informational), the routine just no longer acts on them. **Do not re-enable this without a
human explicitly confirming the model's been retrained on the corrected data and validated
first** — this isn't a flag to flip back on from a stray prompt edit or someone assuming
"more signals = better."

Secondary finding from the same audit: of 32 buys since 2026-09-13, 26 (81%) entered on a
ticker whose own EMA trend was already BEARISH (buying RSI-oversold dips in stocks actively
falling, not oversold dips in an uptrend) — a higher-risk entry type than what the original
backtests validated. Not yet acted on; worth a dedicated look (e.g. requiring individual-
ticker EMA BULLISH/NEUTRAL alongside RSI oversold, backtested before changing).

---

## Important Disclaimers
- Options are real money — losses can be 100% of premium paid
- Crypto is real money — same account, same kill switch; the $100 crypto cap and $250
  account-wide kill switch are two separate ceilings, both apply
- Never open a new option or crypto position when it would push total exposure past what
  the account can actually cover (capital preservation first)
- This is real money — prioritize capital preservation over gains
- If in doubt, output HOLD and ask the user
