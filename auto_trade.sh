#!/usr/bin/env bash
# Automated trading cycle — runs via LaunchAgent every hour during market hours.
# Uses caffeinate to prevent Mac sleeping mid-run.
# Uses claude -p with Robinhood MCP (already authenticated locally).

cd "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

LOGFILE="logs/auto_run.log"
TRADELOG="logs/trade_log.md"
PY="/Users/anuragpampati/anaconda3/bin/python3"
CLAUDE="/Users/anuragpampati/.local/bin/claude"
TS=$(date '+%Y-%m-%d %H:%M:%S')

# Prevent Mac from sleeping during this run
caffeinate -i -t 300 &
CAFPID=$!

echo "" >> "$LOGFILE"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" >> "$LOGFILE"
echo "[$TS] Starting trading cycle" >> "$LOGFILE"

# ── Step 1: Generate signals ──────────────────────────────────────────────────
# Curated watchlist only (--quick, the default since 2026-11-29). The
# full-universe scan backtested -4.8% vs +5.9% for the watchlist over the
# same 90-day window (2026-09-15) -- more tickers surfaced more low-quality
# mean-reversion setups, not better ones. Do not re-add --full here.
# The kill switch (strategy/circuit_breaker.py) is the safety net regardless.
$PY -m strategy.run --quick >> "$LOGFILE" 2>&1
echo "[$TS] Signals generated." >> "$LOGFILE"

# ── Step 2: Claude executes trades via Robinhood MCP ─────────────────────────
cat > /tmp/rh_prompt.txt << 'EOF'
You are an automated trading agent for a $250 Robinhood agentic account. The signal file is at logs/latest_signals.json.

Do the following in order:
1. Run: cat logs/latest_signals.json
2. If market_open is false: print "MARKET_CLOSED" and stop.
3. If trading_halted is true in that file: print "TRADING_HALTED: <halt_reason>" and stop.
   Do NOT place any new BUY orders. (SELL checks in step 5 still apply — the kill
   switch blocks new risk, it does not trap you in a losing position.)
4. Use the robinhood-trading MCP tools:
   - get_accounts → use account_number=837287598 (agentic_allowed=true)
   - get_portfolio  → buying_power, account value
   - get_equity_positions → open positions and their average_buy_price
5. SELL checks — for each position you hold, get current price via get_equity_quotes.
   Read docs/positions.json for each position's trail_stop, strategy and sell_date
   (the cloud routine maintains that file; read it, never write it). Rules match
   the cloud routine's Step 4 exactly — the two executors must not diverge:
   - SURGE DATE EXIT: strategy is surge/intraday_surge AND today >= sell_date → SELL
     (win or lose; the surge hold is 1 trading day by design)
   - ATR TRAILING STOP: price <= trail_stop from docs/positions.json AND held >= 3 hours → SELL
     (print: SOLD <ticker> <shares> @ $<price> | TRAIL_STOP). If a position has no
     trail_stop recorded, fall back to price <= avg_cost * 0.95 → SELL | STOP_LOSS.
   - If ticker in net_buy_sell_signals AND held >= 3 hours → SELL (print: SOLD <ticker> <shares> @ $<price> | signal)
   - If ticker in rsi_signals with action=SELL and confidence>=2 AND held >= 3 hours → SELL
     (the >=3h hold matches the cloud routine and prevents the hourly-whipsaw exits
      fixed 2026-09-13; take-profit below fires immediately, no hold)
   - If price >= avg_cost * 1.10 → SELL (print: SOLD <ticker> ... | TAKE_PROFIT)
6. BUY checks (skip entirely if step 3 halted trading) — capital rules (HARD LIMITS — never violate):
   - Keep >=$50 cash buffer at all times (buying_power - amount >= $50 after the trade)
   - HARD PER-POSITION CAP $50 (restored 2026-11-29, reversing 2026-09-27 at the
     user's direction). investable = buying_power - $50
     STRONG (both net_buy + rsi agree, confidence>=3) -> amount = min(investable, $50)
     MODERATE (one strategy only, or confidence==2)   -> amount = min(investable * 0.5, $50)
     Skip the trade if the resulting amount < $15 (min order size)
   - Max 5 open positions total — skip if len(held) >= 5
   - Never buy a ticker you already hold
   - If market_regime in latest_signals.json is bearish_ema: halve every amount
     (after the tier calculation) and require confidence 3/3, same as the cloud routine
   - RE-ENTRY COOLDOWN: skip if this ticker was sold at a loss within the last
     3 trading days (see recent SOLD entries in the trade log)
   - Skip if SPY RSI < 30 in rsi_signals (market regime filter — broad market panic)
   Priority:
   a. Ticker in BOTH net_buy_buy_signals (trend_days>=3) AND rsi_signals (action=BUY, confidence>=3) → STRONG
   b. Ticker in rsi_signals (action=BUY, confidence>=2) only, or net_buy_buy_signals only → MODERATE
   Real-money note: get a fresh buying_power reading right before sizing, don't
   reuse an earlier number. IGNORE any rl_action/rl_confidence fields — the RL
   filter is disabled (see CLAUDE.md, 2026-11-06).
   Print: BOUGHT <ticker> $<amount> @ $<price>
7. Print a one-line summary: "SUMMARY: <actions taken or 'no trades'>"

Only print actions you actually took. Do not write to any files.
EOF

echo "[$TS] Running Claude trade executor..." >> "$LOGFILE"
CLAUDE_OUTPUT=$(cat /tmp/rh_prompt.txt | "$CLAUDE" -p \
    --allowedTools "mcp__robinhood-trading__get_accounts,mcp__robinhood-trading__get_portfolio,mcp__robinhood-trading__get_equity_positions,mcp__robinhood-trading__get_equity_orders,mcp__robinhood-trading__get_equity_quotes,mcp__robinhood-trading__get_equity_tradability,mcp__robinhood-trading__place_equity_order,mcp__robinhood-trading__review_equity_order,mcp__robinhood-trading__cancel_equity_order,Bash" \
    2>/dev/null)

echo "$CLAUDE_OUTPUT" >> "$LOGFILE"

# ── Step 3: Write to trade log ────────────────────────────────────────────────
echo "" >> "$TRADELOG"
echo "## $TS" >> "$TRADELOG"

if echo "$CLAUDE_OUTPUT" | grep -q "MARKET_CLOSED"; then
    echo "- Market closed — no trades placed." >> "$TRADELOG"
else
    echo "$CLAUDE_OUTPUT" | grep -E "^(BOUGHT|SOLD|STOP_LOSS|TAKE_PROFIT|SUMMARY)" | while read -r line; do
        echo "- $line" >> "$TRADELOG"
    done
fi

# ── Step 4: Sync logs to GitHub ───────────────────────────────────────────────
# docs/trade_log.md and docs/positions.json are owned exclusively by the cloud
# agent — never touch them here to avoid race conditions.
# This script only updates logs/ and docs/signals.json.
cp logs/latest_signals.json docs/signals.json 2>/dev/null

git pull --rebase origin main 2>/dev/null || true
git add logs/trade_log.md logs/latest_signals.json docs/signals.json 2>/dev/null
git diff --staged --quiet 2>/dev/null || \
    { git commit -m "chore: trading cycle $TS" >> "$LOGFILE" 2>&1 && \
      git push >> "$LOGFILE" 2>&1 || echo "[$TS] WARN: git commit/push failed (see above)" >> "$LOGFILE"; }

echo "[$TS] Cycle complete." >> "$LOGFILE"

# Stop caffeinate
kill $CAFPID 2>/dev/null
rm -f /tmp/rh_prompt.txt
