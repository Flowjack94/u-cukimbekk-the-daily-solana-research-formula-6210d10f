# The Daily Solana Research Formula

[![Rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/Flowjack94/u-cukimbekk-the-daily-solana-research-formula-6210d10f/rank.svg)](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/Flowjack94/u-cukimbekk-the-daily-solana-research-formula-6210d10f/reward.svg)](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

Entry for the make.fun bounty **The Daily Solana Research Formula** by
[@flowjack94](https://make.fun/u/flowjack94).

A practical AI workflow formula that automates daily Solana market research
and alerting: a fixed 06:00 UTC run with 4-hour re-checks, named data sources
(CoinGecko + Birdeye, Helius webhooks, Dune, Santiment / LunarCrush), a
two-signal z-score trigger rule, tiered Telegram alerting with dedup and
quiet hours, and a failsafe that retries, guards stale data, and fails loudly.

`main.py` (Python 3.13, stdlib only, no network) writes the formula text to
`/output/entry.txt` — 588 characters of UTF-8, inside the 1–600 gate.

## Run

```sh
python3 main.py
```
