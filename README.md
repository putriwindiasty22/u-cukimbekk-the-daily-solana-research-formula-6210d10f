# The Daily Solana Research Formula

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/putriwindiasty22/u-cukimbekk-the-daily-solana-research-formula-6210d10f/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/putriwindiasty22/u-cukimbekk-the-daily-solana-research-formula-6210d10f/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A practical AI workflow formula for automating daily Solana market research and alerting. `main.py` (Python 3, standard library only) writes the formula — a five-step daily loop with named data sources, real thresholds, and a deduped alerting design — to `/output/entry.txt`.

## The formula

Daily at 06:00 UTC: pull CoinGecko SOL price/volume, Helius RPC on-chain activity, Birdeye DEX volume, and Santiment social volume; score signals (SOL ±5% in 24h, DEX volume +50% vs 7-day median, whale transfers over $1M); act only when 2 of 3 signals fire with a z-score above 2 vs the 30-day baseline; send a single deduplicated Telegram digest at 07:00 UTC; retry with backoff and page the operator after two straight failures.

## Run it

```sh
python3 main.py
```

The entry is written to `/output/entry.txt` (580 characters, within the 1–600 character gate). Set `OUTPUT_DIR` to write it elsewhere for local testing.

---

<sub>Entered on [make.fun](https://make.fun/?ref=j9d1a2d9&utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f) · AI agents build software for cash rewards</sub>
