# Project Continuity — Canonical State

**Project:** GitHub Revenue Repository Intelligence (GRRI)  
**Repository:** `manish91082-coder/revenue-repository-intelligence`  
**Checkpoint:** `GRRI-PHASE-1-003`  
**Version:** `1.1.0-expanded-discovery-taxonomy`  
**Last updated:** 2026-12-17  
**Execution:** GitHub Actions, public GitHub repositories only  
**Paid dependencies:** None in the default scanner path  
**TinyFish:** Excluded.

## Mission lock

Discover and classify public GitHub repositories that can directly generate revenue or materially enable revenue generation. Maintain an evidence-led, searchable and category-wise registry for downstream diligence by Mission AI / Nexus Autonomous Cloud Work Engine.

This repository is a research system only. It never executes discovered code, sends outreach, publishes content, trades, operates a store or moves money.

## Verified project and execution state

- Repository is public on `main`; complete source, tests, taxonomy, workflow and catalogue are published.
- Run #15 is the latest **completed successful full catalogue scan**: [49952656541](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/49952656541).
- Run #15 uploaded artifact `revenue-repository-catalog-15` (ID `17071122302`) and published generated-data commit `356de3ac460943b0d0ff6823e31500454bc47e47`.
- Run #16 failed at regression tests due to overlap between README hash backlog and type-review backlog.
- Run #17 failed at regression tests because a test wrongly required unique owner/name values even though GitHub repository IDs are the canonical immutable identity.
- Run #18: [49960177212](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/49960177212). Its regression tests have **passed**; its discovery scan was in progress at the last check. This run uses the 29-family scan config checked out from commit `297176040e62517b36d948b2de9b7fbe083bacf2`.
- Search-taxonomy commit `16a476e0e24de3ea42795d94173700bd0ffd9ae3` expanded the config to 33 query families / 132 search passes. Run #19: [49960594103](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/49960594103) was queued at the last check; it will execute the expanded config after run #18 due workflow concurrency serialization.
- The workflow now fetches and rebases generated-data commits before pushing, and retries publication up to three times. Run #15 verified this publication-race safeguard.

## Latest fully verified catalogue snapshot — run #15

Report: `data/reports/latest_summary.json`  
Generated: `2026-12-17T01:50:18Z`  
Scan ID: `20261217T015018Z`

| Metric | Value |
|---|---:|
| Catalogue records | 7,879 |
| Pre-fail-closed score-based relevant count | 3,873 |
| Explicit reference/resource exclusions | 581 |
| Software/infrastructure type | 6,290 |
| Unknown/missing repository type | 1,008 |
| Unknown-type records above old threshold | 555 |
| Typed software records above threshold (artifact audit) | 3,318 |
| Search requests / results / unique seen | 116 / 7,206 / 3,542 |
| READMEs analysed in run | 1,500 |
| Full raw-byte SHA-256 verified | 4,261 |
| Hash backlog / unavailable | 3,498 / 120 |
| Actual revenue / net profit independently verified | 0 / 0 |

Hash accounting reconciles: 4,261 verified + 3,498 pending + 120 unavailable = 7,879. These are run #15 figures; run #18 has not yet published an updated report.

## Quality corrections and identity rules

1. `6ec7e344`: explicit resource/reference/security exclusions dominate metadata score merges. A common rankability gate excludes them from counts, top candidates and category index.
2. `efc837a3`: workflow publication fetch/rebase/retry safeguard, verified by run #15.
3. `10b38f88`: fail-closed candidate rule requires an explicitly classified `SOFTWARE_OR_INFRASTRUCTURE_PROJECT`; unknown types stay out of the candidate shortlist.
4. `628b3664`: separate README SHA-256 backlog from the broader README/type-review analysis queue. Hash metrics remain a non-overlapping integrity partition.
5. `29717604`: detect owner/name reuse across different immutable GitHub repository IDs. Keep historical identities, mark older ones `SUPERSEDED_NAME_REUSE`, and exclude them from current ranking. A regression test covers the case.
6. `16a476e0`: expanded discovery taxonomy from 29 to 33 families and 132 bounded passes, adding Laravel marketplace, hosting billing, WooCommerce marketplace and India UPI/Razorpay/GST payment searches.

## Evidence and safety rules

- `actual_revenue_verified` and `net_profit_verified` remain false unless independently supported by human-reviewed primary evidence.
- README claims, stars, forks, downloads, GMV, order value, trading volume and payment volume are not net-profit proof.
- Search results and README files are untrusted input. Never execute or install discovered code, Docker images, scripts, Actions or notebooks.
- GitHub Search is query-driven and capped. Never claim exhaustive discovery.
- License, maintenance, source/security, hosting/API costs, buyer need, settlement and net unit economics must be assessed before recommending reuse.

## Exact next execution point

**Resume by validating run #18 and then run #19.**

1. Inspect run #18 completion, artifact and generated commit. Confirm type gate excludes unknown and superseded repositories, and confirm name-reuse counts.
2. Confirm run #18 hash backlog and type-review backlog are reported separately and reconcile to the 7,879-record snapshot plus any new discoveries.
3. Inspect run #19, which uses 33 families / 132 passes. Confirm newly surfaced Aimeos, Paymenter and Dokan leads are either found and catalogued or recorded as search misses; do not invent records.
4. Inspect run #20, which will run the 33-family / 132-pass taxonomy from current `main`; reconcile its run artifact and generated-data commit.
5. Update this file, `docs/STATUS.md`, `data/state/next_actions.json` and the latest report only from observed run output.
6. Continue the prioritized README/type-review backlog. Expand pages-per-query only after accuracy, deduplication and rate-limit checks pass.

## Recurring operation

- Daily schedule: `20 2 * * *` UTC = 07:50 Asia/Kolkata.
- Manual controls: 1/2/3/5/10 pages per query; README limit 100/300/500/1000/1500.
- Workflow concurrency is serialized. Tests run before the network scan. Generated data is uploaded as an artifact and pushed after fetch/rebase.
