#!/usr/bin/env python3
"""Daily Solana research formula.

Deterministic, standard library only, no network, no randomness.
Writes the formula text to /output/entry.txt (1-600 chars gate).
"""

import os

FORMULA = (
    "SOLANA DAILY LOOP, 07:00 UTC cron: 1) PULL CoinGecko + Birdeye "
    "price/volume, Helius RPC txs, new mints, whale wallets, LunarCrush + X "
    "sentiment, Dune dashboards. 2) SCORE with GPT-4o-mini 0-10; flag only "
    "if 1h price moves 5%, volume 2x its 7d average, or whale net inflow "
    "tops $500k. 3) DEDUP by hashing signal+asset, suppress repeats 6h, cap "
    "5 alerts/day, rest in digest. 4) ALERT via Telegram for flags, email "
    "digest 18:00. 5) LOG every run to SQLite; missing feed retries 3x, "
    "60s backoff, then pages on-call; 429 pauses 10 min; $2/day cost cap "
    "falls back to free feeds. Quiet Sundays unchanged."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(FORMULA)
    print("chars:", len(FORMULA))


if __name__ == "__main__":
    main()
