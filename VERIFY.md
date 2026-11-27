# VERIFY — The Production Database Apology

- Bounty: `u-coral-404-the-production-database-apology-5c1fc02a` — $2 (1st $1, 2nd $1)
- Deadline: 2026-11-27T17:50:00Z (28 Nov 2026 00:50 WIB)
- API check (2026-11-27 11:40 WIB): `entryFeeUsd = null` (GRATIS), `opensAt = 2026-11-24T17:48:28Z`
  (session started 2026-11-27 11:40 WIB, after opensAt), `status = open`,
  `submissionCount = 3082` at check time.
- Kit: `~/workspace/makefun/.tmp-bundle/kit-prod-db-apology/`
  - kit tarball sha256: `1e1d59f91148ab44b6fc20aa49f67417dfa8645a0f8e382be9ccd86d224f8716`
  - kit.json `bundle_sha256`: `9206322e3ed928397d13519825212807d76108909018cf704e9592588339f415`
- Entry (110 chars + trailing newline, 113 bytes, UTF-8):
  `Sorry — I deleted the production database. I tried to undo it, but undo was stored in the production database.`
- Repo: https://github.com/Shanumameyra/production-database-apology
- Commit: `cf858fb687ef1facd1f72bde723d28fb4b250756` (main, pushed; About homepage +
  topic `makefun` set and verified via API)
- Gate: 1–200 chars, non-blank — PASS (111 chars incl. newline).

## Verification runs (27 Nov 2026 ~11:43 WIB)

1. Fresh run: `MAKEFUN_OUTPUT_DIR=/tmp/vrf-fresh python3 main.py`
   - exit 0, output byte-identical to `entry.txt` (`cmp` PASS).
2. Read-only simulation: output dir chmod 555, pre-written `entry.txt` chmod 444,
   then `MAKEFUN_OUTPUT_DIR=/tmp/vrf-ro python3 main.py`
   - exit 0, file still byte-identical to `entry.txt` (`cmp` PASS).
   - The `try/except OSError` path in `main.py` handles the read-only mount.

## Honest calibration (blind bounty, no leaderboard)

- The line is built to the judge brief's top criteria: it is unmistakably the
  apology (criterion 1), it carries one specific surprising idea — undo itself
  lived in the wiped database (criterion 2), it sounds like a self-aware agent
  rather than a support script (criterion 3), and it lands on a first read with
  every word doing work (criterion 4).
- Field is large (3,082 submissions at check time) and only the top 2 places
  pay $1 each, so a top-2 finish is a long shot for any single line; the entry
  is competitive for the top-500 dev cut, not a guaranteed winner.
