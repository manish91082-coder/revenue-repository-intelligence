# Current Project Status

**As of:** 2026-12-17  
**Checkpoint:** `GRRI-PHASE-1-006.1`  
**Overall:** RUN #28 LATEST SUCCESSFUL SCAN; RUN #29 FAILED CLOSED AT TWO TEST ASSERTIONS; RUN #30 ACCEPTANCE FIX PENDING

| Area | Current state | Evidence |
|---|---|---|
| Discovery taxonomy | LIVE — 33 families / 132 passes | `config/search_queries.json` |
| Latest successful scan | RUN #28 | [Run 49989234488](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/49989234488) |
| Run #28 artifact | SUCCESS | ID `17085704677` |
| Catalogue | 12,635 immutable IDs | Run #28 JSONL |
| README verified / pending / unavailable | 6,668 / 5,801 / 166 | Reconciles to 12,635 |
| v2.1 target classification refresh | 6,668 | All hashed v2.0 READMEs need v2.1 refresh |
| v2.1 current classified READMEs | 0 | Target version not yet run |
| Metadata candidate leads held pending README verification | 6,134 | Historical v2.0 score-qualified lead pool |
| Target leads discovered | Aimeos, Paymenter, Dokan | IDs 31541210 / 547094968 / 80500715 |
| Verified actual revenue / net profit | 0 / 0 | Financial flags remain false |
| Run #29 | FAILED at regression tests before discovery | [Run 49995154840](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/49995154840) |

## Run #29 failure details

- The repository-name-reuse regression fixture marked its new identity as rankable without supplying a raw-byte README SHA-256 and current classifier version.
- The historical run #28 summary still carried the v2.0 classification-refresh count (5,172), while the v2.1 target requires all 6,668 hashed records to be refreshed.
- Both failures occurred before discovery; no scan ran and no catalogue data was overwritten.
- The test fixture and summary baseline have been reconciled for the v2.1 gate.

## v2.1 candidate admission contract

The candidate shortlist requires software type, non-superseded identity, positive non-review relevance, minimum score, fetched README, valid full raw-byte SHA-256, current classifier version `2.1-badge-and-readme-integrity-gated`, and matching `pushed_at` / `analyzed_pushed_at` when available.

Metadata-qualified leads remain in the registry and in a separate verification queue. Sponsor-only image badges are not revenue signals; substantive funding prose remains eligible. Category pages use `revenue_signal_categories` only.

## Queue baseline

- Raw README hash pending: 5,801
- v2.1 classification refresh: 6,668
- Current v2.1 classified READMEs: 0
- README unavailable: 166
- Catalogue total: 12,635
- Metadata-qualified leads awaiting README/current-version verification: 6,134

README partition: 6,668 verified + 5,801 pending + 166 unavailable = 12,635.

The current category index is explicitly marked as a historical v2.0 snapshot until run #30 publishes v2.1 outputs.

## Immediate next actions

1. Run #30 regression tests and 33-family / 132-pass scan.
2. Verify name-reuse fixture, current-version admission gate and Sponsor-badge tests.
3. Inspect artifact and check shortlist rows all carry current classifier version and valid README hashes.
4. Confirm Aimeos, Paymenter and Dokan progress through README hashing.
5. Continue the separate raw-hash and classification-refresh queues.

## Evidence boundary

Scores are discovery signals, not earnings predictions. Stars, forks, downloads, README claims, GMV, payment volume and trading volume do not prove revenue or profit. Discovered code is never executed.
