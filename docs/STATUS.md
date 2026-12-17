# Current Project Status

**As of:** 2026-12-17  
**Checkpoint:** `GRRI-PHASE-1-005.3`  
**Overall:** RUN #24 LATEST SUCCESSFUL CATALOGUE; RUNS #25–#27 FAILED CLOSED AT TESTS; RUN #28 TESTS PASSED AND DISCOVERY IS RUNNING

| Area | Current state | Evidence |
|---|---|---|
| Mission / no-drift rules | COMPLETE | `docs/PROJECT_RULES.md` |
| Discovery taxonomy | LIVE — 33 families / 132 passes | `config/search_queries.json` |
| Latest successful scan | RUN #24 | [Run 49965253506](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/49965253506) |
| Run #24 catalogue | 11,136 immutable repository IDs | Artifact ID `17075903642` |
| README verified / pending / unavailable | 7,313 / 3,658 / 165 | Exact partition = 11,136 |
| Classification refresh required | 7,313 hash-verified records | Separate from raw hash backlog |
| Targeted leads ingested | Aimeos, Paymenter, Dokan | IDs 31541210 / 547094968 / 80500715 |
| Actual revenue / net profit verified | 0 / 0 | Financial flags remain false |
| Run #25 | FAILED at regression tests before scan | Missing helper/version constant and prior candidate gate in executed source |
| Run #26 | FAILED before scan | Two stale test expectations |
| Run #27 | FAILED before scan | One remaining table-noise assertion was still unchanged in committed test file |
| Run #28 | TESTS PASS; DISCOVERY IN PROGRESS | [Run 49989234488](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/49989234488); 43 regression tests passed |

## Last successful catalogue baseline

Run #24 remains the latest successful published dataset:

- 11,136 unique immutable repository IDs
- README SHA-256 verified: 7,313
- README hash pending: 3,658
- README unavailable: 165
- README partition: 7,313 + 3,658 + 165 = 11,136
- Old score-qualified pool: 6,844, including 53 REVIEW_REQUIRED
- Old score-100 rows: 863
- Verified actual revenue / net profit: 0 / 0

The 6,844 historical candidate count is not a validated shortlist.

## Precision correction now being tested

The committed source contains:
- `CLASSIFICATION_VERSION = 2.0-overview-scoped`
- README overview extractor that skips tables, code fences and image-only rows
- Relevance scoring from metadata plus concise overview, not incidental full-README table contents
- Hard exclusion of `REVIEW_REQUIRED`
- Filters for official plugin catalogues and job-list collections
- Versioned reanalysis of old hashed READMEs
- Separate counters for classification refresh and raw hash backlog

Run #28 passed all 43 tests. It has started discovery and README processing. It has not yet produced an artifact or generated-data commit, so its new catalogue metrics are not available yet.

## Immediate next actions

1. Verify run #28 finishes all 132 search requests and publishes artifact plus generated-data commit.
2. Audit refreshed scores, REVIEW_REQUIRED exclusion, plugin/job directories and the AWS SDK table-noise case.
3. Reconcile the README partition and classification-refresh backlog.
4. Confirm Aimeos, Paymenter and Dokan README hashes.
5. Continue remaining classification refreshes and raw README hashing as separate queues.

## Evidence boundary

Stars, forks, downloads, README claims, GMV, payment volume and trading volume do not establish realized revenue or net profit. Neither financial verification flag is ever automatically promoted.
