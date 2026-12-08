"""The Daily Solana Research Formula.

Deterministic daily research loop for Solana: pulls named on-chain and
market sources, scores signals against fixed thresholds, and routes
deduplicated alerts. Writes the formula to entry.txt.
"""

import os

ENTRY = (
    "Daily Solana research loop, runs 07:00 UTC:\n"
    "1. Pull: Helius RPC (txs, token mints), Birdeye (price, volume), "
    "Jupiter (quotes, liquidity), DexScreener (new pairs), SolanaFM "
    "(validator health), Dune (TVL flows).\n"
    "2. Score: volume >2x 7-day avg, TVL shift >15%, new-pair liquidity "
    "<$50k = flag each.\n"
    "3. Decide: 2 flags = watchlist; 3+ flags = alert.\n"
    "4. Alert: Telegram + Discord, dedupe 6h per token, re-alert only if "
    "still flagged, severity tags, quiet hours 00:00-06:00 UTC.\n"
    "5. Guard: 5-min cache, retry 3x with backoff, missing data = skip "
    "and log, fail loud, never silent.\n"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
