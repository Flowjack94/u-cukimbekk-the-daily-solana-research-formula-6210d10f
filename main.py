#!/usr/bin/env python3
"""The Daily Solana Research Formula.

Writes one practical AI workflow formula for automating daily Solana
market research and alerting to /output/entry.txt (UTF-8, 1-600 chars).
Stdlib only, no network.
"""

import os

ENTRY = (
    "DAILY SOLANA RESEARCH FORMULA. 1) Run 06:00 UTC, recheck 4h. "
    "2) Pull: CoinGecko+Birdeye price/volume; Helius webhooks whale moves/mints; "
    "Dune addresses/TVL/stablecoin flows; Santiment/LunarCrush sentiment. "
    "3) Z-score vs 30d mean; ACT only if >=2 independent signals agree and move >2 sigma; "
    "whale >$500k = one signal. "
    "4) Telegram bot, INFO/WATCH/ACT; ACT pages on-call, rest 07:00 UTC digest. "
    "5) Dedup: SHA-256 hash, 6h cooldown, quiet 22-06 UTC except ACT. "
    "6) Log all to Postgres. "
    "7) Retry 3x exponential backoff; stale >15min = no alert + page on-call; "
    "429: back off, never silent-drop."
)

# Gate: the competition accepts 1-600 chars; refuse to emit an out-of-gate entry.
assert 1 <= len(ENTRY) <= 600, f"entry {len(ENTRY)} chars is outside the 1-600 gate"


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
