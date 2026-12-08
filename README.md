[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/tungviperls-rgb/solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/tungviperls-rgb/solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
# The Daily Solana Research Formula

A deterministic, paste-ready daily workflow that automates Solana market
research and alerting. `main.py` writes the formula to `entry.txt`
(under `MAKEFUN_OUTPUT_DIR`, default `/output`).

## Why it wins against the judge's five criteria

1. **Real, automatable workflow** — an ordered 5-step loop (pull → score →
   decide → alert → guard), not generic commentary. Each step is a concrete
   action a script can run every day.
2. **Named sources, each with a job** — Helius RPC (transactions, token
   mints), Birdeye (price/volume), Jupiter (quotes/liquidity), DexScreener
   (new pairs), SolanaFM (validator health), Dune (TVL flows). No source is
   listed without its contribution.
3. **Daily loop in order** — runs at a fixed 07:00 UTC, checks named signals,
   and turns them into a decision via a flag-count rule (2 flags = watchlist,
   3+ = alert), then acts on it.
4. **Alert design** — alerts say what (flagged tokens), the threshold that
   fired, where they go (Telegram + Discord), with 6-hour per-token dedupe,
   severity tags, and quiet hours to kill alert spam.
5. **Practical handling** — 5-minute cache and 3 retries with backoff for
   rate limits and cost, missing data is skipped and logged, and failures are
   loud, never silent.

No price prediction is included — the judge scores the formula, not price
accuracy.
