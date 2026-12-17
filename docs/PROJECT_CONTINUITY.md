# Project Continuity — Canonical State

**Project:** GitHub Revenue Repository Intelligence (GRRI)  
**Repository:** `manish91082-coder/revenue-repository-intelligence`  
**Checkpoint:** `GRRI-PHASE-1-005.3`  
**Version:** `1.3.3-run28-discovery-acceptance`  
**Last updated:** 2026-12-17  
**Execution:** GitHub Actions; public GitHub repositories only  
**Paid dependencies:** None in default scanner path  
**TinyFish:** Excluded.

## Mission lock

Discover and classify public GitHub repositories with documented capabilities that may directly generate revenue or materially enable revenue generation. Maintain a searchable, category-wise evidence registry for downstream diligence by Mission AI / Nexus Autonomous Cloud Work Engine.

GRRI is research and decision support only. It never executes discovered code, sends outreach, publishes content, trades, operates stores or moves money.

## Latest published catalogue

- Run #24: [49965253506](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/49965253506), SUCCESS.
- Artifact: `revenue-repository-catalog-24`, ID `17075903642`.
- Generated-data commit: `15dfafb244a9ed755e51bf8f5af1d46d6a096777`.
- 33 query families / 132 passes; 8,806 search results; 4,646 unique repositories in this run.
- 11,136 immutable repository IDs.
- README partition: 7,313 verified + 3,658 pending + 165 unavailable = 11,136.
- 28 repository types unknown; 943 explicit reference/resource/security/opportunity exclusions.
- Independently verified actual revenue / net profit: 0 / 0.

Run #24's historical score gate admitted 6,844 rows, including 53 `REVIEW_REQUIRED` records. Artifact recount found 863 rows with score 100. Those figures are historical baseline observations and are not accepted as a vetted commercial shortlist.

## Targeted lead status

- [aimeos/aimeos-laravel](https://github.com/aimeos/aimeos-laravel), ID `31541210`: MIT in actual LICENSE; README hash pending in run #24.
- [Paymenter/Paymenter](https://github.com/Paymenter/Paymenter), ID `547094968`: MIT in actual LICENSE; PHP 8.3+ and Laravel 13 in composer manifest; README hash pending.
- [getdokan/dokan](https://github.com/getdokan/dokan), ID `80500715`: GPLv2-or-later in plugin header and WordPress readme; GitHub license metadata null; README hash pending.

These IDs came through normal scanner discovery, not manual insertion.

## Run #25 regression failure

- Run #25: [49988215892](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/49988215892), FAILED before discovery.
- The workflow passed checkout and Python setup, then failed the regression suite (43 tests; 5 errors, 4 failures).
- Root cause: source call sites and tests referenced `CLASSIFICATION_VERSION` and `extract_readme_signal_text`, but the committed scanner did not contain the constant/helper or replacement classifier. The executed `is_rankable_candidate` was still the prior score-only gate, and plugin catalogue patterns were absent.
- The workflow's discovery step was skipped. Its always-run artifact contains only the existing data baseline; run #24 remains the latest successful scan.
- The corrected source is being committed as one verified blob and will be accepted only after run #26 passes tests.

## Corrected classifier contract

1. Full README continues to feed category tags and repository-type directory detection.
2. Only repository metadata plus a concise README overview/features extract may drive score, relevance, business-model candidates and revenue claims.
3. The overview extractor removes Markdown tables, code blocks and image-only/badge lines to reduce incidental table noise.
4. `REVIEW_REQUIRED` is categorically ineligible for candidate ranking, regardless of historical score.
5. Official plugin catalogues and new-grad/remote-job collections are explicitly filtered as reference/opportunity directories.
6. `CLASSIFICATION_VERSION = 2.0-overview-scoped` causes all old hashed classifications to be refreshed. Raw hash backlog remains a separate queue.
7. Backlog priority: unknown repository types first, then candidate-eligible records before review-only records.

## Baseline queues before run #26

| Queue | Count |
|---|---:|
| Raw README hash pending | 3,658 |
| Hash-verified records needing classification refresh | 7,313 |
| Hash-verified unknown-type review | 0 |
| README unavailable | 165 |
| Combined README/type/classification queue | 10,971 |

## Exact next execution point

**Run #28: tests passed; verify 33-family scan, artifact and publication.**

1. Confirm the committed scanner has the version constant, overview helper, scoped classifier and hard REVIEW_REQUIRED gate.
2. Confirm run #28's completed test pass and discovery/publishing result.
3. Confirm run #26 completes 132 search requests and publishes the artifact/data commit.
4. Verify plugin and job-list exclusions and that AWS SDK Ruby is no longer classed as direct monetization solely because of service-table rows.
5. Confirm Aimeos, Paymenter and Dokan README records are raw-byte hashed and overview-scored.
6. Track classification refresh and raw hash backlog separately.

## Evidence and security rules

- Stars, forks, downloads, README claims, testimonials, GMV, payment volume and trading volume are not proof of realized revenue or net profit.
- `actual_revenue_verified` and `net_profit_verified` remain false until human-reviewed independent primary evidence exists.
- Never execute or install code, Dockerfiles, package scripts, Actions, notebooks or binaries from discovered repositories.
- Assess full licence and transitive dependency obligations, maintenance, security, hosting/API costs, buyer demand, settlement, refunds, tax and net unit economics before recommending reuse.
- GitHub Search is query-driven and capped; never claim exhaustiveness.

## Recurring operation

- Daily schedule: `20 2 * * *` UTC = 07:50 Asia/Kolkata.
- Manual controls: 1/2/3/5/10 pages per query; README limit 100/300/500/1000/1500.
- Serialized concurrency, latest-main checkout, tests-before-scan, artifact upload and rebase-safe publication remain mandatory.


## Run #27 and #28 acceptance

- Run #27: [49989076785](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/49989076785) failed before discovery because the exact table-noise assertion in the AWS SDK test remained unchanged; a prior replacement altered a similar earlier assertion instead.
- The specific method is now fixed. It asserts the retained SaaS tag and confirms that the table-only payment category is absent.
- Run #28: [49989234488](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/49989234488) checked out the latest commit and passed all 43 regression tests. The discovery step is currently in progress. No new artifact has appeared yet, so run #24 remains the latest successful dataset.

## Run #26 test correction

- Run #26: [49988716272](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/49988716272) failed at regression tests before discovery.
- Failure 1: the overview-scoped test correctly omitted a table-only payment-services row, but the assertion still expected a payment category; now it asserts that the retained SaaS overview tag survives.
- Failure 2: the type-requeue test switched repository type to a known value but did not set `classification_version`; updated to mark the simulated reclassification complete.
- No catalogue refresh occurred. Run #24 remains the latest successful scan.


## Current run #28 status

- Run ID: `49989234488`; source/test commit: `d3fc3a68f8557bdb6c491a803a9497e316920fdd`.
- Checkout latest main: PASS.
- Python setup: PASS.
- Regression tests: PASS, 43/43.
- Discovery: IN PROGRESS.
- Artifact upload and generated-data publication: PENDING.
- Last known published scan remains run #24 until run #28 finishes successfully.
