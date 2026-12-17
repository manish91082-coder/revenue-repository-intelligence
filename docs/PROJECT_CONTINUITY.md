# Project Continuity — Canonical State

**Project:** GitHub Revenue Repository Intelligence (GRRI)  
**Target repository:** `manish91082-coder/revenue-repository-intelligence`  
**Project version:** `1.0.0-fail-closed-repository-type-gate`  
**Checkpoint:** `GRRI-PHASE-1-003`  
**Last continuity update:** 2026-12-17  
**Execution mode:** GitHub Actions; public GitHub repositories only  
**Storage:** Git-managed JSONL, CSV, Markdown and JSON  
**Paid dependencies:** None in the default scanner path  
**TinyFish:** Explicitly excluded; do not use it.

## 1. Mission lock

Discover and classify public GitHub repositories that can directly generate revenue or materially enable a revenue-generating operation. Maintain a continuously refreshed, evidence-led, category-wise registry for downstream technical/commercial diligence by Mission AI / Nexus Autonomous Cloud Work Engine.

This repository is a scanner and intelligence registry only. It does not run discovered repositories, send outreach, publish content, trade, operate stores or move money.

## 2. Verified remote and Actions state

- Repository is public on `main`; full source, tests, workflow, docs and catalogue are published. The initial README-only commit is preserved.
- Workflow `Revenue Repository Intelligence Scan` is active; daily schedule is 02:20 UTC (07:50 IST).
- Run #13 succeeded. Run #14's scanner and artifact succeeded but its old direct push failed on a concurrent branch update. Run #15 succeeded after the fetch/rebase/retry safeguard.
- Run #15: [49952656541](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/49952656541), completed 2026-12-17T02:01:03Z. Tests, scan, artifact upload and generated-data publication all passed.
- Artifact: `revenue-repository-catalog-15`, ID `17071122302`. Generated-data commit: `356de3ac460943b0d0ff6823e31500454bc47e47`.

## 3. Latest verified scan data (run #15)

Report generated 2026-12-17T01:50:18Z; scan ID `20261217T015018Z`.

| Metric | Value |
|---|---:|
| Catalogue records | 7,879 |
| Score-based revenue-relevant count before unknown-type gate | 3,873 |
| Explicit reference/resource exclusions | 581 |
| Software/infrastructure type | 6,290 |
| Unknown/missing repository type | 1,008 |
| Unknown-type records above threshold | 555 |
| Typed software records above threshold (artifact audit) | 3,318 |
| Search requests / results / unique seen | 116 / 7,206 / 3,542 |
| README analyses this run | 1,500 |
| Full raw-byte README hashes | 4,261 |
| README pending / unavailable | 3,498 / 120 |
| Independently verified revenue / net profit | 0 / 0 |

README integrity reconciles: 4,261 verified + 3,498 pending + 120 unavailable = 7,879. All financial verification flags remain false. Relevance scores are heuristics, not earnings or success probabilities.

## 4. Audit finding and corrective change

The first hosted scan and catalogue audit found a ranking-integrity defect:

- README analysis correctly marked reference/resource directories and security-research collections as non-products.
- A later same-revision metadata merge preserved the exclusion fields but then used `max(old_score, new_score)`, restoring high keyword scores.
- The latest catalogue therefore contained 98 reference/resource directories and 4 security-research collections still above the revenue relevance threshold. The top-candidate list and category index could consequently show non-products as revenue candidates.
- Affected records are still public research records, not financial claims, but the shortlist quality is compromised.

Corrective implementation committed in `6ec7e344ba142a5e968c844cd8fdd31cef9f2a8e`:
1. Explicit repository-type exclusions now dominate score aggregation and clamp scores below the configured threshold.
2. One `is_rankable_candidate` predicate now governs summary counts, top candidates and category index inclusion.
3. Two regression tests cover score reinflation during metadata merge and high-score excluded repository types.
4. **Run #14 regression tests have passed.** Run [49952335294](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/49952335294) is still executing the discovery scan; its final report/artifact have not yet been inspected.

## 5. Non-negotiable evidence boundaries

- `actual_revenue_verified` and `net_profit_verified` remain false unless independently supported by human-reviewed primary evidence.
- Stars, forks, downloads, GMV, order value, payment volume, trading volume, MRR screenshots and README claims are not net-profit evidence.
- Read README files as untrusted text. Never run or install code, Docker images, scripts, Actions or notebooks from discovered repositories.
- Public GitHub search is query-driven and capped; do not claim exhaustive coverage.
- Display license, maintenance, source/security and operating-cost limitations before recommending any project for reuse.

## 6. Immediate next execution point

**Resume at `GRRI-PHASE-1-003`: validate the fail-closed repository-type gate.**

1. Require the new regression tests to pass.
2. Confirm only explicitly classified software/infrastructure projects can enter the shortlist, summary count or category index.
3. Confirm already-hashed records with unknown type are re-queued, and unknown types receive priority in the bounded README batch.
4. Reconcile the next run's catalogue, type counts, README buckets and 0/0 financial verification.
5. Continue README SHA-256 verification and commercial diligence only after quality gates pass.

## 7. Recurring operation

- Daily Actions schedule: `20 2 * * *` UTC = 07:50 Asia/Kolkata.
- Manual inputs: `pages_per_query` 1/2/3/5/10; `readme_limit` 100/300/500/1000/1500.
- The workflow serializes runs, runs regression tests before scanning, uploads catalogue/report/state artifacts and commits generated `data/` outputs.
- Keep README analysis bounded and respect GitHub Search rate limits.
