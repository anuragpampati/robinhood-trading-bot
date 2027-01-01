# Learning Log — Robinhood Agentic Account

> Auto-maintained by daily learning CCR agent.

---

## 2026-12-03
- Trades analysed: 0 new closed pairs today (4 open: ROK/AMKR/XOM/NBIS surge, sell_date=2026-12-04); cumulative: 12 closed round-trips
- Win rate: 33% overall (surge: 75% [n=4 recent: ASTS/MRVL/ONDS WIN, VRT LOSS]; normal: 25% [n≤11 cumulative, 0/3 in recent log entries]); momentum: n/a [unwired]
- EMA-trend win rate: BULLISH entry 60% (3/5 recent), BEARISH entry 0% (1/1 recent)
- Config changes: none — RSI_OVERSOLD=35 (n_normal<5 → NO_CHANGE); MOMENTUM_VOL_MIN: n=0 momentum trades (NO_CHANGE); ATR_VOLATILITY_THRESHOLD: avg_hold ~22h >> 2h (NO_CHANGE)
- Backtest: SKIPPED (NO_CHANGE — no threshold adjustments; yfinance proxy blocked in this environment regardless)
- RL samples: 647/200 (READY — +0 new rows today; 19 states in Q-table)
- Notes: Account $223.23, 4 open surge positions (ROK/AMKR/XOM/NBIS all bearish_ema, sell_date=2026-12-04). BP=$104.70. Market BEARISH_EMA regime. Trade log trimmed: 66 entries remain. RL READY (647/200) — do NOT re-enable RL boost/veto without human validation per CLAUDE.md 2026-11-06 note.

---

## 2026-11-26
- Trades analysed: 0 new closed pairs today (no new BUY→SELL exits; IT intraday_surge still open, sell_date=today but price $184.76 < avg_cost $187.14 so surge date exit didn't trigger; market closed Thanksgiving)
- Win rate: 45.5% overall (normal: 45.5% [n=11]; momentum: n/a [n=0 — unwired]; surge: n/a [n≤3 — insufficient data])
- EMA-trend win rate: BEARISH entry underperforming (see CLAUDE.md 2026-11-06 audit note); BULLISH slightly better
- Config changes: none — RSI_OVERSOLD=40 (at clamp max, 45.5% in [40%,65%] hold band → NO_CHANGE); MOMENTUM_VOL_MIN: n=0 momentum trades (NO_CHANGE); ATR_VOLATILITY_THRESHOLD: avg_hold ~24h >> 2h (NO_CHANGE)
- Backtest: SKIPPED (NO_CHANGE — no threshold adjustments; yfinance proxy blocked in this environment regardless)
- RL samples: 641/200 (READY — +0 new rows today; 19 states in Q-table)
- Notes: Account $221.72, 1 open position (IT intraday_surge, entered 2026-11-25T17:22Z, bearish_ema regime, -1.3%; sell_date was today but market closed for Thanksgiving). BP=$179.19. Market BEARISH_EMA regime. Trade log trimmed: 62 entries remain. RL READY (641/200) — NOTE: do NOT re-enable RL boost/veto without human validation per CLAUDE.md 2026-11-06 note.

---

## 2026-11-25
- Trades analysed: 0 new closed pairs today (no new BUY→SELL exits; IT intraday_surge still open); cumulative normal: 11 trades, 45.5% win rate
- Win rate: 45.5% overall (normal: 45.5% [n=11]; momentum: n/a [n=0 — unwired]; surge: n/a [n≤3 — insufficient data])
- EMA-trend win rate: BEARISH entry underperforming (see CLAUDE.md 2026-11-06 audit note); BULLISH slightly better
- Config changes: none — RSI_OVERSOLD=40 (at clamp max, 45.5% in [40%,65%] hold band → NO_CHANGE); MOMENTUM_VOL_MIN: n=0 momentum trades (NO_CHANGE); ATR_VOLATILITY_THRESHOLD: avg_hold ~24h >> 2h (NO_CHANGE)
- Backtest: SKIPPED — Yahoo Finance proxy blocked (403, recurring in this environment); prior metrics retained
- RL samples: 641/200 (READY — +0 new rows today; 19 states in Q-table)
- Notes: Account $221.89, 1 open position (IT intraday_surge, entered 2026-11-25T17:22Z, bearish_ema regime, -0.85%). Buying power $179.19. Market BEARISH_EMA regime (SPY $718 vs EMA200 ~$749). Trade log trimmed: 58 entries remain (last 48h). RL READY (641/200 samples) — run: python3.13 -m strategy.rl_agent --train to activate Q-learning (NOTE: do NOT re-enable RL boost/veto without human validation per CLAUDE.md 2026-11-06 note).

---

## 2026-09-11
- Trades analysed: 0 new closed pairs today (trade log trimmed to last 2 days; no new BUY→SELL exits since SBUX close on 2026-09-10); cumulative ~26 closed (13W/13L)
- Win rate: 50.0% overall (normal: 50.0% [n≈26]; momentum: n/a [n=0]; surge: n/a [n=0])
- EMA-trend win rate: BULLISH ~50% (historical); BEARISH ~50% (historical)
- Config changes: none — RSI_OVERSOLD: 50.0% in [40%,65%] hold band (NO_CHANGE, n≥5); MOMENTUM_VOL_MIN: n=0 momentum trades (n<3, NO_CHANGE); ATR_VOLATILITY_THRESHOLD: avg_hold>>2h, n<3 (NO_CHANGE)
- Backtest: SKIPPED — Yahoo Finance network access blocked by environment policy (403, 35th+ consecutive session); prior metrics retained (null — blocked before first persist)
- RL samples: 603/200 (READY — RL collector failed: yfinance not installed, pip network timeout; no new rows added today; 19 states in Q-table)
- Notes: Account $98.49 (0 positions). Market regime shifted PANIC+bearish_ema → normal today (SPY RSI 50.3, SPY > EMA200). Both recent trades (NFLX, SBUX) were losses in BEARISH EMA / PANIC regime — regime suppression working as designed. All BUY signals today blocked by $0.49 buying-power headroom above $50 buffer. pip install timing out in this environment (PyPI blocked); yfinance unavailable so rl_collector and backtest cannot run. Run: python -m strategy.rl_agent --train to activate Q-learning (603 samples, 19 Q-states ready).

## 2026-09-10
- Trades analysed: 2 closed pairs (NFLX BUY→SELL -0.33%; SBUX BUY→SELL -1.4%)
- Win rate: 0% overall (normal: 0% [n=2]; momentum: n/a [n=0]; surge: n/a [n=0])
- EMA-trend win rate: BEARISH entry 0% (n=2); BULLISH entry n/a (n=0)
- Config changes: none — RSI_OVERSOLD: n_trades=2 < 5 required (NO_CHANGE); MOMENTUM_VOL_MIN: n=0 momentum trades (n<3, NO_CHANGE); ATR_VOLATILITY_THRESHOLD: avg_hold ~22.5h >> 2h (NO_CHANGE)
- Backtest: SKIPPED — Yahoo Finance proxy blocked (403, recurring); prior metrics retained (null — backtest never succeeded in this environment)
- RL samples: 603/200 (READY — +1 new row today; 19 states in Q-table)
- Notes: Account $98.49, 0 equity positions. PANIC regime (SPY RSI ~27) + bearish_ema suppressed all buys. Both recent trades were losses on BEARISH EMA entries in oversold conditions — consistent with bearish regime. Backtest blocked by network policy. Trade log trimmed: 5 entries remain.

## 2026-09-08
- Trades analysed: 0 closed pairs (1 open position: NFLX BUY @ $76.83 on 2026-09-08, still held; no complete BUY→SELL round-trips in last 30 log entries)
- Win rate: n/a — no closed trades in log (normal: n/a [n=0 new]; momentum: n/a [n=0 trades ever]; surge: n/a [n=0 trades ever]); historical reference (from 2026-08-11): normal 50.0% (7W/7L, n=14, avg_pnl −0.51%, avg_hold ~137h)
- EMA-trend win rate: historical BULLISH entry 50.0% (n=12); BEARISH entry 50.0% (n=2)
- Config changes: none — RSI_OVERSOLD: historical win_rate=50.0% in [40%,65%] (NO_CHANGE, n=14≥5); MOMENTUM_VOL_MIN: n=0 momentum trades (n<3, NO_CHANGE); ATR_VOLATILITY_THRESHOLD: avg_hold ~137h >> 2h (NO_CHANGE)
- Backtest: SKIPPED — Yahoo Finance proxy blocked (403, 32+ consecutive sessions); prior metrics retained (+9.29% return, 15.29% max drawdown, 39.6% win rate, 227 trades, R:R 1.78)
- RL samples: 600/200 (READY — +10 new rows today; 19 states in Q-table)
- Notes: Account $98.99, 1 equity position (NFLX BUY @ $76.83, pnl=−0.07%, stop $75.40, target $84.51). Buying power $52.14 ($2.14 above buffer — very limited new buys). RSI BUY candidates deferred (SBUX RSI 22.8, SHOP RSI 29.2). Trade log trimmed: 4 entries remain. RL READY (600/200 samples, 19 Q-states) — run: python -m strategy.rl_agent --train to activate Q-learning.

## 2026-08-31
- Trades analysed: 0 closed pairs (3 open positions: PYPL -2.15%, HOOD -0.80%, BE -2.36%; no complete BUY→SELL round-trips in last 30 log entries)
- Win rate: n/a — no closed trades (normal: n/a [n=0]; momentum: n/a [n=0]; surge: n/a [n=0])
- Config changes: none — n_trades < 3 for all strategy types; NO_CHANGE (insufficient data for any threshold adjustment)
- Backtest: SKIPPED — yfinance proxy blocked (403, recurring); prior metrics retained (+9.29% return, 39.6% win rate, R:R 1.78, 227 trades)
- RL samples: 561/200 (READY — +3 new rows today; 19 states in Q-table)
- Notes: Account $94.56, buying power $50.36 (only $0.36 above buffer — no new buys possible). All 3 positions slightly underwater but above stop-loss levels. BE close to ATR stop ($203.23). Regime: normal (BULLISH EMA). Trade log trimmed: 1 entry remains. RL exceeds 200 target — run: python -m strategy.rl_agent --train to activate Q-learning.

## 2026-08-28
- Trades analysed: 0 closed pairs (4 open positions: PYPL, HOOD, BE [opened today], RKLB [opened 2026-08-26, last trimmed entry]; no complete BUY→SELL round-trips in last 30 log entries)
- Win rate: n/a — no closed trades (normal: n/a [n=0]; momentum: n/a [n=0]; surge: n/a [n=0])
- Config changes: none — n_trades < 3 for all strategy types; NO_CHANGE (insufficient data for any threshold adjustment)
- Backtest: SKIPPED — yfinance proxy blocked (403, recurring); prior metrics retained (+9.29% return, 39.6% win rate, R:R 1.78, 227 trades)
- RL samples: 558/200 (READY — +6 new rows today; 19 states in Q-table)
- Notes: Account $95.08 (3 open positions: PYPL -0.3%, HOOD -1.3%, BE -0.3%; all entered today at RSI oversold). Buying power $50.36 (only $0.36 above buffer — no new buys possible). Regime: normal (BULLISH EMA). Log trimmed: 7 entries remain (last 48h). RL exceeds 200 target (558 samples) — run: python -m strategy.rl_agent --train to activate Q-learning.

## 2026-08-13
- Trades analysed: 0 closed pairs (1 open position: GOOGL BUY @ $342.92 on 2026-08-12, still held; no complete BUY→SELL round-trips in log)
- Win rate: n/a — no closed trades (normal: n/a [n=0]; momentum: n/a [n=0]; surge: n/a [n=0])
- Config changes: none — n_trades < 3 for all strategy types; NO_CHANGE (insufficient data for any threshold adjustment)
- Backtest: SKIPPED — yfinance proxy blocked (403, consecutive sessions); prior metrics retained (+9.29% return, 15.29% max drawdown, 39.6% win rate, 227 trades, R:R 1.78)
- RL samples: 516/200 (READY — +3 new rows today; 19 states in Q-table)
- Notes: Account $97.89 (+0.65% week), 1 equity position (GOOGL +1.02%, trail_stop $338.18, target $377.21), buying power $50.40 (only $0.40 above buffer — no new buys possible). Regime: normal (BULLISH EMA). Log trimmed to 9 entries. RL exceeds 200 target (516 samples, 19 Q-states) — run: python -m strategy.rl_agent --train to activate Q-learning.

## 2026-08-11
- Trades analysed: 14 closed (7W/7L); +1 new exit today: SYM +2.13% (96h/net-buy-SELL/BULLISH EMA)
- Win rate: 50.0% overall (normal: 50.0% [n=14, 7W/7L, avg_pnl -0.51%, avg_hold ~137h]; momentum: n/a [n=0]; surge: n/a [n=0])
- EMA-trend win rate: BULLISH entry 50.0% (6W/6L, n=12); BEARISH entry 50.0% (1W/1L, n=2)
- Config changes: none — RSI_OVERSOLD: win_rate=50.0% in [40%,65%] (NO_CHANGE, n=14≥5); MOMENTUM_VOL_MIN: n=0 momentum trades (n<3, NO_CHANGE); ATR_VOLATILITY_THRESHOLD: avg_hold ~137h >>2h (NO_CHANGE)
- Backtest: SKIPPED — yfinance proxy blocked (403, 19+ consecutive sessions); prior metrics retained (+9.29% return, 15.29% max drawdown, 39.6% win rate, 227 trades, R:R 1.78)
- RL samples: 506/200 (READY — +6 new rows today; 19 states in Q-table)
- Notes: Account $97.40, 0 equity positions (SYM closed +2.13% via net-buy SELL signal, 96h hold). Win rate improved from 46.2% to 50.0% with SYM exit. All thresholds unchanged — win rate stable in [40%,65%] hold band. Backtest proxy blocked 19+ sessions; prior metrics retained. RL far exceeds 200 target (506 samples) — run: python -m strategy.rl_agent --train to activate Q-learning. Log trimmed to 11 entries.

## 2026-08-07
- Trades analysed: 0 closed pairs (3 positions opened today — SYM/MU/TER — all still open; no complete BUY→SELL round-trips in log)
- Win rate: n/a — no closed trades (normal: n/a [n=0]; momentum: n/a [n=0]; surge: n/a [n=0])
- Config changes: none — n_trades < 3 for all strategy types; NO_CHANGE (insufficient data for any threshold adjustment)
- Backtest: SKIPPED — yfinance proxy blocked (403) consecutive sessions; prior metrics retained (+9.29% return, 15.29% max drawdown, 39.6% win rate, 227 trades, R:R 1.78)
- RL samples: 493/200 (READY — +14 new rows today; 19 states in Q-table)
- Notes: Account $97.78 (+0.04% today), 3 equity positions (SYM pnl=-0.37%, MU pnl=+0.26%, TER pnl=-1.06%), buying power $52.74. Regime: normal (BULLISH EMA). Capital fully deployed with $50 buffer. RL far exceeds 200 target (493 samples, 19 Q-states) — run: python -m strategy.rl_agent --train to activate Q-learning. Trade log trimmed to 12 entries.

## 2026-08-05
- Trades analysed: 0 closed pairs (trade log trimmed to last 48h — only SUMMARY entries, no complete round-trips visible); historical reference from accumulated log: normal 54.5% (n=11), BULLISH EMA 55.6%, BEARISH EMA 50.0%
- Win rate: n/a in-log (normal: 54.5% historical [n=11], momentum: n/a [n=0 trades ever], surge: n/a [n=0 trades ever])
- Config changes: none — RSI_OVERSOLD: historical win_rate=54.5% in [40%,65%] (NO_CHANGE, n=11≥5); MOMENTUM_VOL_MIN: n=0 momentum trades (n<3, NO_CHANGE); ATR_VOLATILITY_THRESHOLD: avg_hold ~182h >> 2h (NO_CHANGE)
- Backtest: SKIPPED — yfinance proxy blocked (403) again; prior metrics retained (+9.29% return, 15.29% max drawdown, 39.6% win rate, 227 trades, R:R 1.78)
- RL samples: 476/200 (READY — +4 new rows today; 19 states in Q-table)
- Notes: Account $97.74 cash-only (−2.3% from $100 start), 0 equity positions, regime normal. All recent RSI signals overbought (CRWD 86.5%, ORCL 85.7%, SHOP 84.2%). Capital bind persists: only $47.74 above $50 buffer — any $50 BUY would breach buffer. RL far exceeds 200 target (476 samples, 19 states). Backtest proxy blocked for 15+ consecutive sessions; live performance shows normal strategy win_rate stable at 54.5%. Run: python -m strategy.rl_agent --train to activate Q-learning.

## 2026-08-04
- Trades analysed: 0 closed pairs (trade log trimmed to last 48h — only SUMMARY entries, no complete round-trips visible)
- Win rate: n/a — no closed trades in log (normal: n/a; momentum: n/a — 0 trades; surge: n/a — 0 trades); historical reference: normal 54.5% (n=11), BULLISH EMA 55.6%, BEARISH EMA 50.0%
- Config changes: none — RSI_OVERSOLD: historical win_rate=54.5% in [40%,65%] (NO_CHANGE, n=11≥5); MOMENTUM_VOL_MIN: n=0 momentum trades (n<3, NO_CHANGE); ATR_VOLATILITY_THRESHOLD: avg_hold~153h>>2h (NO_CHANGE); NO_CHANGE applied
- Backtest: SKIPPED — yfinance proxy blocked (403) again; prior metrics retained (+9.29% return, 15.29% max drawdown, 39.6% win rate, 227 trades, R:R 1.78)
- RL samples: 472/200 (READY — +33 new rows today; 19 states in Q-table)
- Notes: Account $97.74 (-2.3% from $100 start), 0 equity positions, regime normal. All RSI signals overbought (massive RSI SELL list — SPY 83.1, CRWD 86.5, ORCL 85.7) but nothing held. INTC/AVAV signals skipped due to insufficient buying power ($47.74 above buffer < $50 min). RL far exceeds 200 target (472 samples) — run: python -m strategy.rl_agent --train to activate Q-learning.

## 2026-08-03
- Trades analysed: 0 closed pairs (trade log trimmed to last 48h — only 5 SUMMARY entries, no complete round-trips visible)
- Win rate: n/a — no closed trades in log (normal: n/a, momentum: n/a — 0 trades, surge: n/a — 0 trades)
- Config changes: none — all strategy types below minimum sample thresholds (n<3 for all types); NO_CHANGE
- Backtest: SKIPPED — yfinance proxy blocked (403) again; prior 14d metrics retained (+9.29% return, 15.29% max drawdown, 39.6% win rate, 227 trades, R:R 1.78)
- RL samples: 439/200 (READY — +16 new rows today; 19 states in Q-table)
- Notes: Account $97.74, 0 equity positions (AAPL sold between 14:21–16:18 ET today, proceeds settling $30.29). Regime: normal (SPY above EMA200). Multiple RSI SELL signals in market (MSFT 85.7, GOOGL 84.2, CRWD 84.0) but nothing held. RL exceeded 200 target long ago (439 samples) — run: python -m strategy.rl_agent --train to activate Q-learning. Trade log trimmed to 5 entries.

## 2026-07-23
- Trades analysed: 9 closed (same as prior day — no new exits); 1 open (PLTR -0.21%, bearish_ema regime)
- Win rate: 55.6% overall (normal: 55.6% — 5W/4L, avg_pnl +0.07%, avg_hold ~182h; momentum: n/a — 0 trades; surge: n/a — 0 trades)
- EMA-trend win rate: BULLISH entry 55.6% (9/9 closed trades); BEARISH entry n/a (0 closed — PLTR bearish entry still open)
- Config changes: none — RSI_OVERSOLD: win_rate=55.6% in [40%,65%] range, NO_CHANGE (n=9≥5); MOMENTUM_VOL_MIN: no momentum entries (n<3), NO_CHANGE; ATR_VOLATILITY_THRESHOLD: avg_hold ~182h >> 2h, NO_CHANGE
- Backtest: SKIPPED — yfinance proxy blocked (403). Prior 365d metrics retained: +9.29% return, 15.3% drawdown, 39.6% win rate
- RL samples: 407/200 (READY — +6 new rows today; 19 states in Q-table)
- Notes: No new exits today. PLTR entered 2026-07-23 at $123.53, bearish_ema regime, $50 position. Market in PANIC (SPY RSI <30) + bearish_ema most of the day. Account $100.14, peak $101.68. Buying power $50.24 (at buffer limit). RL exceeds 200 target — run: python -m strategy.rl_agent --train

## 2026-07-22
- Trades analysed: 9 closed (RKLB +2.93%, SMCI +2.41%, GS -2.46%, DELL -6.01%, DKNG +0.71%, AUR -4.10%, WMT +5.28%, DIS -2.28%, JPM +4.13%); 0 open
- Win rate: 55.6% overall (normal: 55.6% — 5W/4L, avg_pnl +0.07%, avg_hold ~182h; momentum: n/a — 0 trades; surge: n/a — 0 trades)
- EMA-trend win rate: BULLISH entry 55.6% (9/9 trades); BEARISH entry n/a (0 trades)
- Config changes: none — RSI_OVERSOLD: win_rate=55.6% in [40%,65%] range, NO_CHANGE (n=9≥5); MOMENTUM_VOL_MIN: no momentum entries (n<3), NO_CHANGE; ATR_VOLATILITY_THRESHOLD: avg_hold ~182h >> 2h, NO_CHANGE
- Backtest: SKIPPED — yfinance proxy blocked (403). Prior 365d metrics retained: +9.29% return, 15.3% drawdown, 39.6% win rate
- RL samples: 401/200 (READY — +6 new rows today; 19 states in Q-table)
- Notes: JPM closed today +4.13% via signal sell (net-buy reversal + OBV decline). Account $100.24 — above $100 start. No open equity positions; buying power $84.62 (cash-buffer bind preventing new entries at $50 order size). 3 strong RSI buy candidates visible after hours: PLTR, GEV, NOW. Log trimmed to 10 entries.

## 2026-07-15
- Trades analysed: 3 closed (DELL -6.01%, DKNG +0.71%, AUR -4.10%; 2 open: WMT/JPM)
- Win rate: 33.3% overall (normal: 33.3% — 1W/2L; momentum: n/a — 0 trades; surge: n/a — 0 trades)
- Config changes: none — RSI_OVERSOLD: n=3 < 5 (need ≥5); MOMENTUM_VOL_MIN: no momentum-strategy closed trades (n<3); ATR_VOLATILITY_THRESHOLD: avg_hold ~140h > 2h, rule not triggered
- Backtest: SKIPPED — yfinance proxy blocked (403). Prior metrics retained: +9.29% 365d return, 15.3% drawdown, 39.6% win rate
- RL samples: 380/200 (READY — +4 new rows collected today; 19 states in Q-table)
- Notes: AUR exited 2026-07-15 at -4.1% via ATR trailing stop (held ~48h). RKLB sold between 2026-07-14T18:11 and 2026-07-15T15:15 (explicit entry trimmed from log). WMT +1.8%/JPM +4.2% still held. Account $100.11. Log trimmed to 12 entries. RL exceeds 200 target — ready to train Q-agent.

## 2026-07-13
- Trades analysed: 4 cumulative closed (SMCI +2.41%, GS -2.46%, RKLB +2.93%, DELL -6.01%; 4 open: WMT/DKNG/JPM/AUR)
- Win rate: 50.0% overall (normal: 50.0% — 2W/2L; momentum: n/a — 0 trades; surge: n/a — 0 trades)
- Config changes: none — RSI_OVERSOLD: n=4 < 5 (need ≥5); MOMENTUM_VOL_MIN: no momentum-strategy closed trades (n<3); ATR_VOLATILITY_THRESHOLD: avg_hold ~53h > 2h threshold, rule not triggered
- Backtest: SKIPPED — yfinance proxy blocked (403). Prior metrics retained: +9.29% 365d return, 15.3% drawdown, 39.6% win rate
- RL samples: 376/200 (READY — exceeds target; +10 new rows collected today)
- Notes: DELL exited at -6.01% via ATR trailing stop (held ~3.5d). AUR entered 2026-07-13 at $6.18. Account at $100.94. Log trimmed to 6/15 entries. RL has 19 states learned, Q-table veto active.

## 2026-07-10
- Trades analysed: 3 (RKLB +2.93%, GS -2.46%, SMCI +2.41%; 4 open: WMT/DKNG/JPM/DELL)
- Win rate: 66.7% overall (normal: 66.7% — 2W/1L; momentum: n/a; surge: n/a)
- Config changes: none — RSI_OVERSOLD: n=3 < 5 (need ≥5); MOMENTUM_VOL_MIN: no momentum entries in log; ATR_VOLATILITY_THRESHOLD: avg_hold 31h > 2h, avg_pnl +0.99% > 0
- Backtest: SKIPPED — yfinance proxy blocked (403). Prior metrics retained: +9.29% 365d return, 15.3% drawdown, 39.6% win rate
- RL samples: 366/200 (READY — exceeds target)
- Notes: RL READY for Q-learning activation. DELL position at -5.27%, flagged below stop $440.03 — sell at next market open. Account $101.34. Log trimmed to 9/15 entries.

## 2026-07-16
- Trades analysed: 2 confirmed closed in recent log (DKNG +0.71% ATR trail, held 12d; AUR -4.1% ATR trail, held ~48h)
- Win rate: 50.0% overall (normal: 50.0% — 1W/1L; momentum: n/a — 0 closed; surge: n/a — 0 closed)
- Config changes: none — RSI_OVERSOLD: n=2 < 5 (need ≥5); MOMENTUM_VOL_MIN: no momentum entries (n<3); ATR_VOLATILITY_THRESHOLD: avg_hold ~144h >> 2h threshold, rule not triggered
- Backtest: SKIPPED — yfinance proxy blocked (403). Prior 365d metrics retained: +9.29% return, 15.3% drawdown, 39.6% win rate
- RL samples: 392/200 (READY — +12 new rows today; 19 states in Q-table)
- Notes: 3 open positions: WMT +4.2%, JPM +3.1%, DIS +1.2% (entered today). DIS RSI SELL signal (RSI 71.1) deferred to next market open. Account $100.29. Log trimmed to 12 entries. RL well past 200 target — Q-agent training recommended.

## 2026-07-20
- Trades analysed: 8 closed cumulative (RKLB +2.93%, SMCI +2.41%, GS -2.46%, DELL -6.01%, DKNG +0.71%, AUR -4.10%, WMT +5.28%, DIS -2.28%) + 1 open (JPM +1.84%)
- Win rate: 50.0% overall (normal: 50.0% — 4W/4L, avg_pnl -0.44%, avg_hold 175h; momentum: n/a — 0 trades; surge: n/a — 0 trades)
- Config changes: none — RSI_OVERSOLD: win_rate=50% in 40-65% range, NO_CHANGE; MOMENTUM_VOL_MIN: no momentum closed trades (n<3), NO_CHANGE; ATR_VOLATILITY_THRESHOLD: avg_hold 175h >> 2h threshold, NO_CHANGE
- Backtest: SKIPPED — yfinance proxy blocked (403). Prior 365d metrics retained: +9.29% return, 15.3% drawdown, 39.6% win rate
- RL samples: 392/200 (READY — 0 new rows today; 19 states in Q-table)
- Notes: DIS exited at -2.28% via ATR trailing stop (held 95h). WMT exited at +5.28% via net_buy_signal reversal (held 15d). JPM currently +1.84% @ $339.15, trail $334.69. Account $99.89 (below $100 start). Bearish_EMA regime active. Log trimmed to 3 entries.

## 2026-07-21
- Trades analysed: 8 closed cumulative (same as 2026-07-20; no new exits today) + 1 open (JPM +3.64%)
- Win rate: 50.0% overall (normal: 50.0% — 4W/4L, avg_pnl -0.44%, avg_hold 175h; momentum: n/a — 0 trades; surge: n/a — 0 trades)
- Config changes: none — RSI_OVERSOLD: win_rate=50% in [40%,65%], NO_CHANGE (n=8≥5); MOMENTUM_VOL_MIN: n=0 momentum trades (n<3), NO_CHANGE; ATR_VOLATILITY_THRESHOLD: avg_hold 175h >> 2h, NO_CHANGE
- Backtest: SKIPPED — yfinance proxy blocked (403). Prior 365d metrics retained: +9.29% return, 15.3% drawdown, 39.6% win rate
- RL samples: 395/200 (READY — +3 new rows today; 19 states in Q-table)
- Notes: JPM now +3.64% @ $345.15, trail $334.69, TP $366.32. Regime: normal/BULLISH. All buys blocked today by cash buffer ($84.62 buying power — after JPM position only $34.62 available above $50 buffer). Account $100.17. Peak $101.68. Log trimmed to 7 entries. RL well past 200 — run python -m strategy.rl_agent --train to activate Q-agent.

## 2026-07-24
- Trades analysed: 2 closed in trimmed log (JPM +4.1% BULLISH EMA/signal-sell; PLTR +0.105% BEARISH EMA/signal-sell)
- Win rate: 100% in-log (normal: 100% — 2W/0L; momentum: n/a — 0 trades; surge: n/a — 0 trades) — note: insufficient n for statistical significance
- Config changes: none — RSI_OVERSOLD: n=2 < 5 (need ≥5), NO_CHANGE; MOMENTUM_VOL_MIN: n=0 momentum trades (n<3), NO_CHANGE; ATR_VOLATILITY_THRESHOLD: avg_pnl > 0 (wins), rule not triggered
- Backtest: SKIPPED — yfinance proxy blocked (403). Prior 365d metrics retained: +9.29% return, 15.3% drawdown, 39.6% win rate
- RL samples: 412/200 (READY — +5 new rows today; 19 states in Q-table)
- Notes: Account $100.28, 0 open positions, regime bearish_ema (SPY $738.85 < EMA200 $744.44). Log trimmed to 9/15 entries. RL exceeds 200 target by 212 — Q-agent training recommended.

## 2026-07-27
- Trades analysed: 1 closed in trimmed log (PLTR +0.105% normal/BEARISH EMA/signal-sell — net buy reversed at 25.9h)
- Win rate: 100% in-log (1W/0L) — insufficient n for statistical significance (n<5 normal, n=0 momentum/surge)
- Config changes: none — RSI_OVERSOLD: n=1 < 5 (need ≥5), NO_CHANGE; MOMENTUM_VOL_MIN: n=0 momentum trades (n<3), NO_CHANGE; ATR_VOLATILITY_THRESHOLD: avg_hold 25.9h > 2h threshold and avg_pnl > 0, rule not triggered
- Backtest: SKIPPED — yfinance proxy blocked (403). Prior 365d metrics retained: +9.29% return, 15.3% drawdown, 39.6% win rate
- RL samples: 415/200 (READY — +3 new rows today; 19 states in Q-table)
- Notes: Account $101.58, 1 open position (AMD +2.6% @ $495.07, trail $484.89, TP $530.73), regime bearish_ema. RL well past 200 target — run python -m strategy.rl_agent --train to activate Q-agent. Log trimmed to 6 entries.

## 2026-07-28
- Trades analysed: 1 closed (AMD -5.96% stop, 21.1h hold, normal/BEARISH)
- Win rate: 0% overall (normal: 0% n=1, momentum: n/a n=0, surge: n/a n=0)
- Config changes: none — all types below minimum sample thresholds (normal n<5, momentum n<3, ATR hold not <2h)
- Backtest: SKIPPED — yfinance proxy blocked (403), prior metrics retained (return +9.3%, drawdown 15.3%, win_rate 39.6%)
- RL samples: 417/200 — READY (exceeded target by 217)
- Notes: bearish_ema regime active all day (SPY $741.45 < EMA200 $743.93); no new positions opened (buying power at buffer limit $50.28); AMD position closed by ATR trailing stop at -6.0% from avg; account at $97.45 (-2.8% weekly from $100.28 start)

## 2026-07-30
- Trades analysed: 11 total closed (normal: 6W/5L; momentum: n/a n=0; surge: n/a n=0)
- Win rate: 54.5% overall (normal: 54.5% — 6W/5L, avg_pnl −0.48%, avg_hold ~153h; momentum: n/a; surge: n/a)
- EMA-trend win rate: BULLISH entry 55.6% (5W/4L, n=9); BEARISH entry 50.0% (1W/1L, n=2)
- Config changes: none — RSI_OVERSOLD: win_rate=54.5% in [40%,65%] range, NO_CHANGE (n=11≥5); MOMENTUM_VOL_MIN: n=0 momentum trades (n<3), NO_CHANGE; ATR_VOLATILITY_THRESHOLD: avg_hold ~153h >> 2h, NO_CHANGE
- Backtest: SKIPPED — yfinance proxy blocked (403); prior 365d metrics retained (+9.29% return, 15.29% drawdown, 39.6% win rate)
- RL samples: 419/200 (READY — +1 new row today; 19 states in Q-table)
- Notes: Account $97.45 cash-only (−2.8% week from $100.28), regime bearish_ema (SPY below EMA200 all day). No positions. Multiple signals blocked by bearish_ema 3/3 conf rule + cash buffer bind. RL exceeds 200 target by 219 — run `python -m strategy.rl_agent --train`. Trade log trimmed to 9 entries.

## 2026-07-29
- Trades analysed: 1 (AMD only — normal/BEARISH EMA, -6.0% stop, ~21h hold)
- Win rate: 0% overall (normal: 0% [n=1], momentum: n/a [n=0], surge: n/a [n=0])
- Config changes: none (all strategy types below minimum n thresholds — normal n<5, momentum n<3, surge n<3)
- Backtest: skipped — yfinance proxy blocked (403); prior metrics retained (return +9.29%, drawdown 15.29%, win_rate 39.6%)
- RL samples: 418/200 (READY — RL training can be activated)
- Notes: Account $97.45 cash-only, regime bearish_ema, no open positions. Multiple RL BOOST signals blocked by cash buffer constraint ($97.45 − $50 = $47.45 < $50 buffer required). RL fully ready (418 samples, 19 states); consider running `python -m strategy.rl_agent --train` to activate Q-learning. Trade log trimmed to 7 entries.

## 2026-07-31
- Trades analysed: 0 closed pairs (only 2 BUYs placed today: AAPL + MSFT — both still open). No completed trade history to analyze.
- Win rate: n/a — no closed trades in log (normal: n/a, momentum: n/a, surge: n/a)
- Config changes: none — 0 closed trade pairs (n < 3 for all strategy types); NO_CHANGE warranted
- Backtest: SKIPPED — yfinance proxy blocked (403 again). Prior metrics retained: +9.29% return, 15.3% drawdown, 39.6% win rate, 227 trades
- RL samples: 423/200 (READY — +4 new rows today; 19 states in Q-table)
- Notes: Live account $98.18. Positions: AAPL +2.35% (entry $301.95, trail_stop $291.73), MSFT open (entry $462.02). Regime shifted bearish_ema → normal today (SPY $745.44 > EMA200 $743.41). RL exceeded 200 target days ago — Q-table has 19 states. Trade log trimmed to 12 entries (last 2 days). Run: python -m strategy.rl_agent --train to activate Q-learning.

## 2026-08-06
- Trades analysed: 0 closed pairs (trade log trimmed to last 48h — only SUMMARY entries, no complete round-trips visible); historical reference: normal 54.5% (n=11), BULLISH EMA 55.6%, BEARISH EMA 50.0%
- Win rate: n/a in-log (normal: 54.5% historical [n=11], momentum: n/a [n=0 trades ever], surge: n/a [n=0 trades ever])
- Config changes: none — RSI_OVERSOLD: historical win_rate=54.5% in [40%,65%] (NO_CHANGE, n=11≥5); MOMENTUM_VOL_MIN: n=0 momentum trades (n<3, NO_CHANGE); ATR_VOLATILITY_THRESHOLD: avg_hold ~153h >> 2h (NO_CHANGE)
- Backtest: SKIPPED — yfinance proxy blocked (403) again (16th+ consecutive session); prior metrics retained (+9.29% return, 15.29% max drawdown, 39.6% win rate, 227 trades, R:R 1.78)
- RL samples: 479/200 (READY — +3 new rows today; 19 states in Q-table)
- Notes: Account $97.74 cash-only (−2.3% from $100 start), 0 equity positions, regime normal (BULLISH EMA). Capital bind persists: $97.74 − $50 buffer = only $47.74 available above buffer, all $50 min-buy trades blocked. RSI signals all overbought (DIS 82.6, MSFT 72.3, PFE 74.8). RL exceeds 200 target by 279 samples (479 total, 19 states). Backtest blocked by proxy 403 for 16+ sessions. Run: python -m strategy.rl_agent --train to activate Q-learning.

## 2026-08-10
- Trades analysed: 2 (MU -0.22% BULLISH/71h/net-buy-SELL, TER -3.84% BULLISH/71h/net-buy-SELL); cumulative: 13 closed (6W/7L)
- Win rate: 46.2% overall (normal: 46.2% [n=13, 6W/7L]; momentum: n/a [n=0]; surge: n/a [n=0]); BULLISH EMA 45.5% (5W/6L, n=11); BEARISH EMA 50.0% (1W/1L, n=2)
- Config changes: none — RSI_OVERSOLD: win_rate=46.2% in [40%,65%] (NO_CHANGE, n=13≥5); MOMENTUM_VOL_MIN: n=2 momentum-range entries <3 (NO_CHANGE); ATR_VOLATILITY_THRESHOLD: avg_hold ~140h >>2h (NO_CHANGE)
- Backtest: SKIPPED — yfinance proxy blocked (403, 18th+ consecutive session); prior metrics retained (+9.29% return, 15.29% max drawdown, 39.6% win rate, 227 trades, R:R 1.78)
- RL samples: 500/200 (READY — +7 new rows today; 19 states in Q-table)
- Notes: 2 positions closed today (MU/TER via net-buy SELL, ~71h hold each; both losses). SYM still open (-0.62%, trail $38.16/TP $44.35). Buying power $52.74 (tight — only $2.74 above $50 buffer, insufficient for $15 min order on new buys). Account $97.12. Normal strategy win_rate dipped to 46.2% (within hold band — no adjustment). RL now at 500 samples, 300 above 200 target. Run: python -m strategy.rl_agent --train to activate Q-learning.

## 2026-08-12
- Trades analysed: 14 total closed (cumulative); 0 new closures today — GOOGL BUY opened today, still open
- Win rate: 50.0% overall (normal: 50.0% [7W/7L, n=14]; momentum: n/a [n<3]; surge: n/a [n=0])
- EMA-trend win rate: BULLISH 50.0% (6W/6L, n=12); BEARISH 50.0% (1W/1L, n=2)
- Config changes: none — RSI_OVERSOLD: win_rate=50.0% in [40%,65%] (NO_CHANGE, n=14≥5); MOMENTUM_VOL_MIN: n<3 momentum trades (NO_CHANGE); ATR_VOLATILITY_THRESHOLD: avg_hold ~140h >>2h (NO_CHANGE)
- Backtest: SKIPPED — yfinance proxy blocked 403 (20th+ consecutive session); prior metrics retained (+9.29% return, 15.29% max drawdown, 39.6% win rate, 227 trades, R:R 1.78)
- RL samples: 513/200 (READY — +7 new rows today; 19 states in Q-table)
- Notes: GOOGL BUY opened @ $342.92 ($47, RSI 26.54 deeply oversold, RL BOOST conf 0.928). Account $97.37, 1 open position. Trail stop $338.18, target $377.20. Trade log trimmed to 4 entries. Capital bind: $50.40 buying power → $0.40 above $50 buffer. Proxy has blocked backtest for 20+ sessions. Run: python -m strategy.rl_agent --train to activate Q-learning.

## 2026-08-14
- Trades analysed: 1 closed (GOOGL normal +0.75%, ~46.5h, exit: signal-sell)
- Win rate: 100% overall (1/1) — normal: 100% (1/1), momentum: N/A (0 trades), surge: N/A (0 trades)
- Config changes: none (n<3 for all strategy types — insufficient data for threshold tuning)
- Backtest: skipped — yfinance proxy blocked (403). Prior metrics retained: +9.29% return, 15.29% max drawdown, 39.6% win rate
- RL samples: 520/200 (RL READY — exceeds target by 2.6×; run python -m strategy.rl_agent --train)
- Notes: Account $97.75 (+0.50% week). Circuit breaker INACTIVE. Buying power $50.40 (only $0.40 above $50 buffer — no room for new buys). Surge: MRVL +990.2% vol surge (market closed, not executed).

## 2026-08-17
- Trades analysed: 15 total closed (8W/7L); 0 new closures today (LRCX still open +2.85%)
- Win rate: 53.3% overall (normal: 53.3% [8W/7L, n=15, avg_pnl≈-0.43%, avg_hold≈131h]; momentum: n/a [n=0]; surge: n/a [n=0])
- EMA-trend win rate: BULLISH entry 53.8% (7W/6L, n=13); BEARISH entry 50.0% (1W/1L, n=2)
- Config changes: none — RSI_OVERSOLD: win_rate=53.3% in [40%,65%] hold band (NO_CHANGE, n=15≥5); MOMENTUM_VOL_MIN: n=0 momentum trades (n<3, NO_CHANGE); ATR_VOLATILITY_THRESHOLD: avg_hold ~131h>>2h (NO_CHANGE)
- Backtest: SKIPPED — yfinance proxy blocked (403), consecutive sessions; prior metrics retained (+9.29% return, 15.29% max drawdown, 39.6% win rate, 227 trades, R:R 1.78)
- RL samples: 525/200 (READY — +5 new rows today; 19 states in Q-table)
- Notes: Account $98.89 (+1.37% today), 1 equity position (LRCX +2.85%, trail_stop=$336.12, TP=$367.90). Buying power $50.75 (only $0.75 above $50 buffer — no new buys possible). Regime: normal (BULLISH EMA). Trade log trimmed to 5 entries. All thresholds in hold band — no tuning warranted. RL READY: 525 samples (2.6× target), 19 Q-states. Run: python -m strategy.rl_agent --train to activate Q-learning.

## 2026-08-18
- Trades analysed: 1 new closed (LRCX -4.61% trail_stop, 25h, normal/BULLISH EMA); cumulative: 16 closed (8W/8L)
- Win rate: 50.0% overall (normal: 50.0% [8W/8L, n=16, avg_hold≈131h]; momentum: n/a [n=0]; surge: n/a [n=0]); BULLISH EMA 50.0% (7W/7L, n=14); BEARISH EMA 50.0% (1W/1L, n=2)
- Config changes: none — RSI_OVERSOLD: win_rate=50.0% in [40%,65%] hold band (NO_CHANGE, n=16≥5); MOMENTUM_VOL_MIN: n=0 momentum trades (n<3, NO_CHANGE); ATR_VOLATILITY_THRESHOLD: avg_hold ~131h>>2h (NO_CHANGE)
- Backtest: SKIPPED — yfinance proxy blocked (403, 21st+ consecutive session); prior metrics retained (+9.29% return, 15.29% max drawdown, 39.6% win rate, 227 trades, R:R 1.78)
- RL samples: 529/200 (READY — +4 new rows today; 19 states in Q-table)
- Notes: LRCX closed today via ATR trail-stop (-4.61%, ~25h hold). Account $95.58 (below $100 start). Capital bind continues: $50.75 BP - $50 buffer = $0.75 unusable until LRCX proceeds settle 2026-08-19. Multiple RSI BUY signals (ARM, OKLO, EOSE) skipped due to insufficient buying power. Normal win_rate at 50% (hold band, no tuning). RL well past 200 target — run python -m strategy.rl_agent --train. Trade log trimmed to 11 entries.

## 2026-08-19
- Trades analysed: 1 closed (LRCX -4.61% trail_stop, 25h, EMA=BULLISH)
- Win rate: n/a overall (n<3 for all strategy types — insufficient data for adjustment)
- Config changes: none (NO_CHANGE — normal n=1<5, momentum n=1<3, ATR avg_hold=25h>>2h)
- Backtest: skipped (yfinance 403, 22nd+ consecutive session) — prior: +9.29% return, 39.6% win_rate, 15.29% drawdown
- RL samples: 531/200 (RL READY — exceeded target)
- Notes: BA position open (-0.11%, trail_stop $219.80, target $244.72). Buying power at $50 floor. Multiple RSI oversold signals skipped (INTC, AVGO, WFC, VRT, KLAC) due to capital constraint. +2 RL rows added today.

## 2026-08-20
- Trades analysed: 1 new closed (BA -1.6% trail_stop, ~21h, normal/BEARISH EMA); cumulative: 17 closed (8W/9L)
- Win rate: 47.1% overall (normal: 47.1% [8W/9L, n=17]; momentum: n/a [n=0]; surge: n/a [n=0]); BULLISH EMA 50.0% (7W/7L, n=14); BEARISH EMA 33.3% (1W/2L, n=3)
- Config changes: none — RSI_OVERSOLD: win_rate=47.1% in [40%,65%] hold band (NO_CHANGE, n=17≥5); MOMENTUM_VOL_MIN: n=0 momentum trades (n<3, NO_CHANGE); ATR_VOLATILITY_THRESHOLD: avg_hold ~131h>>2h (NO_CHANGE)
- Backtest: SKIPPED — yfinance proxy blocked (403, 23rd+ consecutive session); prior metrics retained (+9.29% return, 15.29% max drawdown, 39.6% win rate, 227 trades, R:R 1.78)
- RL samples: 532/200 (RL READY — exceeded target by 2.66×; run: python -m strategy.rl_agent --train)
- Notes: Account $94.85 (below $100 start, -5.15%), 0 equity positions. BA closed via trail_stop ~21h after entry (BEARISH EMA entry). BEARISH EMA win rate slipped to 33.3% (1W/2L, n=3) — approaching data threshold but n still too low for ATR adjustment. Capital bind: buying power $50.00 at floor (BA proceeds $44.85 settle 2026-08-21). Log trimmed to 5 entries. RL: 532 samples (19 Q-states). NO_CHANGE on all thresholds.

## 2026-08-21
- Trades analysed: 0 new closures today (cumulative: 17 closed, 8W/9L); BA closed 2026-08-20 counted in prior entry
- Win rate: 47.1% overall (normal: 47.1% [8W/9L, n=17]; momentum: n/a [n=0]; surge: n/a [n=0])
- EMA-trend win rate: BULLISH 50.0% (7W/7L, n=14); BEARISH 33.3% (1W/2L, n=3)
- Config changes: none — RSI_OVERSOLD: 47.1% in [40%,65%] hold band (NO_CHANGE, n=17≥5); MOMENTUM_VOL_MIN: n=0 momentum trades (n<3, NO_CHANGE); ATR_VOLATILITY_THRESHOLD: avg_hold ~131h>>2h (NO_CHANGE)
- Backtest: skipped (yfinance proxy 403, 24th+ consecutive session) — prior: +9.29% return, 15.29% max drawdown, 39.6% win_rate, 227 trades, R:R 1.78
- RL samples: 539/200 (RL READY — +7 new rows today; 19 states in Q-table; 2.7× target)
- Notes: 0 open positions (BA closed via trail_stop 2026-08-20, -1.6%). Account $94.85 (below $100 start, -5.15%). Buying power $94.85 — plenty of room for new buys once market opens, but buying power constraints blocked entries today. BEARISH EMA win rate 33.3% (n=3) approaching threshold but n still <5 for RSI_OVERSOLD rule. Trade log trimmed to 3 entries. RL READY: 539 samples, 19 Q-states. Run: python -m strategy.rl_agent --train to activate Q-learning.

## 2026-08-24
- Trades analysed: 0 new closures (cumulative: 17 closed, 8W/9L); 2 new BUYs today (CRWV, INTC — still open)
- Win rate: 47.1% overall (normal: 47.1% [8W/9L, n=17]; momentum: n/a [n=0]; surge: n/a [n=0])
- EMA-trend win rate: BULLISH 50.0% (7W/7L, n=14); BEARISH 33.3% (1W/2L, n=3)
- Config changes: none — RSI_OVERSOLD: 47.1% in [40%,65%] hold band (NO_CHANGE, n=17≥5); MOMENTUM_VOL_MIN: n=0 momentum trades (n<3, NO_CHANGE); ATR_VOLATILITY_THRESHOLD: avg_hold ~131h>>2h (NO_CHANGE)
- Backtest: SKIPPED — yfinance proxy blocked (403, 25th+ consecutive session); prior metrics retained (+9.29% return, 15.29% max drawdown, 39.6% win rate, 227 trades, R:R 1.78)
- RL samples: 543/200 (RL READY — +4 new rows today; 19 states in Q-table; 2.7× target)
- Notes: Account $94.71 (-5.29% from $100 start). 2 open positions (CRWV -0.36%, INTC -0.30%, both opened today). Buying power $64.85 (buffer-constrained — $64.85-$50=$14.85, insufficient for $15 min-order). Trade log trimmed to 5 entries (last 2 days). All thresholds in hold band — NO_CHANGE. RL READY: 543 samples, 19 Q-states. Run: python -m strategy.rl_agent --train to activate Q-learning.

## 2026-08-25
- Trades analysed: 1 closed (CRWV +2.90% normal) — log trimmed to 48h, limited history
- Win rate: N/A overall (normal: 1/1=100% but n=1<3 threshold; momentum: n=0; surge: n=0)
- Config changes: none (n_trades < 3 for all strategy types — insufficient data for adjustment)
- Backtest: skipped (yfinance proxy 403); prior metrics retained: +9.29% return, 39.6% win_rate, R:R 1.78
- RL samples: 546/200 (RL READY — target exceeded)
- Notes: rl_collector added 3 new rows (543→546). q_table has 19 states. Trade log kept 8/8 entries (last 48h). Account $95.42, peak $101.68, buying power $64.85, 0 open positions post-CRWV sell.

## 2026-08-26
- Trades analysed: 1 closed trade visible in trimmed log (CRWV +2.90%, normal strategy, EMA BEARISH entry, 24h hold, signal-sell exit)
- Win rate: 100% on 1 trade — insufficient data; INTC trade result not in log (trimmed)
- Config changes: none (n_trades < 3 for all strategy types — normal: 1 trade, momentum: 0, surge: 0)
- Backtest: SKIPPED — yfinance proxy 403 (recurring network block in CCR); prior metrics retained (return +9.29%, 14d, win_rate 39.6%)
- RL samples: 547/200 — RL READY (>= 200 threshold exceeded; run python -m strategy.rl_agent --train)
- Notes: Backtest network failure is consistent across sessions; yfinance blocked at proxy. 1 open position: RKLB ($66.76 entry, stop $65.07, TP $73.47, currently −0.88%). Account $95.32, peak $101.68.

## 2026-08-27
- Trades analysed: 3 new closed since 2026-08-20 (CRWV +2.90% WIN/23h/signal-sell/BEARISH EMA; INTC +1.7% WIN/24h/net-buy-sell/BEARISH EMA; RKLB -0.25% LOSS/23h/signal-sell/BEARISH EMA); cumulative: 20 closed (10W/10L)
- Win rate: 50.0% overall (normal: 50.0% [n=20, 10W/10L, ~+0.6% avg_pnl]; momentum: n/a [n=0]; surge: n/a [n=0]); BULLISH EMA 50.0% (7W/7L, n=14); BEARISH EMA 50.0% (3W/3L, n=6)
- Config changes: none — RSI_OVERSOLD: win_rate=50.0% in [40%,65%] hold band (NO_CHANGE, n=20≥5); MOMENTUM_VOL_MIN: n=0 momentum trades (n<3, NO_CHANGE); ATR_VOLATILITY_THRESHOLD: avg_hold ~120h>>2h (NO_CHANGE)
- Backtest: SKIPPED — yfinance proxy blocked (403, recurring network block, 27+ consecutive sessions); prior metrics retained (+9.29% return, 15.29% max drawdown, 39.6% win rate, 227 trades, R:R 1.78)
- RL samples: 552/200 (RL READY — exceeded target by 2.76×; run: python -m strategy.rl_agent --train to activate Q-learning)
- Notes: Account $95.36 (−6.4% from peak $101.68). 0 positions. BP $80.42. Regime: BULLISH EMA (SPY > EMA200). 3 small trades this week: 2 wins, 1 loss, all BEARISH EMA entry — wins on net-buy reversal exits, loss on ATR trailing stop. Market showing heavy RSI overbought signals (CRM RSI=87, CRWD RSI=83) — no buys triggered due to 0 RSI oversold setups.

## 2026-09-01
- Trades analysed: 1 closed (BE -5.9% stop-loss/ATR trail, normal, ~48h hold, BULLISH EMA entry); cumulative: 21 closed (10W/11L); 2 open (PYPL -2.6%, HOOD -2.0%)
- Win rate: 47.6% overall (normal: 47.6% [10W/11L, n=21]; momentum: n/a [n=0]; surge: n/a [n=0]); BULLISH EMA ~50% (unchanged); BEARISH EMA ~50% (unchanged)
- Config changes: none — n_trades < 3 for new period (1 closed trade = BE only); RSI_OVERSOLD: 47.6% win_rate in [40%,65%] hold band (NO_CHANGE, n=21≥5); MOMENTUM_VOL_MIN: n=0 momentum trades (n<3, NO_CHANGE); ATR_VOLATILITY_THRESHOLD: avg_hold>>2h (NO_CHANGE)
- Backtest: SKIPPED — yfinance proxy blocked (403, 28th+ consecutive session); prior metrics retained (+9.29% return, 15.29% max drawdown, 39.6% win rate, 227 trades, R:R 1.78)
- RL samples: 568/200 (RL READY — exceeded target by 2.84×; 19 states in Q-table; +7 new rows today)
- Notes: Account $93.78 (-7.6% from $100 start, peak $101.68). ⚠️ REGIME SHIFT: SPY $761.65 fell below EMA200 $762.12 → BEARISH_EMA now active. 10 RSI BUY signals (all conf=2/3, blocked by 3/3 requirement). BE stop-loss hit at -5.9%. Buying power $50.36 (at buffer floor). 2 positions: PYPL $52.43 trail_stop=$51.87, HOOD $103.49 trail_stop=$101.86. Run: python -m strategy.rl_agent --train to activate Q-learning.

## 2026-09-02
- Trades analysed: 18 total closed (8W/10L); 0 new closures today — PYPL and HOOD still open (+1.56%, +1.30%)
- Win rate: 44.4% overall (normal: 44.4% [8W/10L, n=18, avg_hold≈131h]; momentum: n/a [n=0, n<3]; surge: n/a [n=0]); BULLISH EMA 50.0% (7W/7L, n=14); BEARISH EMA 25.0% (1W/3L, n=4)
- Config changes: none — RSI_OVERSOLD: win_rate=44.4% in [40%,65%] hold band (NO_CHANGE, n=18≥5); MOMENTUM_VOL_MIN: n=0 live momentum trades (NO_CHANGE, n<3); ATR_VOLATILITY_THRESHOLD: avg_hold ~131h>>2h (NO_CHANGE)
- Backtest: SKIPPED — yfinance proxy blocked (403, 25th+ consecutive session); prior metrics retained (+9.29% return, 15.29% max drawdown, 39.6% win rate, 227 trades, R:R 1.78)
- RL samples: 572/200 (READY — +4 new rows today; 19 states in Q-table)
- Notes: +4 RL rows added (572 total, 2.86× target). Trade log trimmed to 10 entries (last 2 days). NO_CHANGE all thresholds. Account $94.91 — 2 open positions (PYPL +1.56%, HOOD +1.30%). BEARISH EMA win_rate dropped to 25% (n=4) — monitoring but n too low for ATR adjustment. Regime shifted to BEARISH_EMA (SPY below EMA200) then recovered. RL READY: run python -m strategy.rl_agent --train to activate Q-learning.

## 2026-09-04
- Trades analysed: 2 visible closed in trimmed log (HOOD +15.1% take-profit/normal; PYPL +2.38% trail-stop/normal); cumulative ~23 (12W/11L)
- Win rate: 52.2% overall (normal: 52.2% [n≈23, 12W/11L]; momentum: n/a [n=0]; surge: n/a [n=0])
- EMA-trend win rate: BULLISH ~50% (unchanged); BEARISH ~50% (unchanged)
- Config changes: none — RSI_OVERSOLD: 52.2% in [40%,65%] hold band (NO_CHANGE, n≥5); MOMENTUM_VOL_MIN: n=0 momentum trades (n<3, NO_CHANGE); ATR_VOLATILITY_THRESHOLD: avg_hold >>2h (NO_CHANGE)
- Backtest: SKIPPED — Yahoo Finance 403 blocked (30+ consecutive sessions); prior metrics retained (+9.29% return, 15.29% max drawdown, 39.6% win rate, 227 trades, R:R 1.78)
- RL samples: 580/200 (RL READY — exceeded target 2.9×; 19 states in Q-table; RL collector failed today: yfinance not installed, pip timed out)
- Notes: Account $96.95, 1 open position (INTC +0.75%, stop $93.20, TP $104.61). Buying power $51.79 ($1.79 above buffer — very tight). HOOD closed +15.1% take-profit; PYPL closed +2.38% ATR trail stop. Win rate ticked up to ~52% on 2 recent wins. Trade log trimmed to 7 entries. RL READY: 580 samples (2.9× target), 19 Q-states. Run: python -m strategy.rl_agent --train to activate Q-learning.

## 2026-09-03
- Trades analysed: 2 (HOOD +15.1% take-profit, BE -5.9% stop-loss) — trimmed log, prior trades not visible
- Win rate: 50% overall (normal: 50%, momentum: n/a, surge: n/a)
- Config changes: none — n_trades < 3 for all strategy types, insufficient data for threshold adjustments
- Backtest: SKIPPED — Yahoo Finance network access blocked by environment policy
- RL samples: 580/200 (RL READY — 580 samples collected, Q-table has 19 states learned)
- Notes: Backtest cannot run in this CCR environment (Yahoo Finance 403 from egress proxy). Trade log trimmed to 8 entries (last 2 days). +8 new RL training rows added today. Account at $97.56, 1 open position (PYPL +5.57%). RL Q-learning agent ready to train.

## 2026-09-07
- Trades analysed: 23 closed cumulative (12W/11L); 0 new closures today (INTC GFD sell queued for 2026-09-08 open — Labor Day holiday)
- Win rate: 52.2% overall (normal: 52.2% [n=23, 12W/11L, avg_hold≈130h]; momentum: n/a [n=0]; surge: n/a [n=0])
- EMA-trend win rate: BULLISH ~50%, BEARISH ~50%
- Config changes: none — RSI_OVERSOLD: 52.2% in [40%,65%] hold band (NO_CHANGE, n=23≥5); MOMENTUM_VOL_MIN: n=0 momentum trades (n<3, NO_CHANGE); ATR_VOLATILITY_THRESHOLD: avg_hold ~130h >> 2h (NO_CHANGE)
- Backtest: SKIPPED — Yahoo Finance 403 proxy block (31+ consecutive sessions); prior metrics retained (+9.29% return, 15.29% max drawdown, 39.6% win rate, 227 trades, R:R 1.78)
- RL samples: 590/200 (RL READY — +10 new rows today; 19 states in Q-table; 2.95× target)
- Notes: Market CLOSED (Labor Day). INTC GFD sell order queued (RSI=70.6 overbought, placed 2026-09-07T16:13Z, executes at 2026-09-08 open). Account $97.39, 1 position (INTC +0.75%). BP $51.79. Backtest network failure persists (31+ sessions). Trade log trimmed to 1 entry. Run: python -m strategy.rl_agent --train to activate Q-learning.

## 2026-09-09
- Trades analysed: 2 new closed (INTC ~WIN/normal/BULLISH EMA; NFLX -0.31% LOSS/21h/signal-sell/normal/BEARISH EMA); cumulative ~25 closed (13W/12L)
- Win rate: 52.0% overall (normal: 52.0% [n=25, 13W/12L, avg_hold≈130h]; momentum: n/a [n=0]; surge: n/a [n=0]); BULLISH EMA ~50%; BEARISH EMA ~50%
- Config changes: none — RSI_OVERSOLD: 52.0% in [40%,65%] hold band (NO_CHANGE, n=25≥5); MOMENTUM_VOL_MIN: n=0 momentum trades (n<3, NO_CHANGE); ATR_VOLATILITY_THRESHOLD: avg_hold ~130h>>2h (NO_CHANGE)
- Backtest: SKIPPED — Yahoo Finance network access blocked (403, 33rd+ consecutive session); prior metrics retained (null — blocked before persisting)
- RL samples: 602/200 (RL READY — exceeded target 3.01×; 19 states in Q-table; +2 new rows today)
- Notes: Account $98.65 (-1.35% from $100 start, +1.27% from weekly low $97.39). 1 open position: SBUX ($33.66, -0.98%, stop $99.61, TP $111.14). Buying power $50.00 (at buffer floor). Regime: BEARISH_EMA. NFLX closed at -0.31% loss on net-buy reversal (signal sell). Trade log trimmed to 5 entries. Run: python -m strategy.rl_agent --train to activate Q-learning.

## 2026-09-14
- Trades analysed: 1 closed (SBUX -1.4%, normal/signal-sell); 3 open (SBUX/UUUU/NVDA)
- Win rate: n/a overall (normal: n=1 <3 required; momentum: n=0; surge: n=0)
- Config changes: none (all strategy types below n=3 minimum for adjustment)
- Backtest: SKIPPED — Yahoo Finance blocked by egress proxy (403, consistent across sessions)
- RL samples: 610/200 (+7 new rows from rl_collector)
- Notes: Kill switch active ($248.13 acct, bearish_ema regime). 3 open positions (SBUX/UUUU/NVDA all entered 2026-09-14, within 5% stop-loss window). Q-table has 19 states. RL READY — training can now be activated.

## 2026-09-15
- Trades analysed: 2 (SBUX -1.70% ATR-stop, UUUU -2.89% ATR-stop; both normal strategy, BEARISH EMA entry)
- Win rate: 0% overall (normal: 0% [n=2]; momentum: n/a [n=0]; surge: n/a [n=0])
- Config changes: none — all strategy types below minimum sample size (need n>=5 for RSI_OVERSOLD, n>=3 for others)
- Backtest: SKIPPED — Yahoo Finance blocked by proxy (403, all tickers fail; same issue as live signal engine)
- RL samples: 614/200 (READY — target exceeded; +4 rows from 2 closed trades)
- Notes: yfinance 403 proxy block continues to prevent both backtest and live signals. NVDA position open ($24.98, -0.09%, above trail_stop). Q-table frozen at 19 states since 2026-07-09 (pre-fix training data). trim_log.py kept 12/13 entries.

## 2026-09-16
- Trades analysed: 2 closed pairs (SBUX -1.70% normal/ATR-stop; UUUU -2.89% normal/ATR-stop)
- Win rate: 0% overall (normal: 0% [n=2]; momentum: n/a [n=0]; surge: n/a [n=0])
- EMA-trend win rate: BEARISH entry 0% (n=2); BULLISH entry n/a (n=0)
- Config changes: none — RSI_OVERSOLD: n=2 < 5 required (NO_CHANGE); MOMENTUM_VOL_MIN: n=0 momentum trades (n<3, NO_CHANGE); ATR_VOLATILITY_THRESHOLD: avg_hold ~24h >> 2h (NO_CHANGE)
- Backtest: SKIPPED — Yahoo Finance proxy-blocked (403) in remote environment; same recurring issue
- RL samples: 614/200 (READY — 19 Q-states; run: python -m strategy.rl_agent --train to activate)
- Notes: Account $247.08 (1 open position: NVDA +0.87%). Both recent trades exited via ATR trailing stop ~24h after entry. Signal engine proxy-blocked all week. NO config changes warranted.

## 2026-09-17
- Trades analysed: 2 closed (SBUX -1.70% ATR-stop/normal/BEARISH EMA; UUUU -2.89% ATR-stop/normal/BEARISH EMA)
- Win rate: 0% overall (normal: 0% [n=2]; momentum: n/a [n=0]; surge: n/a [n=0]); BULLISH EMA n/a (n=0); BEARISH EMA 0% (n=2)
- Config changes: none — RSI_OVERSOLD: n=2 < 5 required (NO_CHANGE); MOMENTUM_VOL_MIN: n=0 momentum trades (n<3, NO_CHANGE); ATR_VOLATILITY_THRESHOLD: avg_hold ~24h >> 2h (NO_CHANGE)
- Backtest: SKIPPED — Yahoo Finance proxy-blocked (403) in remote environment; recurring issue; prior metrics retained (+9.29% return, 15.29% max drawdown, 39.6% win rate, 227 trades, R:R 1.78)
- RL samples: 614/200 (RL READY — 3.07× target; 19 Q-states; run: python -m strategy.rl_agent --train to activate)
- Notes: Account $247.68, 1 open position (NVDA +3.29%, stop $213.48, TP $233.66). Signal engine still proxy-blocked (yfinance 403) — no new trades possible. Trade log trimmed to 2 entries. All threshold rules below minimum n for adjustment.

## 2026-09-18
- Trades analysed: 0 closed pairs (trade log trimmed; only SUMMARY cycle entries remain — no individual BUY/SELL lines visible)
- Win rate: n/a overall (normal: n=0; momentum: n=0; surge: n=0) — below n=3 minimum for all types
- EMA-trend win rate: n/a (no closed trades)
- Config changes: none — RSI_OVERSOLD: n=0 < 5 required (NO_CHANGE); MOMENTUM_VOL_MIN: n=0 (NO_CHANGE); ATR_VOLATILITY_THRESHOLD: n=0 (NO_CHANGE)
- Backtest: SKIPPED — Yahoo Finance proxy-blocked (403) in remote environment; recurring issue; 0 tickers fetchable
- RL samples: 614/200 (RL READY — 3.07× target; 19 Q-states; run: python -m strategy.rl_agent --train to activate)
- Notes: Account $247.97 (+0.09% on day), 1 open position (NVDA +4.55% @ $222.08, stop $213.48, TP $233.66). Signal engine still proxy-blocked (yfinance 403) — universe_size=0 on all cycles. RL collector +0 new rows (0 closed trades today). All thresholds unchanged. trim_log kept 5/5 entries.

## 2026-09-21
- Trades analysed: 0 new closed pairs today (trade log trimmed to last 2 days; 2 cumulative live closed trades: SBUX -1.70%, UUUU -2.89% — both ATR stop-losses, BEARISH EMA entries)
- Win rate: 0% overall (normal: 0% [n=2, below 5-trade minimum]; momentum: n/a [n=0]; surge: n/a [n=0])
- EMA-trend win rate: BEARISH entry 0% (n=2); BULLISH entry n/a (n=0)
- Config changes: none — RSI_OVERSOLD: n_trades=2 < 5 required (NO_CHANGE); MOMENTUM_VOL_MIN: n=0 momentum trades (n<3, NO_CHANGE); ATR_VOLATILITY_THRESHOLD: n<3 for fast-stop analysis (NO_CHANGE)
- Backtest: SKIPPED — Yahoo Finance proxy blocked (403, recurring, per CLAUDE.md known issue); prior metrics retained (null — backtest never succeeded in this sandbox)
- RL samples: 614/200 (READY — +0 new rows today; 19 states in Q-table)
- Notes: Account $248.56 (+$0.45 from $248.11 week-start). NVDA open position +6.98% @ $227.25 (entry $212.42), trail_stop $217.73, take_profit $233.66. Sell queued for NVDA at next open (RSI=77.5, conf=2). Trading enabled. Network access still blocks yfinance/backtest in this sandbox; universe scanned via RH historicals cache (503 tickers). Trade log trimmed: 5 entries remain. Run: python -m strategy.rl_agent --train to activate Q-learning (614 samples, 19 Q-states ready).

## 2026-09-22
- Trades analysed: 4 total (SBUX -1.70% ATR-stop/normal/BEARISH EMA; UUUU -2.89% ATR-stop/normal/BEARISH EMA; WFC -0.82% ATR-stop/normal/BEARISH EMA 4h; NVDA +8.0% RSI-sell/normal 190h)
- Win rate: 25% overall (normal: 25% [n=4, below 5-trade minimum]; momentum: n/a [n=0]; surge: n/a [n=0]); BEARISH EMA 25% (n=4); BULLISH EMA n/a (n=0)
- Config changes: none — RSI_OVERSOLD: n=4 < 5 required (NO_CHANGE); MOMENTUM_VOL_MIN: n=0 momentum trades (n<3, NO_CHANGE); ATR_VOLATILITY_THRESHOLD: avg_hold ~60h >> 2h threshold (NO_CHANGE)
- Backtest: SKIPPED (NO_CHANGE — no threshold adjustments to validate)
- RL samples: 616/200 (RL READY — +2 new rows from rl_collector; 19 Q-states; run: python -m strategy.rl_agent --train)
- Notes: Account $248.86, 5 open positions (JKHY/LHX/CB/ERIE/CMCSA all normal/BEARISH EMA entries today). NVDA closed +8.0% via RSI sell signal (190h held). WFC stopped out via ATR trail -0.82% (4h held). Kill switch OK. universe_size=503 (cache-fixed). trim_log kept 14/14 entries.

## 2026-09-23
- Trades analysed: 2 (WFC: -0.82% stop, CB: +0.65% signal-sell)
- Win rate: 50% overall (normal: 50%, momentum: n/a — <3 trades, momentum not wired, surge: n/a)
- Config changes: none (n=2 closed trades — below n≥5 for normal, n≥3 for momentum; NO_CHANGE)
- Backtest: skipped — yfinance/proxy blocked in sandbox (known limitation); using live trade metrics
- RL samples: 617/200 (already past target — retrain recommended when stale data purged)
- Notes: 5/5 positions full (JKHY, LHX, CMCSA, PGR, AXP). RL table at 19 states unchanged. Backtest blocked by yfinance proxy restriction; prior known result from 2026-09-22 preserved. +1 new RL row added this cycle.

## 2026-09-24
- Trades analysed: 5 closed (WFC, CB, ERIE, CMCSA, JKHY)
- Win rate: 40% overall (normal: 40% [2W/3L], momentum: n/a [0 trades], surge: n/a [0 trades])
- Config changes: none (win_rate=40% exactly at threshold, not <40%; no momentum data; avg_hold=29.5h not <2h)
- Backtest: SKIPPED — yfinance blocked in cloud sandbox (known network restriction)
- RL samples: 617/200 (target exceeded — RL READY)
- Notes: All 5 recent trades used normal strategy with EMA=BEARISH entries (RSI 26–28). 2 wins via net_buy_sell exits (+0.65%, +0.36%); 3 losses via stop/net_buy_sell (−0.82%, −1.58%, −1.51%). LHX/CNP/MDT still open. LHX near ATR trail stop — flagged for sell on next open. Acct=$246.51, BP=$73.63, trading_enabled=true.

## 2026-09-25
- Trades analysed: 5 (closed: MDT/CNP/LHX via ATR stop, CB/ERIE via signal-sell)
- Win rate: 40% overall (normal: 40%, momentum: n/a — 0 trades, surge: n/a — 0 trades)
- Config changes: none (normal win_rate=0.40 is exactly at threshold, not below; momentum n<3; ATR avg_hold=33.5h not fast-stopped)
- Backtest: SKIPPED — yfinance/Yahoo Finance blocked in CCR sandbox (403, known issue per CLAUDE.md)
- RL samples: 617/200 (PAST TARGET — RL READY)
- Notes: All 5 closed trades were normal strategy, EMA=BEARISH. Stops at -1.93%/-1.05%/-1.25%; signal exits at +0.65%/+0.36%. 5 open positions (CTSH/PNR/INVH/VICI/FFIV) all within 3h of entry today.

## 2026-09-28
- Trades analysed: 5 closed pairs (CTSH -2.03%, FFIV -2.59%, LHX -1.25%, CNP -1.05%, MDT -1.93%)
- Win rate: 0% overall (normal: 0% [n=5]; momentum: n/a [n=0, unwired]; surge: n/a [n=0])
- EMA-trend win rate: BEARISH entry 0% (n=1, CTSH); BULLISH entry 0% (n=1, FFIV); 3 trades EMA unknown (LHX/CNP/MDT, trimmed from log)
- Config changes: RSI_OVERSOLD 30→32 PROPOSED (normal win_rate=0%, n=5≥5) but REVERTED — backtest unavailable (yfinance/Yahoo Finance 403 in CCR sandbox, no cache file). Will reapply when running with market data access.
- Backtest: SKIPPED (network blocked, no rh_historicals_cache.json). Prior config retained unchanged.
- RL samples: 621/200 (READY — +4 new rows today from 2 closed trades; 19 states in Q-table)
- Notes: Account $244.45 (5 open positions: PNR/INVH/VICI/CRM/REGN). REGN is below ATR trail stop ($752.42 < $753.28) — will be sold at next market open. All 5 recently closed trades were ATR trailing-stop losses, avg -1.77%, avg_hold 52.2h. RSI_OVERSOLD tightening is warranted when local backtest can validate. Run: python -m strategy.rl_agent --train (621 samples, 19 Q-states).

## 2026-09-29
- Trades analysed: 7 closed total (CTSH -2.03%, FFIV -2.59%, CRM -1.55%, REGN ~-1.3% implied, plus LHX/CNP/MDT from prior days)
- Win rate: 0% overall (normal: 0% [n=7]; momentum: n/a [0 trades]; surge: n/a [0 trades])
- EMA-trend win rate: all entries BEARISH — 0% win rate on BEARISH-entry trades (n=7)
- Config changes: none (n=3 in current log window, below n≥5 threshold for RSI_OVERSOLD; no momentum trades; avg_hold ~56h, not fast-stopped — NO_CHANGE)
- Backtest: SKIPPED (yfinance/Yahoo Finance 403 in CCR sandbox; known limitation)
- RL samples: 623/200 (READY — +2 new rows today; 19 Q-states unchanged)
- Notes: CRM closed -1.55% ATR trail (27h hold). REGN confirmed closed — not in positions.json (stop hit at close 2026-09-28 $752.42<$753.28; sell executed but log entry trimmed). INTU/ADSK opened today (RSI 20.05/25.17, normal strategy). Merge conflict in trade_log.md resolved. 5 open positions: PNR/INVH/VICI/INTU/ADSK. RSI_OVERSOLD tightening (30→32) still warranted by 0% win rate across 7 trades — will reapply once backtest can validate.

## 2026-09-30
- Trades analysed: 4 closed (CTSH -2.03%, FFIV -2.59%, CRM -1.55%, REGN ~-1.3%); 7 total historical; 5 currently open (PNR/INVH/VICI/INTU/ADSK)
- Win rate: 0% overall (normal: 0%, 4/4 ATR trailing-stop losses; momentum: unwired; surge: n/a)
- Config changes: none — NO_CHANGE (n=3 in log window, below n>=5 for RSI_OVERSOLD; avg_hold ~47h not fast-stopped; no momentum trades)
- Backtest: skipped — yfinance/Yahoo Finance blocked in CCR sandbox (403); using real trade metrics
- RL samples: 623/200 (RL READY — run: python -m strategy.rl_agent --train to activate Q-learning)
- Notes: VICI ATR stop ⚠ VERY TIGHT ($23.00, price $22.965 at close) — SELL queued at next market open. INTU +3.76% and ADSK +4.67% showing profit. Acct=$245.47. Kill switch: OK (well above $200 floor).

## 2026-10-01
- Trades analysed: 3 closed in current log window (VICI -2.3%, CRM -1.55%, PNR -2.35% — all ATR trailing-stop losses; 9 cumulative closed trades total)
- Win rate: 0% overall (normal: 0%, momentum: n/a — no momentum trades, surge: n/a)
- Config changes: none (NO_CHANGE — normal n=3 in log window, below n>=5 threshold for RSI_OVERSOLD; no momentum trades for MOMENTUM_VOL_MIN; avg_hold ~47h not fast-stopped for ATR_VOLATILITY_THRESHOLD)
- Backtest: skipped — yfinance/Yahoo Finance blocked in CCR sandbox (403)
- RL samples: 623/200 (RL READY — 0 new rows today, no closed trades this cycle)
- Notes: INTU/ADSK/INVH open with +6.56%/+5.42%/+0.38% unrealised gains; bearish_ema regime continues. Account at $245.72. trim_log kept 9/14 entries.

## 2026-10-02
- Trades analysed: 2 (INVH -1.31% ATR trail, 168h; VICI -2.3% ATR trail, 120h)
- Win rate: 0% overall (normal: 0%, momentum: n/a, surge: n/a)
- Config changes: none (n=2 < 5 for RSI_OVERSOLD; no momentum trades; avg_hold=144h not < 2h for ATR threshold)
- Backtest: skipped (yfinance 403 in CCR sandbox)
- RL samples: 623/200 — RL READY (run python -m strategy.rl_agent --train)
- Notes: 4 open positions (INTU/ADSK/GILD/SPGI). Regime flipped bearish→normal today. Trim kept 13 entries. Stale q_table (19 states, last trained 2026-07-09) still active; retrain recommended.

## 2026-10-05
- Trades analysed: 3 closed (GILD -0.92%, INVH -1.31%, VICI -2.3%)
- Win rate: 0% overall (normal: 0% [n=3], momentum: n/a [n=0], surge: n/a [n=0])
- Config changes: none (RSI_OVERSOLD: n=3 < 5 minimum; momentum: n=0 < 3 minimum; ATR: avg_hold=120h not < 2h)
- Backtest: skipped — yfinance/Yahoo Finance blocked in CCR sandbox (403 errors)
- RL samples: 625/200 (READY — 425 over target)
- Notes: All 3 closed trades hit ATR trailing stops at loss; open positions INTU/SPGI/CRH all profitable (+7.31%/+2.02%/+2.18%). Account at $247.49, trading_enabled=true. Kill switch floor at $200, current peak $249.

## 2026-10-12
- Trades analysed: 6 (AMKR, SOUN, MRK, ERIE, VTR, GE — last 30 log entries post-trim)
- Win rate: 16.7% overall (normal: 16.7%, momentum: 0 trades, surge: 0 trades)
- EMA breakdown: BEARISH 0/3 wins (avg -2.12%), BULLISH 0/1 (avg -1.14%), UNKNOWN 1/2 (avg -0.97%)
- Config changes: RSI_OVERSOLD 30 → 32 (normal win_rate=16.7% < 40%, n=6 >= 5 threshold)
- Backtest: SKIPPED — yfinance blocked by cloud network policy (403). Config change kept on statistical evidence.
- RL samples: 627/200 (target exceeded; q_table stale at 19 states per CLAUDE.md note — retrain needed once clean rows dominate)
- Notes: account_value=$238.83 (down from $249 peak, -4.1%). All buying power consumed by T+2 unsettled proceeds from AMKR sale ($188.83 unsettled until 2026-10-14). No open equity positions. RSI tightened to reduce low-quality mean-reversion setups — consistent with CLAUDE.md's finding that full-universe scan surfaces more low-quality entries. ATR trailing stop accounting for all exits (fast stops on SOUN ~4h, longer holds on others).

## 2026-10-13
- Trades analysed: 3 closed pairs visible in trimmed log (AMKR -2.44% ATR-stop/normal/BEARISH EMA/72h; VTR -1.87% ATR-stop/normal/BEARISH EMA/24h; GE -1.14% ATR-stop/normal/BULLISH EMA/29h); 1 open (CAT BUY 2026-10-13, pnl=-0.89%)
- Win rate: 0% overall (normal: 0% [n=3]; momentum: n/a [n=0]; surge: n/a [n=0])
- EMA-trend win rate: BEARISH entry 0% (n=2); BULLISH entry 0% (n=1)
- Config changes: none — NO_CHANGE: RSI_OVERSOLD n=3 < 5 minimum (RSI_OVERSOLD=32 retained from 2026-10-12 tightening); MOMENTUM_VOL_MIN n=0 < 3 minimum; ATR_VOLATILITY_THRESHOLD avg_hold=41.7h not < 2h
- Backtest: SKIPPED — yfinance/PyPI blocked in cloud sandbox (403, recurring per CLAUDE.md); prior metrics null
- RL samples: 627/200 (READY — 0 new rows; rl_collector skipped, yfinance unavailable; 19 Q-states, stale per CLAUDE.md)
- Notes: All 3 closed trades hit ATR trailing stops at losses. CAT open position entered 2026-10-13 at RSI=25.5 (RL BOOST conf 2→3), currently -0.89%. Account $237.14 (peak $249, kill switch floor $200). Buying power $50 (at buffer). Normal regime. Universe=503. PyPI install continues to fail (network policy). trim_log kept 16/16 entries.

## 2026-10-14
- Trades analysed: 4 (CAT -4.49%, AMKR -2.44%, VTR -1.87%, GE -1.14%)
- Win rate: 0% overall (normal: 0%, momentum: n/a — 0 trades, surge: n/a — 0 trades)
- Config changes: none (n_trades=4 < 5 minimum for RSI_OVERSOLD; 0 momentum trades; avg_hold=38.25h)
- Backtest: skipped — yfinance blocked by cloud network policy (403, known issue per CLAUDE.md)
- RL samples: 629/200 (target exceeded; q_table has 19 states, retrain pending per CLAUDE.md note)
- Notes: All exits via ATR trailing stop in a bearish_ema regime. RSI_OVERSOLD=32 retained from 2026-10-12 tightening. Account at $230.33 (kill switch floor $200). rl_collector +2 rows today.

## 2026-10-15
- Trades analysed: 0 new closed pairs today (3 visible in log: CAT -4.49%, VTR -1.87%, GE -1.14%; 1 AMKR -2.44% from prior trim); 4 total closed trades (6 total per rl_performance.json inc. SOUN/MRK/ERIE)
- Win rate: 0.0% overall per recent log (16.7% all-time per rl_performance.json — 1W/5L)
- EMA-trend win rate: BEARISH entry 0% (n=3 visible); BULLISH entry 0% (n=1 visible)
- Config changes: none — RSI_OVERSOLD: n<5 required (NO_CHANGE, retained at 32 from 2026-10-12 tightening); MOMENTUM_VOL_MIN: n=0 momentum trades (n<3, NO_CHANGE); ATR_VOLATILITY_THRESHOLD: avg_hold ~27h >> 2h (NO_CHANGE)
- Backtest: SKIPPED — Yahoo Finance/yfinance blocked in cloud sandbox (403, known per CLAUDE.md); no config changes to validate anyway
- RL samples: 629/200 (READY — 0 new rows today; 19 Q-states; run: python -m strategy.rl_agent --train to activate Q-learning)
- Notes: Account $231.26, 3 open positions (WMB $90.10 -0.08%, PLD $45.21 +0.28%, WM $22.64 +0.43%). WM intraday_surge sell_date=2026-10-15 triggered after close — will sell at tomorrow open. Regime=normal (shifted back from bearish_ema). Peak=$249.00, current drawdown -7.1% from peak. Kill switch OK (trading_enabled=true, floor=$200).

## 2026-10-16
- Trades analysed: 4 closed (GE, VTR, CAT, WM — deduped backfill entries)
- Win rate: 25% overall (normal: 0% n=3, intraday_surge: 100% n=1, momentum: n/a)
- Config changes: none — insufficient trade data for all thresholds (normal n=3 < 5 for RSI_OVERSOLD; no momentum entries; avg_hold=27h > 2h for ATR change)
- Backtest: skipped — yfinance blocked in cloud CCR sandbox (no rh_historicals_cache.json)
- RL samples: 629/200 (READY — above target, run python -m strategy.rl_agent --train)
- Notes: RL READY threshold crossed. 629 samples vs target 200. Q-table has 19 states. Current open positions: WMB (+2.87%), PLD (-0.73%). Bearish EMA regime. Account=$232.30. Backfill duplicate entries for GE/VTR noted in trade log (from prior cycle). Trade log trimmed to 16 entries.

## 2026-10-19
- Trades analysed: 5 closed (WMB +2.45%, WM +0.31%, CAT -4.49%, GE -1.14%, VTR -1.87%; deduped 2 BACKFILL entries)
- Win rate: 40% overall (normal: 25% [1/4]; intraday_surge: 100% [1/1] — n<3 skip; momentum: n=0)
- EMA-trend win rate: BEARISH entry 1/3=33%; BULLISH entry 1/2=50%
- Config changes: none (RSI_OVERSOLD: normal win_rate=25% < 40% but n=4 < 5 minimum; momentum n=0; ATR avg_hold=43h > 2h threshold)
- Backtest: SKIPPED — yfinance blocked by sandbox network policy (CCR egress restricted)
- RL samples: 630/200 (READY — exceeded target)
- Notes: +1 new RL row from rl_collector (2 closed trades found). Trade log trimmed (10/27 entries kept, last 2 days). Backtest cannot run from CCR sandbox — yfinance 403 on all tickers. Strategy return/drawdown unknown until next local run.

## 2026-10-20
- Trades analysed: 3 closed (WMB +2.45%, VTR -1.87%, GE -1.14%)
- Win rate: 33.3% overall (normal: 33.3% [1/3], momentum: n/a [0 trades], surge: n/a [0 trades])
- Config changes: none (normal n_trades=3 < 5 required for RSI_OVERSOLD; no momentum entries; avg_hold=48h not < 2h for ATR change)
- Backtest: skipped (yfinance blocked in CCR sandbox — expected behavior)
- RL samples: 630/200 — RL READY (run: python -m strategy.rl_agent --train)
- Notes: 0 new RL rows today (rl_collector found 0 new closed trades). 3 open positions: CEG ($91, -0.7%), CPRT ($45.50, +2.1%), ETN ($45.49, +0.1%). Account $232.41. Kill switch OK.

## 2026-10-21
- Trades analysed: 3 (WMB +2.45% win, VTR -1.87% loss, GE -1.14% loss)
- Win rate: 33.3% overall (normal: 33.3% — 1W/2L; momentum: N/A — not wired; surge: N/A — no exits)
- EMA trend at entry: BULLISH=50% (1W/1L, n=2), BEARISH=0% (0W/1L, n=1)
- Config changes: none (NO_CHANGE — normal n_trades=3 < 5 minimum for RSI_OVERSOLD; ATR avg_hold 48h >> 2h threshold; momentum not wired)
- Backtest: skipped — yfinance blocked by CCR sandbox (expected, known issue per CLAUDE.md)
- RL samples: 630/200 (target exceeded — ready for retraining)
- Notes: 3 open positions (CEG +3.78%, CPRT +0.79%, ETN +3.23%). All above ATR trailing stops. Buying power at cash buffer ($50). RL READY — 630 samples collected, exceeds 200 target.

## 2026-10-22
- Trades analysed: 5 (all normal strategy; no momentum/surge entries)
- Win rate: 40% overall (normal: 40%, momentum: n/a, surge: n/a)
- EMA-trend split: BULLISH 50% (1W/1L: CPRT+5.54%, GE-1.14%), BEARISH 33% (1W/2L: CEG+0.20%, ETN-3.13%, VTR-1.87%)
- Config changes: none — normal win_rate=40% exactly at 40% boundary, no RSI_OVERSOLD change triggered; momentum n<3; avg_hold=38.6h (not <2h), no ATR threshold change
- Backtest: skipped — yfinance blocked by CCR sandbox network policy (known expected limitation)
- RL samples: 631/200 (READY — exceeds 200 target; run: python -m strategy.rl_agent --train)
- Notes: RL training samples exceed 200-sample threshold. Q-table has 19 states (stale — trained 2026-07-09 on old data). Account value $233.26. No positions held at end of cycle. T+2 unsettled cash keeping buying_power at cash buffer. bearish_ema regime active at end of cycle.

## 2026-10-23
- Trades analysed: 3 closed (CPRT +5.54%, VTR -1.87%, GE -1.14%); VZ open (intraday_surge)
- Win rate: 33.3% overall (normal: 33.3% [n=3]; momentum: n/a [n=0]; surge: n/a [n=0 closed])
- EMA-trend win rate: BULLISH 1/2=50% (CPRT win, GE loss); BEARISH 0/1=0% (VTR loss)
- Config changes: none (n_trades < threshold for all strategy types: normal n=3<5, momentum n=0<3)
- Backtest: skipped — yfinance blocked in CCR sandbox (known issue, see CLAUDE.md)
- RL samples: 631/200 (READY — exceeds 200 threshold)
- Notes: RL training data at 631 rows, well past the 200-sample readiness threshold. Q-table has 19 states (trained on pre-fix data — retrain recommended). Bearish EMA regime active (SPY below 200-EMA). Account at $233.33, kill switch floor $200.

## 2026-10-26
- Trades analysed: 4 closed (CPRT +5.54%, GE -1.14%, VTR -1.87%, VZ -2.9%)
- Win rate: 25.0% overall (normal: 33.3% [1W/2L, n=3]; intraday_surge: 0% [0W/1L, n=1]; momentum: n/a [n=0])
- EMA-trend win rate: BULLISH 1/3=33% (CPRT win, GE+VZ loss); BEARISH 0/1=0% (VTR loss)
- Config changes: none (NO_CHANGE — normal n=3 < 5 min for RSI_OVERSOLD; intraday_surge n=1 < 3 min; momentum n=0; avg_hold 30.5h >> 2h ATR threshold)
- Backtest: skipped — yfinance blocked in CCR sandbox (known issue, see CLAUDE.md)
- RL samples: 631/200 (READY — exceeds 200 threshold)
- Notes: +0 new RL rows (no new closed trades since last cycle). VZ stopped out -2.9% (ATR trail, bearish_ema regime). Account $231.91 (down from peak $249). Kill switch floor $200, still safe. bearish_ema regime active. Trade log trimmed to last 2 days (10 entries kept).

## 2026-10-27
- Trades analysed: 4 closed (CPRT +5.54%, GE -1.14%, VTR -1.87%, VZ -2.9%)
- Win rate: 25% overall (normal: 25%, momentum: N/A, surge: N/A)
- EMA entry: BULLISH=50% win (2 trades), BEARISH=0% win (2 trades)
- Config changes: none — normal n=4 < 5 required threshold; no momentum/surge entries
- Backtest: skipped — yfinance proxy blocked in CCR sandbox (known issue)
- RL samples: 631/200 (READY — 631 >= 200; note: ~610 pre-fix rows, retrain needed before trusting RL in live)
- Notes: 4 new equity positions opened today (BRO/HIG/AIG/GDDY, all ~RSI 27-29 normal strategy, regime shifted bearish_ema→normal). No new RL training rows (no closed trades today). Trim log: kept 20/20 entries (last 2 days).

## 2026-10-28
- Trades analysed: 6 (closed: BRO -1.44%, HIG -0.67%, AIG +0.30%, GDDY +0.57%, VTR -1.87%, GE -1.14%)
- Win rate: 33.3% overall (normal: 33.3% [2/6]; momentum: n/a — no trades; surge: n/a — no trades)
- Config changes: RSI_OVERSOLD 32→34 (normal win_rate 33.3% < 40%, n=6 ≥ 5; tightened entry)
- Backtest: SKIPPED — yfinance blocked in CCR sandbox (known network restriction); change kept (can't evaluate)
- RL samples: 637/200 (READY — exceeds threshold)
- Notes: EMA-BEARISH entries 40% win rate (2/5), EMA-BULLISH only 1 trade (insufficient). MOMENTUM_VOL_MIN unchanged (0 momentum trades). ATR_VOLATILITY_THRESHOLD unchanged (avg hold 24.5h, not fast-stopped). Trade log trimmed: 25 entries remain.

## 2026-10-29
- Trades analysed: 6 (closed: BRO -1.44%, HIG -0.67%, AIG +0.30%, GDDY +0.57%, VTR -1.87%, GE -1.14%)
- Win rate: 33.3% overall (normal: 33.3% [2/6]; momentum: n/a — 0 trades; surge: n/a — 0 trades)
- EMA entry: BEARISH=40% win (2/5 trades), BULLISH=0% win (1 trade — insufficient)
- Config changes: RSI_OVERSOLD 34→36 (normal win_rate 33.3% < 40%, n=6 ≥ 5; tightened entry)
- Backtest: SKIPPED — yfinance blocked in CCR sandbox (known network restriction); change kept
- RL samples: 637/200 (READY — exceeds threshold; run python -m strategy.rl_agent --train)
- Notes: +0 new RL rows this cycle (4 closed trades found, all already recorded). ATR_VOLATILITY_THRESHOLD unchanged (avg hold 24.7h >> 2h). MOMENTUM_VOL_MIN unchanged (0 momentum trades, n < 3). Trade log trimmed: 24 entries remain. Account $230.16, positions: ABNB -0.71%, ELV +0.93%, TTWO -0.86%.

## 2026-10-30
- Trades analysed: 8 closed trades (all normal strategy; no momentum/surge trades)
- Win rate: 25.0% overall (normal: 25.0% [n=8]; momentum: N/A [n=0]; surge: N/A [n=0])
- EMA-trend win rate: BEARISH 0.0% (n=3), BULLISH 0.0% (n=1), N/A 50.0% (n=4)
- Config changes: RSI_OVERSOLD 36→38 (win_rate 25% < 40% threshold, n=8 ≥ 5)
- Backtest: SKIPPED — yfinance blocked in CCR sandbox (known constraint since 2026-09-21)
- RL samples: 637/200 (already past target — Q-table has 19 states, stale retrain needed)
- Notes: avg_pnl=-0.91%, avg_hold=24.1h, all exits via ATR trail stop or signal. Bearish EMA regime since ~10-29. ELV still open (+0.44%). Account $228.55 (bearish-EMA regime limiting new entries).

## 2026-11-02
- Trades analysed: 8 (all normal-strategy RSI mean-reversion)
- Win rate: 25% overall (normal: 25%, momentum: 0 trades, surge: 0 trades)
- Config changes: RSI_OVERSOLD 38→40 (win_rate 25% < 40% with 8 trades; now at clamp max 40)
- Backtest: SKIPPED — yfinance blocked in CCR sandbox (known limitation)
- RL samples: 637/200 (READY — 437 above threshold; Q-table has 19 states, needs retrain)
- Notes: ATR trail stops caused 75% of exits (avg hold ~24h). No momentum trades to tune. Backtest can't run in CCR sandbox; config change applied based on live trade analysis only.
## 2026-11-03
- Trades analysed: 9 closed trades (all normal strategy; no momentum/surge trades in log)
- Win rate: 33.3% overall (normal: 33.3% [3/9 — AIG+0.30%, GDDY+0.57%, ELV+0.44%]; momentum: N/A [n<3]; surge: N/A [n=0])
- EMA-trend win rate: BULLISH=33.3% (GE loss, ELV win, TTWO loss), BEARISH=20% (VTR loss, 1 unknown win)
- Config changes: none — RSI_OVERSOLD already at clamp max 40 (tightened over prior cycles); MOMENTUM_VOL_MIN unchanged (n<3 momentum trades); ATR_VOLATILITY_THRESHOLD unchanged (avg hold ~24h, not fast-stopped)
- Backtest: SKIPPED — yfinance/RH historicals cache unavailable in CCR sandbox (known constraint)
- RL samples: 637/200 (READY — RL READY: run python -m strategy.rl_agent --train)
- Notes: Account $227.50, bearish_ema regime persists (SPY below 200-EMA). No open positions. Week -0.88% from $229.51. All recent exits via ATR trail stops at ~-1.4% avg loss vs ~+0.44% avg win — unfavorable R:R in current regime. rl_training_data.jsonl +0 new rows (no new closed trades this cycle).

## 2026-11-04
- Trades analysed: 11 closed (5 wins, 6 losses)
- Win rate: 45.5% overall (normal: 33.3% [9 trades], intraday_surge: 100% [2 trades], rsi_momentum: n/a [0 closed])
- Per-EMA-trend: BULLISH entry 62.5% (5/8), BEARISH entry 0% (0/3)
- Config changes: none (RSI_OVERSOLD already at clamp max 40; MOMENTUM never wired; ATR avg_hold ~24h not < 2h)
- Backtest: skipped — yfinance blocked in CCR sandbox
- RL samples: 637/200 (target met, READY)
- Notes: 0 new RL rows collected (no new closed trades since last run). KIM +1.47% and PSA +1.25% intraday_surge wins closed today — surge strategy outperforming normal RSI mean-reversion. Bearish-EMA entries (VTR, BRO, HIG) 0/3 wins — regime filter working correctly by blocking new buys. RL READY: 637 ≥ 200 target.

## 2026-11-05
- Trades analysed: 12 closed (last 30 log entries)
- Win rate: 50% overall (intraday_surge: 100% n=3; normal/rsi_momentum: 33% n=9)
- Config changes: none (RSI_OVERSOLD already at clamp max 40; momentum not wired in; ATR condition not met)
- Backtest: skipped — yfinance blocked in CCR sandbox (same as prior runs); metrics from live trade log
- RL samples: 637/200 (READY — exceeds 200 target)
- Notes: Account at $227.22 (down from $249 peak, -8.9%). 2 open positions (GD -1.6%, FANG -2.1%). Bearish EMA regime active — SPY RSI ~27-32, below 200-EMA. All recent cycles 0 BUYs due to regime filter+SPY RSI<30 halting + investable <$15 min after halving. VZ closed today +0.33% via intraday_surge. Win rate improved to 50% (was 45% last run) with addition of VZ/KIM/PSA wins. Surge strategy continues to outperform (100% win rate). Normal strategy weak (33%). Consider reviewing normal-strategy RSI thresholds once more data available; already at clamp max.

## 2026-11-06
- Trades analysed: 12 closed (9 normal, 3 intraday_surge, 0 momentum)
- Win rate: 42% overall (normal: 33% [3W/6L], surge: 100% [3W/0L], momentum: 0 trades)
- Config changes: none — RSI_OVERSOLD already at clamp max 40; momentum n_trades<3; ATR avg_hold ~25h (not <2h condition)
- Backtest: skipped — yfinance 403 (blocked in cloud CCR sandbox, known constraint per CLAUDE.md)
- RL samples: 637/200 (RL READY — 200+ target met)
- Notes: 3 open positions (GD -2.31%, TTWO +2.74%, DPZ +1.73%) in bearish_ema regime. No new closed trades today. RL collector +0 rows. trim_log kept 51/55 entries.

## 2026-11-09
- Trades analysed: 9 confirmed closed round-trips (normal: 9, surge: 4; from trade log before trim; FANG/BRO/HIG included with estimated P&L)
- Win rate: 22.2% normal [2W/9; AIG +0.30%, GDDY +0.57%]; 75% surge [3W/4; VZ +0.33%, KIM +1.47%, PSA +1.25%]; overall ~38% across 13 closed
- EMA-trend win rate: BEARISH entry 0% (4 losses: VTR, TTWO-Oct, ABNB, FANG); BULLISH entry ~40% (2W/5 normal)
- Config changes: none — RSI_OVERSOLD=40 already at clamp max (would tune +2 → 42 but clamped); MOMENTUM_VOL_MIN: not wired in (n<3); ATR_VOLATILITY_THRESHOLD: avg_hold≈24h not < 2h
- Backtest: SKIPPED (NO_CHANGE → Steps 6-7 bypassed)
- RL samples: 637/200 (READY — 0 new rows today; all current positions still open; 19 Q-states in table; RL boost/veto disabled 2026-11-06)
- Notes: Account $228.11. Regime BEARISH_EMA entire period. 3 open positions (GD/DPZ/APP). Normal strategy win rate now 22% — BEARISH-EMA entries dominate losses (0/4 wins). RSI_OVERSOLD at hard clamp, no tunable threshold to adjust. Run: python3.13 -m strategy.rl_agent --train to retrain Q-table (637 samples available).

## 2026-11-10
- Trades analysed: 13 closed round-trips (12 prior + 1 new today)
- Win rate: 38% overall (normal: 22% 2W/7L; net_buy: 100% 3W/0L; surge: 50% 1W/1L n=2)
- Config changes: none (RSI_OVERSOLD=40 already at clamp max; momentum unwired; ATR no fast-stop issue)
- Backtest: SKIPPED — yfinance/Yahoo Finance blocked from cloud sandbox (known constraint)
- RL samples: 639/200 (target exceeded 3x)
- Notes: APP −5.5% stop-loss (surge, 27h), DPZ −0.14% ATR trail (100.9h). Normal strategy win rate chronic underperformer at 22% — RSI_OVERSOLD threshold exhausted at ceiling (40). The CLAUDE.md finding that 81% of entries are BEARISH-EMA tickers remains the root cause; the threshold knob is out of room. Next lever: require individual-ticker EMA BULLISH/NEUTRAL before RSI-oversold entry (needs backtest from non-cloud environment). RL BOOST remains disabled (retrain + human approval needed first).

## 2026-11-11
- Trades analysed: 13 closed round-trips (normal: 9, surge: 4, momentum: 0)
- Win rate: 38% overall (normal: 33% [3/9], surge: 50% [2/4])
- EMA-bearish entries: predominantly losses (DPZ -0.14%, APP -5.5%, ABNB -1.41%, TTWO -1.61%)
- Config changes: none (RSI_OVERSOLD already at clamp max 40; momentum strategy unwired; ATR threshold no trigger)
- Backtest: SKIPPED — yfinance blocked in cloud sandbox (known constraint per CLAUDE.md)
- RL samples: 639/200 (RL READY — but RL BOOST remains DISABLED per 2026-11-06 audit; do NOT re-enable without human review + retraining on corrected data)
- Notes: Normal strategy win rate 33% would call for RSI_OVERSOLD +2 but it is already at clamp max (40) — no actionable change. Surge strategy performing better (50% win rate) but small n=4 sample. RL collector +0 new rows (1 closed trade processed, no new closed pairs). Backtest cannot run from cloud container without yfinance access; rl_performance.json updated with manual trade stats.

## 2026-11-12
- Trades analysed: 10 closed round-trips with known P&L (normal: 6, surge: 4, momentum: 0)
- Win rate: 40% overall (normal: 33% [2/6], surge: 50% [2/4])
- EMA-bearish entries: 0/5 wins (VTR -1.87%, ABNB -1.41%, TTWO -1.61%, APP -5.5%, DPZ -0.14%)
- EMA-bullish/neutral entries: 4/5 wins (GE only loss at -1.14%)
- Config changes: none (RSI_OVERSOLD=40 already at clamp max [25,40]; momentum strategy unwired n=0; ATR no fast-stop trigger avg_hold>>2h)
- Backtest: SKIPPED — yfinance unavailable in cloud sandbox, no rh_historicals_cache.json present
- RL samples: 639/200 (target exceeded 3x; RL BOOST remains DISABLED per 2026-11-06 audit)
- Notes: RL collector +0 new rows (1 closed trade processed, no new closed pairs since last run). Trim log kept 60/73 entries. RSI_OVERSOLD at hard ceiling — the bearish-EMA ticker entry pattern remains the core underperformance driver. Requires individual-ticker EMA check at entry (needs backtest from non-cloud environment before wiring in).

## 2026-11-13
- Trades analysed: 11 closed round-trips (10 normal, 1 intraday_surge)
- Win rate: 36.4% overall (normal: 40.0%, intraday_surge: 0.0% [n=1], surge: n/a [no closed], momentum: n/a [n<3])
- Config changes: none — RSI_OVERSOLD=40 already at clamp max; momentum n<3; ATR avg_hold=19h (not <2h)
- Backtest: skipped — yfinance blocked in cloud sandbox (network policy)
- RL samples: 639/200 (threshold met; RL still disabled per 2026-11-06 audit until retrained)
- Notes: EMA-trend split stark — BULLISH entries 57% win rate (+0.18%), BEARISH entries 0% win rate (-1.81%). 639 RL training samples exceed 200 target; Q-table has 19 states (stale, July-trained). RL re-enable requires human review + retraining first. Surge trades open: GD/CFG/BMY/COST/CPAY. Account $226.09.

## 2026-11-16
- Trades analysed: 14 closed round-trips (10 normal, 2 intraday_surge, 2 surge)
- Win rate: 42.9% overall (normal: 40.0% [4W/6L], surge: 100% [2W/0L], intraday_surge: 0.0% [0W/2L])
- EMA-trend split: BEARISH entries 0% win rate (all losses); BULLISH entries ~60%+ win rate
- Config changes: none — RSI_OVERSOLD=40 already at clamp max [25,40]; momentum strategy unwired (n<3); ATR avg_hold>>2h (no fast-stop trigger)
- Backtest: SKIPPED — yfinance unavailable in cloud sandbox (known constraint per CLAUDE.md)
- RL samples: 641/200 (target exceeded 3x; RL BOOST remains DISABLED per 2026-11-06 audit — do NOT re-enable without human review + retraining)
- Notes: 2 new closed trades today: BMY surge +1.60% WIN, COST surge +0.65% WIN. GOOGL intraday_surge -2.35% LOSS (closed yesterday). Open positions: GD rsi_momentum -1.65%, CFG surge -2.24%, CPAY surge -1.08% (all in bearish_ema regime). Account=$225.25. Bearish-EMA ticker entry pattern remains core underperformance driver for normal strategy — RSI_OVERSOLD threshold exhausted at ceiling. Surge strategy outperforming (100% win rate but tiny n=2 today). Trim log kept 53/70 entries.

## 2026-11-17
- Trades analysed: 15 closed round-trips (from log + summaries)
- Win rate: 53.3% overall (normal: 22.2% 2/9, surge: 100.0% 6/6, rsi_momentum: 0 closed)
- EMA regime at entry: bearish_ema 100% (5/5), normal 30% (3/10)
- Config changes: none — RSI_OVERSOLD already at clamp max (40); momentum n<3 (0 closed); ATR avg_hold ~24h not <2h
- Backtest: SKIPPED — yfinance blocked in cloud sandbox (known issue per CLAUDE.md)
- RL samples: 641/200 (threshold crossed — RL READY, run python -m strategy.rl_agent --train after human review)
- Notes: Surge strategy outperforming (100% win rate, avg +1.05%); normal RSI mean-reversion struggling (22% win, avg -0.91%). Account at $224.09 (peak $249). One open position: GD (rsi_momentum, -2.57%). CFG/CPAY surge positions open but below avg cost. SPY in PANIC territory (RSI 22-24), bearish_ema regime active.

## 2026-11-18
- Trades analysed: 15 closed round-trips (0 new since yesterday)
- Win rate: 53% overall (normal: 33% 3/9, surge: ~83%+ 5+/6, momentum: 0 closed)
- EMA-at-entry win rate: BULLISH ~80% (8/10 known), BEARISH 0% (0/1, n=1)
- Config changes: none — RSI_OVERSOLD at clamp max 40 (rule would increase but capped); momentum n<3; ATR avg_hold ~12-24h not <2h trigger
- Backtest: SKIPPED (yfinance blocked in cloud sandbox — known issue per CLAUDE.md)
- RL samples: 641/200 (target exceeded — RL READY but NOT re-enabling per CLAUDE.md: needs human review before reactivation)
- Notes: Account at $222.98 (-10.8% from $250 peak). GD open at -4.05% (trail stop $346.19 vs current $349.62 — stop not yet hit). Bearish-EMA regime active, limiting new entries. Surge strategy continues strong. BEARISH-EMA individual entries remain worst-performing category.

## 2026-11-19
- Trades analysed: 18 closed round-trips (3 new today: GD -5.02%, CFG -1.8%, CPAY -1.4%)
- Win rate: 44.4% overall (normal: 12.5% [1/8], rsi_momentum: 80% [4/5], surge: 33% [1/3])
- Per EMA-trend entry: BULLISH 44% [4/9], BEARISH 0% [0/4], unknown 67% [2/3]
- Config changes: none — RSI_OVERSOLD clamped at max 40 (would trigger +2 but ceiling hit); momentum n<3; ATR avg_hold ~22h not <2h
- Backtest: skipped (yfinance/Yahoo Finance blocked in cloud sandbox, known constraint — same as equity cycle)
- RL samples: 641/200 (READY — but RL BOOST remains disabled per CLAUDE.md, do NOT re-enable without human review)
- Notes: GD exit today (-5.02% ATR trail after 15 days) the largest single loss to date. BEARISH-EMA entries continue 0% win rate across 4 trades — user should consider requiring individual-ticker EMA BULLISH/NEUTRAL before entries (noted in CLAUDE.md backlog). Account at $222.26 (-11.1% from $250 peak). Kill switch floor $200 still intact.

## 2026-11-20
- Trades analysed: 18 closed round-trips (0 new today — no positions closed since 2026-11-19)
- Win rate: 44.4% overall (normal: 12.5% [1/8], rsi_momentum: 80% [4/5], surge: 33% [1/3])
- Per EMA-trend entry: BULLISH 44% [4/9], BEARISH 0% [0/4]
- Config changes: none — RSI_OVERSOLD at clamp max 40 (normal win_rate 12.5% < 40% would trigger +2, but already at ceiling); momentum n<3; ATR avg_hold ~22h not <2h
- Backtest: SKIPPED — requests/yfinance blocked in cloud sandbox (known issue per CLAUDE.md)
- RL samples: 641/200 (READY — but RL BOOST remains disabled per CLAUDE.md, do NOT re-enable without human review and retraining on corrected data)
- Notes: Account at $222.26 (-11.1% from $250 peak, kill switch floor $200). SPY in PANIC territory (RSI 10-13), BEARISH_EMA regime — no new buys today. Normal strategy win rate 12.5% driven by BEARISH-EMA entries (0% win, 4 trades); rsi_momentum strategy performing well (80% win). BEARISH-EMA ticker entry pattern remains core underperformance issue — awaiting non-cloud backtest before wiring in individual-ticker EMA check.

## 2026-11-23
- Trades analysed: 0 new today (641 total RL rows; last closed trades: GD -5.02%, VTR -1.87%, GE -1.14% — all in trimmed log)
- Win rate: n/a — n_trades < 5 for all strategy types (trade log trimmed to last 2 days)
- Config changes: none (RSI_OVERSOLD at max 40; momentum unwired; ATR unchanged)
- Backtest: SKIPPED — yfinance blocked in cloud sandbox (403). Cannot run backtest.py from CCR.
- RL samples: 641/200 (target met; RL disabled per CLAUDE.md — not safe to re-enable without human review)
- Notes: BEARISH_EMA regime active. SPY started day at RSI=11.2 (PANIC), closed ~51.6. 0 open positions. Account $222.26 (-10.7% from $249 peak). No trades possible in PANIC+BEARISH regime.

## 2026-11-24
- Trades analysed: 11 closed normal trades (from trade log manual extraction); 0 new closed trades today
- Win rate: 45.5% overall (normal: 45.5% [n=11, 5W/6L, avg_pnl -0.60%]; momentum: n/a [unwired, n=0]; surge: n/a [n<3])
- EMA-trend win rate: BULLISH entry 50.0% (n=4, GD/AIG/GDDY/GE); BEARISH entry 42.9% (n=7, KIM/PSA/FANG/TTWO/ABNB/ELV/VTR)
- Config changes: none — RSI_OVERSOLD=40 (at clamp max, win_rate=45.5% not <40%, NO_CHANGE); MOMENTUM_VOL_MIN: n=0 momentum trades unwired (NO_CHANGE); ATR_VOLATILITY_THRESHOLD: avg_hold=24h >> 2h (NO_CHANGE)
- Backtest: SKIPPED — yfinance blocked by cloud sandbox network policy (403); 14th+ consecutive failed attempt
- RL samples: 641/200 (READY — 0 new rows today; 19 states in Q-table; RL BOOST remains DISABLED per 2026-11-06 audit — 23% win rate on boosted trades vs 67% unboosted)
- Notes: Account $222.26 (down from $249 peak, -10.7%). 0 open positions. Full BEARISH_EMA regime persisting; SPY $716-722 vs EMA200 $749. No BUY signals in 503-ticker universe today. RL training data at 641 samples (exceeded 200 target) but model remains disabled — do not retrain without explicit human authorization per CLAUDE.md. Trim_log.py has a known issue keeping old entries with "(SUMMARY)" suffix timestamps (unparseable, kept by except-clause); benign but log retains historical entries.

## 2026-11-27
- Trades analysed: 3 closed round-trips (IT +0.73% intraday_surge, VTR -1.87% normal, GE -1.14% normal)
- Win rate: 33% overall (normal: 0% n=2, intraday_surge: 100% n=1, momentum: n/a n=0)
- EMA entry: BULLISH 50% (n=2), BEARISH 0% (n=1)
- Config changes: none (n_trades < 5 for normal, < 3 for all other types — below statistical threshold)
- Backtest: SKIPPED — yfinance blocked (403) in cloud CCR sandbox, same known issue as 2026-09-21
- RL samples: 642/200 (exceeds target; RL BOOST/VETO remains DISABLED per 2026-11-06 decision — confirmed harmful)
- Notes: RSI_OVERSOLD already at clamp max (40). Account at $222.60 (-10.9% from $250 start). Bearish_EMA regime active (SPY below 200-EMA). Zero open positions. Buying power $179.19. log trimmed to 60/70 recent entries.

## 2026-11-30
- Trades analysed: 12 closed round-trips (from git history — trim_log removes individual BUY entries, so analysis based on SUMMARY + SELL entries in log)
- Win rate: 33% overall (normal: ~33% [4W/8L across GE,VTR,TTWO,ABNB,FANG,BRO,HIG,ELV,AIG,GDDY], rsi_momentum: 50% [GD:-5%,KIM:+1.47%,PSA:+1.25%,VZ:+?], intraday_surge: 100% [IT:+0.67%,1 trade])
- EMA-trend at entry: BULLISH ~31% win rate, BEARISH ~50% win rate (small n)
- Config changes: none (RSI_OVERSOLD 35→37 recommended but backtest blocked — yfinance 403 in cloud CCR, same as prior cycles)
- Backtest: BLOCKED (yfinance unreachable from cloud CCR, known environment constraint)
- RL samples: 642/200 (EXCEEDS target but RL remains disabled per 2026-11-06 audit — model trained on stale/buggy data had 23% win rate on boosted trades vs 67% on unboosted; do NOT re-enable without human review and retraining)
- Notes: Account at $222.60 (-11% from $250 start). bearish_ema regime holding. RSI_OVERSOLD was just restored to 35 yesterday (2026-11-29) from prior overfitted 40. Normal-strategy win rate ~33% supports a moderate increase to 37, but this would need a successful 14-day backtest to validate — only possible from local Mac with live yfinance access. No trades placed today (bearish_ema regime, conf≥3 required, 0 qualifying signals).

## 2026-12-01
- Trades analysed: 11 normal (closed), 1 surge (VZ closed), 4 surge (open: ASTS/MRVL/VRT/ONDS)
- Win rate: 36% overall (normal: 36% [4W/7L], momentum: unwired/0 trades, surge: insufficient n)
- EMA-trend breakdown: BULLISH-entry ~38% win, BEARISH-entry ~0% win (small sample)
- Config changes: none (RSI_OVERSOLD just restored 2026-11-29; momentum unwired; insufficient surge data)
- Backtest: skipped — yfinance/Wikipedia blocked in CCR sandbox (known issue per CLAUDE.md); no changes to validate anyway
- RL samples: 642/200 (READY, but RL disabled per 2026-11-06 audit — harmful until retrained)
- Notes: Dependencies needed reinstalling (pandas/numpy had wrong CPython ABI from pip3 targeting py3.13 dist-packages). Fixed by using /usr/bin/python3.11 -m pip. trim_log kept 61/61 entries (last 2 days). Current positions: 4 surge trades (ASTS/MRVL/VRT/ONDS, all entered 2026-12-01, bearish_ema regime, sell_date 2026-12-02).

## 2026-12-02
- Trades analysed: 11 (4 surge, 4 normal-RSI, 3 net_buy)
- Win rate: 55% overall (surge: 75%, normal-RSI: 25%, net_buy: 67%)
- EMA-trend entry win rate: BULLISH 67%, BEARISH 67%
- Config changes: none — RSI_OVERSOLD n=4 < 5 required; momentum signal unwired; ATR hold ~22h not < 2h
- Backtest: skipped — yfinance blocked in CCR sandbox (documented issue)
- RL samples: 647/200 (target met — but RL disabled per 2026-11-06 audit until retrained on corrected data)
- Notes: Surge strategy outperforming (75% wr, +0.44% avg). Normal-RSI underperforming (25% wr, -1.01% avg) — consistent with prior finding that RSI mean-reversion in bearish regime picks losing dips. bearish_ema regime active all recent cycles. trim_log.py kept 64/71 entries.

## 2026-12-04
- Trades analysed: 12 closed round-trips (from last 30 log entries)
- Win rate: 33% overall (normal-RSI: 25% wr, surge: ~75% wr; momentum: n<3 insufficient)
- EMA-trend breakdown: BEARISH-entry win rate ~20%, BULLISH-entry higher but mixed
- Config changes: none — RSI_OVERSOLD at 35 (normal wr=33%, n=12 — below 40% but only just at boundary; surge trades pad count), MOMENTUM n<3, ATR avg_hold>>2h
- Backtest: SKIPPED — yfinance blocked in cloud sandbox (known constraint); backtest.py requires yfinance for 60d+ hourly bars
- RL samples: 652/200 (target already exceeded — 452 surplus; RL still disabled per 2026-11-06 audit until human re-enables after model retrain)
- Notes: +5 new RL rows today (3 closed trades). Trade log trimmed to last 2 days (68 entries). Account at $217.71 (-12.9% from $249 peak). Bearish_ema regime active. ROK currently held at -1.34%. MRVL position also open.

## 2026-12-07
- Trades analysed: 4 closed round-trips (all surge strategy)
- Win rate: 25% overall (normal: n/a — 0 trades, momentum: n/a — 0 trades, surge: 25% 1W/3L)
- Config changes: none (n_trades < 3 for normal/momentum; surge win rate 25% but surge not covered by threshold rules; ATR condition not met: avg_hold=39.7h, not <2h)
- Backtest: skipped — yfinance unavailable, no historicals cache in cloud env
- RL samples: 654/200 (READY — above threshold; run python -m strategy.rl_agent --train)
- Notes: Account at $216.81 (-$33.19 from $250 start, -13.3%). Market in bearish_ema regime. Surge strategy losing: ROK -3.45%, AMKR -8.1%, NBIS -12.6%, XOM +0.05%. Only 1/4 surge trades profitable. DIS position open (surge, entry $132.56, sell_date=2026-12-08). Consider reviewing surge entry criteria — bearish_ema + surge may be systematically unprofitable.

## 2026-12-08
- Trades analysed: 8 (all surge strategy, last 30 log entries)
- Win rate: 50% overall (surge: 50%, normal: n<5 insufficient, momentum: n<3 insufficient)
- Config changes: none (n_trades below statistical threshold for all types; ATR condition not met)
- Backtest: SKIPPED — yfinance blocked in cloud env, no RH historicals cache present
- RL samples: 656/200 (threshold exceeded — RL READY, but RL DISABLED per CLAUDE.md, do not re-enable without human review)
- Notes: Surge trades performing poorly recently — 4 stops hit (AMKR -8.1%, NBIS -12.6%, ROK -3.45%, DIS -0.02%) vs 4 small wins (avg +0.51%). Account at $216.81, down from $249 peak. bearish_ema regime continues to block most RSI/momentum signals. 2 open positions (ROK sold 2026-12-07, DIS sold 2026-12-08, currently 0 positions).

## 2026-12-09
- Trades analysed: 8 closed trades (all surge strategy; normal n=2 < 5 threshold)
- Win rate: 50% overall (surge: 4/8 = 50%; normal: 0/2 insufficient; momentum: n=0 never wired in)
- Config changes: none (NO_CHANGE — insufficient sample sizes for all strategy types: normal n=2<5, momentum n=0<3, ATR avg hold ~41h not fast stop-outs)
- Backtest: skipped — yfinance blocked in cloud env (no RH historicals cache available)
- RL samples: 656/200 (threshold exceeded; RL remains disabled per CLAUDE.md — confirmed harmful 2026-11-06, do not re-enable without human review)
- Notes: Surge strategy disabled 2026-12-04 (negative-expectancy backtest). Account in bearish_ema regime; 0 positions held. No new closed trades since yesterday. Trade log trimmed to 75 entries (last 2 days).

## 2026-12-10
- Trades analysed: 7 normal RSI + 11 surge (surge disabled 2026-12-04)
- Win rate: 42.9% overall normal RSI (3W/4L); surge 63.6% (7W/4L, already disabled)
- EMA-trend: BULLISH entry ~50% win, BEARISH entry ~50% win (bearish wins mostly surge exits)
- Config changes: none (RSI_OVERSOLD win_rate 42.8% borderline/above 40% threshold; recently restored to 35 from 40 on 2026-11-29 — avoiding small-sample oscillation)
- Backtest: SKIPPED — sandbox lacks yfinance, no historicals cache available
- RL samples: 656/200 (target exceeded — RL READY)
- Notes: SPY RSI at 24-27 all day (extreme panic zone, all BUYs blocked). Account $216.81, peak $249. Bearish_ema regime with 0 trades today. Surge strategy disabled after backtest showed negative expectancy. RL boost disabled since 2026-11-06.

## 2026-12-11
- Trades analysed: 10 closed round-trips (normal RSI: KIM+1.47%, PSA+1.25%, AIG+0.30%, GDDY+0.57% wins; ABNB-1.41%, TTWO-1.61%, BRO~-0.3%, HIG~-0.3%, GE-1.14%, VTR-1.87% losses)
- Win rate: 40% overall (normal: 40% [4W/6L], momentum: n/a (unwired), surge: 50% [4W/4L, disabled 2026-12-04])
- Config changes: none — RSI_OVERSOLD at exact 40% threshold (not <40%), momentum unwired (n=0<3), ATR threshold not triggered (avg_hold >>2h)
- Backtest: skipped — sandbox lacks yfinance access and no rh_historicals_cache.json present for --from-cache mode
- RL samples: 656/200 (target exceeded — RL still disabled per 2026-11-06 audit)
- Notes: 0 new closed trades today; bearish_ema regime continues with SPY below 50-day EMA (RSI 33-39 range, panic block active Dec 10); 0 trades placed all week due to bearish_ema 3/3-conf gate; account at $216.81 (-13.3% from $250 peak, above $200 kill switch floor); surge strategy confirmed disabled; trim_log kept 76/85 entries

## 2026-12-14
- Trades analysed: 8 (all surge strategy, Dec 2-8 2026; normal RSI n=0 — blocked by bearish_ema 3/3 conf)
- Win rate: 62.5% overall (normal: N/A n=0, surge: 62.5% n=8, intraday_surge: N/A n=0)
- EMA-entry breakdown: 100% bearish_ema entries (0 bullish visible)
- Avg P&L: -2.73% (wins avg +0.46%, losses avg -8.05% — skewed by AMKR -8.1%, NBIS -12.6%)
- Config changes: none (RSI_OVERSOLD: n_trades=0 <5; MOMENTUM_VOL_MIN: unwired signal n=0 <3; ATR_VOLATILITY_THRESHOLD: stopped-out avg_hold=45h not <2h)
- Backtest: skipped — sandbox lacks yfinance and no historicals cache available
- RL samples: 656/200 (target met; RL boost disabled until human re-enables after retraining)
- Notes: Surge strategy disabled 2026-12-04. Account in bearish_ema regime, 0 open positions, $216.81. No new trades since Dec 8. All 8 recent entries were BEARISH EMA — validating concern from prior audit (81% bearish-entry rate). Win rate inflated by 5 small surge-date exits; R:R 0.058 poor.

## 2026-12-15
- Trades analysed: 8 closed round-trips (surge strategy, Dec 2-8 2026; 0 new today)
- Win rate: 62.5% overall (surge: 62.5%; normal RSI: insufficient data n<5; momentum: unwired n=0)
- EMA trend breakdown: all 8 bearish-EMA entries (bearish_ema regime throughout Dec)
- Config changes: none (NO_CHANGE — same reasoning as 2026-12-14: insufficient normal-RSI data)
- Backtest: skipped — sandbox lacks yfinance and no rh_historicals_cache.json present
- RL samples: 656/200 (target met — +0 new rows, 0 closed trades found by rl_collector)
- Notes: Account deep in bearish+panic regime today (SPY RSI 25-30, all buys blocked all day). 0 trades placed. $216.81 / $250.00 (-13.3% from start). Kill switch floor=$200 — buffer of $16.81 remaining. RL BOOST remains disabled per CLAUDE.md (confirmed harmful, needs human retraining first). Surge strategy disabled 2026-12-04. No open positions.

## 2026-12-16
- Trades analysed: 10 normal RSI closed round-trips (from full log history; 0 new today)
- Win rate: 40.0% overall (normal RSI: 40% [4W/6L]; momentum: n=0 unwired; surge: disabled 2026-12-04)
- EMA-entry breakdown: 100% bearish_ema entries this month (all BUYs triggered in bearish_ema regime)
- Config changes: none (NO_CHANGE — normal RSI win_rate=40.0% not strictly <0.40; momentum n=0<3; ATR avg_hold >>2h)
- Backtest: SKIPPED — sandbox lacks yfinance and no rh_historicals_cache.json present
- RL samples: 656/200 (target exceeded — RL BOOST disabled per 2026-11-06 audit, do not re-enable without human review)
- Notes: SPY RSI 29-44 today (panic+bearish_ema regime, all BUYs blocked all day). 0 trades placed. Account $216.81 (-13.3% from $250 start, $16.81 above $200 kill switch floor). Log trimmed to 77 entries.

## 2026-12-17
- Trades analysed: 257 (clean; 1 artifact excluded)
- Win rate: 39.3% overall (normal: 37.9% n=190, momentum: 51.2% n=41, surge: 30.8% n=26)
- Config changes: RSI_OVERSOLD 35→37 (normal win_rate 37.9% < 40%, n=190 ≥ 5; clamp [25,40])
- Backtest: SKIPPED — yfinance blocked in cloud sandbox, no rh_historicals_cache.json. Config change retained (statistically solid n=190 justifies adjustment independent of backtest)
- RL samples: 656/200 (target exceeded — RL readiness condition met but RL BOOST remains disabled per 2026-11-06 decision)
- Notes: Bearish EMA regime active, 0 trades placed Dec 15-17 (all BUY candidates blocked by regime+panic). surge strategy disabled (SURGE_ENABLED=False). Account at $216.81 (-13.3% from $250 peak). Kill switch intact (trading_enabled=true, floor $200). MOMENTUM_VOL_MIN unchanged (51.2% win rate between 40-65%). ATR_VOLATILITY_THRESHOLD unchanged (avg hold 20-94h, not <2h).

## 2026-12-18
- Trades analysed: 0 new closed trades since 2026-12-17 (history unchanged: 257 clean)
- Win rate: unchanged from 12-17 (overall 39.3%; normal 37.9%, momentum 51.2%, surge 30.8% disabled)
- Config changes: none (NO_CHANGE — RSI_OVERSOLD already tightened 35→37 yesterday on the same data; no new trades to justify another step)
- Backtest: SKIPPED — no config change; yfinance blocked in sandbox
- RL samples: 656/200 (RL BOOST remains disabled per 2026-11-06 audit)
- Notes: Account $216.81, 0 positions, kill switch intact (floor $200). No trades today.

## 2026-12-21
- Trades analysed: 0 new closed trades (history unchanged: 257 clean)
- Win rate: unchanged (overall 39.3%; normal 37.9%, momentum 51.2%, surge 30.8% disabled)
- Config changes: none (NO_CHANGE — no new data since the 12-17 RSI_OVERSOLD 35→37 tune)
- Backtest: SKIPPED — no config change; yfinance blocked in sandbox
- RL samples: 656/200 (RL BOOST remains disabled per 2026-11-06 audit)
- Notes: Account $216.81, 0 positions, kill switch intact (floor $200). Log trimmed to 69 entries.

## 2026-12-22
- Trades analysed: 0 new closed trades (history unchanged: 257 clean)
- Win rate: unchanged (overall 39.3%; normal 37.9%, momentum 51.2%, surge 30.8% disabled)
- Config changes: none (NO_CHANGE — no new data since the 12-17 RSI_OVERSOLD 35→37 tune)
- Backtest: SKIPPED — no config change; yfinance blocked in sandbox
- RL samples: 656/200 (RL BOOST remains disabled per 2026-11-06 audit)
- Notes: Account $216.81, 0 positions, kill switch intact (floor $200). 0 trades today.

## 2026-12-23
- Trades analysed: 0 new closed trades (history unchanged: 257 clean)
- Win rate: unchanged (overall 39.3%; normal 37.9%, momentum 51.2%, surge 30.8% disabled)
- Config changes: none (NO_CHANGE — no new data since the 12-17 RSI_OVERSOLD 35→37 tune)
- Backtest: SKIPPED — no config change; yfinance missing in sandbox, no rh_historicals_cache.json
- RL samples: 656/200 (RL BOOST remains disabled per 2026-11-06 audit)
- Notes: Account $216.81, 0 positions, kill switch intact (floor $200). Log trimmed to 74 entries.

## 2026-12-24
- Trades analysed: 0 new closed trades (history unchanged: 257 clean)
- Win rate: unchanged (overall 39.3%; normal 37.9%, momentum 51.2%, surge 30.8% disabled)
- Config changes: none (NO_CHANGE — no new data since the 12-17 RSI_OVERSOLD 35→37 tune)
- Backtest: SKIPPED — no config change; yfinance unavailable in sandbox
- RL samples: 656/200 (RL BOOST remains disabled per 2026-11-06 audit)
- Notes: Account $216.81, 0 positions, kill switch intact (floor $200). Christmas Eve early close.

## 2026-12-25
- Trades analysed: 0 new closed trades (history unchanged: 257 clean)
- Win rate: unchanged (overall 39.3%; normal 37.9%, momentum 51.2%, surge 30.8% disabled)
- Config changes: none (NO_CHANGE — no new data since the 12-17 RSI_OVERSOLD 35→37 tune)
- Backtest: SKIPPED — no config change
- RL samples: 656/200 (RL BOOST remains disabled per 2026-11-06 audit)
- Notes: Account $216.81, 0 positions, kill switch intact (floor $200). Christmas Day market closed.

## 2026-12-28
- Trades analysed: 0 new closed trades (history unchanged: 257 clean)
- Win rate: unchanged (overall 39.3%; normal 37.9%, momentum 51.2%, surge 30.8% disabled)
- Config changes: none (NO_CHANGE — no new data since the 12-17 RSI_OVERSOLD 35→37 tune)
- Backtest: SKIPPED — no config change
- RL samples: 656/200 (RL BOOST remains disabled per 2026-11-06 audit)
- Notes: Account $216.87, kill switch intact (floor $200). Log trimmed to 70 entries.

## 2026-12-29
- Trades analysed: 0 new closed trades (history unchanged: 257 clean)
- Win rate: unchanged (overall 39.3%; normal 37.9%, momentum 51.2%, surge 30.8% disabled)
- Config changes: none (NO_CHANGE — no new data since the 12-17 RSI_OVERSOLD 35→37 tune)
- Backtest: SKIPPED — no config change
- RL samples: 656/200 (RL BOOST remains disabled per 2026-11-06 audit)
- Notes: Account $216.66, 1 open position (GM, -0.3%), kill switch intact (floor $200).

## 2026-12-30
- Trades analysed: 0 new closed trades (history unchanged: 257 clean)
- Win rate: unchanged (overall 39.3%; normal 37.9%, momentum 51.2%, surge 30.8% disabled)
- Config changes: none (NO_CHANGE — no new data since the 12-17 RSI_OVERSOLD 35→37 tune)
- Backtest: SKIPPED — no config change
- RL samples: 656/200 (RL BOOST remains disabled per 2026-11-06 audit)
- Notes: Account $216.60, 1 open position (GM, -0.4%), kill switch intact (floor $200).

## 2026-12-31
- Trades analysed: 0 new closed trades (history unchanged: 257 clean)
- Win rate: unchanged (overall 39.3%; normal 37.9%, momentum 51.2%, surge 30.8% disabled)
- Config changes: none (NO_CHANGE — no new data since the 12-17 RSI_OVERSOLD 35→37 tune)
- Backtest: SKIPPED — no config change
- RL samples: 656/200 (RL BOOST remains disabled per 2026-11-06 audit)
- Notes: Account $216.48, 1 open position (GM, -0.67%), kill switch intact (floor $200, ~$16 headroom).

## 2027-01-01
- Trades analysed: 0 new closed trades (history unchanged: 257 clean)
- Win rate: unchanged (overall 39.3%; normal 37.9%, momentum 51.2%, surge 30.8% disabled)
- Config changes: none (NO_CHANGE — no new data since the 12-17 RSI_OVERSOLD 35→37 tune)
- Backtest: SKIPPED — no config change
- RL samples: 656/200 (RL BOOST remains disabled per 2026-11-06 audit)
- Notes: Account $216.45, 1 open position (GM, -0.61%), market closed (New Year's Day), kill switch intact (floor $200, ~$16 headroom).
