#!/usr/bin/env python3
"""The Daily Solana Research Formula.

Writes the daily Solana market-research workflow formula to
/output/entry.txt (1-600 UTF-8 characters, per the gate).
"""

import os

ENTRY = (
    "DAILY SOLANA RESEARCH LOOP - 06:00 UTC cron (GitHub Actions), every "
    "day incl. Sundays. "
    "1) PULL: CoinGecko SOL price/volume, Helius RPC tx count + active "
    "wallets, Birdeye DEX volume, Santiment social volume. "
    "2) SCORE: flag SOL +/-5% in 24h, DEX volume +50% vs 7-day median, "
    "whale tx >$1M via Helius webhooks. "
    "3) FILTER: act only if 2 of 3 fire and z-score >2 vs 30-day baseline; "
    "else log and skip. "
    "4) ALERT: single Telegram digest 07:00 UTC, dedupe by signal hash 24h, "
    "repeats muted. "
    "5) FAIL-SAFE: retry 3x w/ backoff, cache last good data, page operator "
    "after 2 straight failures."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
