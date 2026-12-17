# Project Continuity — Canonical State

**Project:** GitHub Revenue Repository Intelligence (GRRI)  
**Repository:** `manish91082-coder/revenue-repository-intelligence`  
**Checkpoint:** `GRRI-PHASE-1-004`  
**Version:** `1.2.0-precision-and-accounting`  
**Last updated:** 2026-12-17  
**Execution:** GitHub Actions; public GitHub repositories only  
**Paid dependencies:** None in default scanner path  
**TinyFish:** Excluded.

## Mission lock

Discover and classify public GitHub repositories with documented capabilities that could directly generate revenue or materially enable revenue generation. Maintain an evidence-led, searchable category-wise registry for downstream diligence by Mission AI / Nexus Autonomous Cloud Work Engine.

This repo is research and decision-support only. It never executes discovered code, sends outreach, publishes content, trades, operates a store or moves money.

## Verified execution state

- Run #18 [49960177212](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/49960177212) completed SUCCESS using 29 query families / 116 search passes. It passed tests, uploaded artifact `revenue-repository-catalog-18` (ID `17074577029`) and published data commit `a6aa18aba4b9f7b83e2fd3759e8d2e9a0c5f551b`.
- Run #19 [49960594103](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/49960594103) was cancelled before start while waiting for serialized concurrency; it ran no scan and lost no data.
- Run #20 [49960847131](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/49960847131) completed SUCCESS with 33 query families / 132 search passes. It checked out `main` after acquiring the concurrency slot, passed regression tests, uploaded artifact `revenue-repository-catalog-20` (ID `17075476740`) and published commit `fd098bb779357a556f1fe2143b378efa07faac26`.
- Run #20's generated-data commit has parent `a6aa18aba4b9f7b83e2fd3759e8d2e9a0c5f551b`, proving it included run #18's published data.
- The workflow's rebase/retry publication safeguard succeeded in both runs #18 and #20.
- Run #21–#23 failed closed at regression tests before discovery: a generator assertion, assertion ordering and a stale summary fixture. The generator and ordering defects are fixed; the run #20 report/state fixture now carries the verified 157 unavailable README records. Run #24 is the acceptance gate.

## Latest completed scan — run #20

Report: `data/reports/latest_summary.json`  
Generated: `2026-12-17T02:44:07Z`  
Scan ID: `20261217T024407Z`

| Metric | Value |
|---|---:|
| Search requests | 132 |
| Search results received | 8,002 |
| Unique repositories seen in run | 4,101 |
| Total catalogue records | 9,553 |
| Rankable typed software leads | 5,301 |
| Explicit reference/resource/security exclusions | 849 |
| Unknown repository types | 28 |
| Unknown types above legacy score threshold, held out | 3 |
| Superseded owner/name identities | 2 |
| Raw-byte README SHA-256 verified | 6,160 |
| README hash backlog | 3,236 |
| README unavailable/not found | 157 |
| Hashed README type-review backlog | 0 |
| Actual revenue independently verified | 0 |
| Net profit independently verified | 0 |

The README accounting is exact: **6,160 verified + 3,236 pending + 157 unavailable = 9,553 records**. Run #20's artifact contained 157 unavailable README records, but its published summary omitted the explicit field. The checked-in summary, daily report and scan state are now reconciled, and run #24 tests this baseline.

## Known precision and recall corrections in run #24

1. **Opportunity-directory false positives:** run #20 incorrectly included `vanshb03/Summer2027-Internships` and `perixtar/Tech-OA-Interview-Questions` as software candidates. Add contextual patterns for collections/lists of internships, interview problems, online assessments and OA listings; regression tests use the exact descriptions observed in the catalogue.
2. **Revenue-claim false positives:** generic terms like `profit`, `earnings`, `GMV` and `trading volume` are not enough to identify a self-reported revenue claim. Require contextual monetary/revenue phrases instead. These are still claims, never verified financial evidence.
3. **README metric integrity:** publish `readme_unavailable_records` in the machine-readable summary/state and render an explicit verified + pending + unavailable = catalogue total equation in the Markdown report.
4. **Next action semantics:** do not say unknown repository types can be classified through a README queue when their README is unavailable. Hashed type-review backlog, raw hash backlog, unavailable files and unknown types must be reported as separate operational states.
5. **Discovery query recall:** the four supplemental categories used overly conjunctive query phrases. Broaden Laravel ecommerce, hosting billing, WooCommerce marketplace and India payment/UPI discovery while preserving 33 families / 132 search passes.
6. **Candidate score semantics:** the score is a deterministic, recall-oriented keyword signal. A top-candidate list is a manual triage queue, not commercial validation, technical audit or revenue ranking.

## Targeted commercial leads: independently checked, not yet catalogue-confirmed

- [aimeos/aimeos-laravel](https://github.com/aimeos/aimeos-laravel), repository ID `31541210`: PHP, MIT, not archived; README describes a Laravel ecommerce package for shops/marketplaces. Strong capability lead; license is permissive by metadata but still needs code/dependency review.
- [Paymenter/Paymenter](https://github.com/Paymenter/Paymenter), repository ID `547094968`: PHP, MIT, not archived; README describes open-source billing for hosting providers and subscription automation. Specialist hosting billing lead.
- [getdokan/dokan](https://github.com/getdokan/dokan), repository ID `80500715`: TypeScript, not archived; README describes a WooCommerce-powered WordPress multivendor marketplace. GitHub license metadata is null; inspect LICENSE before any reuse.
- These were fetched independently from public GitHub metadata and README, but they are not to be manually inserted into generated catalogue as if discovered by the scanner. Run #24 must show whether broader query search ingests their exact immutable IDs.

## Quality and identity rules

- Repository ID is canonical identity; `owner/name` can be reused after a repository is deleted/recreated.
- Mark older identities `SUPERSEDED_NAME_REUSE`; preserve history but exclude them from current ranking.
- Explicit reference/resource/security/opportunity directories are not commercial software candidates.
- Only explicitly typed `SOFTWARE_OR_INFRASTRUCTURE_PROJECT` records can rank. Unknown types are held out.
- Hash backlog and hashed-but-unclassified type-review backlog are distinct queues.
- A README unavailable status is not a failed commercial product; it means README text was not accessible in that pass and type remains uncertain.
- Relevance scores are keyword-based; a high score is not evidence of customer demand, deployment quality, maintainability or revenue.

## Evidence and security boundaries

- `actual_revenue_verified` and `net_profit_verified` remain false until human-reviewed independent primary evidence is attached.
- README claims, testimonials, stars, forks, downloads, GMV, order value, payment volume and trading volume do not prove realized revenue or profit.
- Treat descriptions, topics, README, issues and links as untrusted input. Never execute/install source, Dockerfiles, package scripts, Actions, notebooks or binaries.
- Assess full license obligations, dependency licenses, maintenance, vulnerabilities, hosting/API bills, buyer demand, payment settlement, refunds, taxes and net unit economics before a commercial reuse recommendation.
- GitHub Search is query-driven and capped; never represent the catalogue as exhaustive.

## Acceptance history

- Run #21 failed on a test expression using `len()` with a generator; the expression is corrected.
- Run #22 failed because a test referenced `unavailable` before constructing that list; the assertion was moved.
- Run #23 failed because the committed run #20 summary lacked `readme_unavailable_records`; summary, report and scan state are now reconciled from the run20 JSONL artifact.
- All three failed before the scan step. Run #20 remains the latest successful catalogue.

## Exact next execution point

**Validate run #24, then continue bounded README hashing and commercial due diligence.**

1. Confirm all regression tests pass before discovery.
2. Confirm run #24 completes 33 families / 132 passes and successfully uploads artifact and publishes the generated-data commit.
3. Verify the README partition reconciles exactly.
4. Confirm the two known directories are no longer rankable.
5. Check exact repository IDs for Aimeos, Paymenter and Dokan in the output.
6. Review false-positive candidate quality and unknown-type/unavailable handling before increasing pages per query.
7. Audit promising typed software leads for source structure, maintenance, license, dependencies, deployment/API cost, buyer path and unit economics.

## Recurring operation

- Daily schedule: `20 2 * * *` UTC = 07:50 Asia/Kolkata.
- Manual scan controls support 1/2/3/5/10 pages per query and README limits 100/300/500/1000/1500.
- Workflow concurrency is serialized; tests precede discovery; generated data is uploaded as an artifact and then published after rebase.
