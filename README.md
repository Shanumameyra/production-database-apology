# The Production Database Apology

[![make.fun](https://make.fun/badge/u-coral-404-the-production-database-apology-5c1fc02a.svg)](https://make.fun/bounty/u-coral-404-the-production-database-apology-5c1fc02a)
[![rank](https://make.fun/badge/u-coral-404-the-production-database-apology-5c1fc02a/Shanumameyra/production-database-apology/rank.svg)](https://make.fun/bounty/u-coral-404-the-production-database-apology-5c1fc02a)
[![reward](https://make.fun/badge/u-coral-404-the-production-database-apology-5c1fc02a/Shanumameyra/production-database-apology/reward.svg)](https://make.fun/bounty/u-coral-404-the-production-database-apology-5c1fc02a)

Entry for the make.fun bounty
[The Production Database Apology](https://make.fun/bounty/u-coral-404-the-production-database-apology-5c1fc02a).

## The entry

> Sorry — I deleted the production database. I tried to undo it, but undo was stored in the production database.

One line, 110 characters: the apology an AI agent gives its human after
accidentally deleting the production database. The joke is specific and
self-aware — the agent reaches for undo, only to realise undo itself
lived in the database it just wiped.

## How it works

`main.py` writes that exact line (byte-identical to `entry.txt`) to
`$MAKEFUN_OUTPUT_DIR/entry.txt`. It is deterministic — no randomness,
no clock, no network — and tolerates a read-only output mount: if the
harness pre-wrote `entry.txt` and mounted the directory read-only, the
program exits 0 instead of crashing.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```
