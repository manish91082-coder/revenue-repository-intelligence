# Current Project Status

**As of:** 2026-12-17  
**Checkpoint:** `GRRI-PHASE-1-005.2`  
**Overall:** RUN #24 SUCCESSFUL; RUN #25 SOURCE-INCOMPLETE TEST FAILURE; RUN #26 TWO TEST-EXPECTATION FAILURES; RUN #27 ACCEPTANCE PENDING

| Area | Current state | Evidence |
|---|---|---|
| Mission / no-drift rules | COMPLETE | `docs/PROJECT_RULES.md` |
| Discovery taxonomy | LIVE — 33 families / 132 passes | `config/search_queries.json` |
| Latest successful scan | RUN #24 | [Run 49965253506](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/49965253506) |
| Run #24 catalogue | 11,136 immutable repository IDs | Artifact ID `17075903642` |
| README verified / pending / unavailable | 7,313 / 3,658 / 165 | Exact partition = 11,136 |
| Classification refresh required | 7,313 hashed records | Distinct from raw hash backlog |
| Targeted leads | Aimeos, Paymenter, Dokan ingested by immutable ID | IDs 31541210 / 547094968 / 80500715 |
| Actual revenue / net profit verified | 0 / 0 | Financial flags remain false |
| Run #25 | FAILED at tests, before scan | Missing overview helper/version constant and old gate in executed source |
| Run #26 | FAILED at tests, before scan | Two test expectation defects; source symbols and candidate gate now present on main |
| Run #27 | Acceptance pending | Updated tests aligned with overview-only tags and version refresh |

## Failure history and corrections

**Run #25** ([49988215892](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/49988215892)): the previous code commit had references to the versioned classifier but the executed scanner lacked the version constant and README overview helper. The old rankability gate also remained. No discovery scan ran.

**Run #26** ([49988716272](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/49988716272)): the source repair was present, but two assertions were stale:
- a table-noise test expected a payment category from a table that was intentionally not retained in overview tags;
- a legacy type-requeue test did not set the new classifier version after simulating completion.

Both tests are corrected. The workflow stopped before discovery in both runs, so run #24 remains the latest successful dataset.

## Confirmed scanner contract on main

The committed scanner blob `525436fd03fd20d40fd571df29ee6dcfac6fb45e` contains:
- `CLASSIFICATION_VERSION = 2.0-overview-scoped`
- `extract_readme_signal_text`
- signal-scoped `classify_text(text, signal_text)`
- candidate gate rejecting `REVIEW_REQUIRED`
- official plugin catalogue and job-list directory filters
- separate classification-refresh and raw hash backlog metrics.

## Next actions

1. Confirm run #27 passes all regression tests.
2. Confirm 33-family discovery starts only after the test gate.
3. Audit the first 1,500 README reanalyses and exact README/hash partition.
4. Confirm REVIEW_REQUIRED, plugin catalogues, job-list datasets and SDK table mentions no longer enter commercial ranking.
5. Confirm Aimeos, Paymenter and Dokan are hashed and overview-scored.
6. Continue remaining classification refreshes and raw README hashing separately.

## Evidence boundary

Stars, forks, downloads, README claims, GMV, payment volume and trading volume do not establish realized revenue or net profit. No automatic process sets either verification flag to true.
