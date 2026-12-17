# Current Project Status

**As of:** 2026-12-17  
**Checkpoint:** `GRRI-PHASE-1-005.1`  
**Overall:** RUN #24 SUCCESSFUL; RUN #25 FAILED CLOSED AT REGRESSION TESTS; SOURCE RECONSTRUCTED; RUN #26 ACCEPTANCE PENDING

| Area | Current state | Evidence |
|---|---|---|
| Mission / no-drift rules | COMPLETE | `docs/PROJECT_RULES.md` |
| Discovery taxonomy | LIVE — 33 families / 132 passes | `config/search_queries.json` |
| Latest successful scan | RUN #24 | [Run 49965253506](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/49965253506) |
| Run #24 artifact | ID `17075903642` | `revenue-repository-catalog-24` |
| Latest successful catalogue | 11,136 immutable repository IDs | Run #24 artifact |
| README verified / hash pending / unavailable | 7,313 / 3,658 / 165 | Exact partition = 11,136 |
| Classification refresh required | 7,313 hashed records | Old scores require overview-scoped recalculation |
| Targeted repositories ingested | Aimeos, Paymenter, Dokan | IDs 31541210, 547094968, 80500715 |
| Actual revenue / net profit independently verified | 0 / 0 | Financial flags remain false |
| Run #25 | FAILED at regression tests before discovery | [Run 49988215892](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/49988215892) |
| Run #25 failure | Missing version constant/helper, old ranking gate still executed, plugin directory test failed | 43 tests: 5 errors / 4 failures |
| Run #26 | Acceptance pending | Corrected scanner source and regression tests to be committed |

## Run #24 audit

The 11,136-record catalogue has a complete README partition:

- 7,313 verified full raw-byte SHA-256
- 3,658 pending hashes
- 165 unavailable files

The targeted repository IDs are present. Aimeos and Paymenter have MIT LICENSE files; Dokan's plugin header and WordPress readme specify GPLv2-or-later, although GitHub license metadata is null. Their README hashes remained pending at run #24.

Run #24's old relevance logic admitted 53 `REVIEW_REQUIRED` rows into the 6,844 score-qualified pool and produced 863 score-100 rows. The artifact also exposed false positives from job lists, plugin catalogues and full-README tables.

## Run #25 failure and correction

Run #25 did not start discovery and did not publish a new catalogue. Its regression gate identified that the prior code commit had call sites and tests for the overview extractor and classifier version, but the corresponding constant/helper and replacement classifier implementation were not present in the committed scanner. It also exposed the stale candidate gate and missing plugin catalogue filter.

The corrected scanner source is now reconstructed in a single validated source blob. It contains the version constant, README overview extractor, scoped classifier, explicit REVIEW_REQUIRED exclusion, and job/plugin directory filters. The next run must pass tests before discovery.

## Queue baseline for the corrected classifier

| Queue | Records |
|---|---:|
| Raw README hash pending | 3,658 |
| Hashed README classification refresh | 7,313 |
| Hashed README type review | 0 |
| README unavailable | 165 |
| Combined analysis queue | 10,971 |

The 7,313 refresh records already have complete README hashes. They need score/relevance recalculation, not hash recovery.

## Immediate next actions

1. Commit the corrected scanner and checkpoint files.
2. Verify run #26 passes all tests and checks out latest main.
3. Inspect the 1,500-record reanalysis batch and output artifact.
4. Confirm REVIEW_REQUIRED and plugin/job directories are held out.
5. Confirm Aimeos, Paymenter and Dokan get full raw-byte README hashes.
6. Compare score distribution and the 863 old score-100 records after refresh.

## Evidence boundary

Stars, forks, downloads, README claims, GMV, payment volume and trading volume do not prove realized revenue or net profit. No financial verification flag is ever automatically promoted.
