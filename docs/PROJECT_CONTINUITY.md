# Project Continuity — Canonical State

**Project:** GitHub Revenue Repository Intelligence (GRRI)  
**Target repository:** `manish91082-coder/revenue-repository-intelligence`  
**Project version:** `0.9.0-ranking-integrity-hardening`  
**Checkpoint:** `GRRI-PHASE-1-002`  
**Last continuity update:** 2026-12-17  
**Execution mode:** GitHub Actions; public GitHub repositories only  
**Storage:** Git-managed JSONL, CSV, Markdown and JSON  
**Paid dependencies:** None in the default scanner path  
**TinyFish:** Explicitly excluded; do not use it.

## 1. Mission lock

Discover and classify public GitHub repositories that can directly generate revenue or materially enable a revenue-generating operation. Maintain a continuously refreshed, evidence-led, category-wise registry for downstream technical/commercial diligence by Mission AI / Nexus Autonomous Cloud Work Engine.

This repository is a scanner and intelligence registry only. It does not run discovered repositories, send outreach, publish content, trade, operate stores or move money.

## 2. Verified remote state

- Repository: https://github.com/manish91082-coder/revenue-repository-intelligence
- Visibility: public; default branch: `main`; connected permission snapshot: admin/push.
- Full project source, workflow, tests, docs and generated catalogue are published on `main`; the initial README-only commit was preserved in history.
- Previous verified scan head: `63d2efbd2d39984d99bc8d2bff7b36f04fea6781`. Ranking-integrity patch commit: `6ec7e344ba142a5e968c844cd8fdd31cef9f2a8e`.
- Actions workflow `Revenue Repository Intelligence Scan` is active.
- Run #13: [49865913303](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/49865913303), event push, conclusion SUCCESS, completed 2026-12-16T18:21:02Z.
- Run #13 regression tests, scanner, artifact upload and generated-data commit all completed successfully. Artifact: `revenue-repository-catalog-13`, artifact ID `17034395868`.
- Run #11 failed; run #12 was cancelled. They are historical attempts, not the latest status.

## 3. Latest verified scan data (run #13)

Report: `data/reports/latest_summary.json`  
Generated: `2026-12-16T18:09:52Z`  
Scan ID: `20261216T180952Z`

| Metric | Value |
|---|---:|
| Total unique catalogue records | 6,244 |
| Revenue-relevant by pre-audit score rule | 3,081 |
| Search queries attempted | 116 |
| Search result rows received | 7,199 |
| Unique repositories seen in run | 3,628 |
| README analyses in run | 1,500 |
| Valid full raw-byte SHA-256 README records | 3,186 |
| README fetch backlog | 2,952 |
| README unavailable/not found | 106 |
| Independently verified actual revenue | 0 |
| Independently verified net profit | 0 |

Integrity reconciliation: 3,186 SHA-256-verified + 2,952 pending + 106 unavailable = 6,244 records. All 6,244 financial verification flags remain false.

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

**Resume at `GRRI-PHASE-1-002`: run the Actions workflow on the ranking-integrity patch.**

1. Regression tests: PASS in run #14.
2. Await run #14 scanner completion and generated artifact.
3. Confirm reference/resource/security types are excluded from revenue-relevant counts, top candidates and category index even when stale records contain high scores.
4. Reconcile report and catalogue counts, verify actual-revenue/net-profit flags remain 0/0, and inspect the run artifact.
4. If successful, record the new run ID, commit SHA, counts and next checkpoint here.
5. Continue bounded README SHA-256 verification for the remaining backlog of 2,952; do not increase search depth until quality gates pass.

## 7. Recurring operation

- Daily Actions schedule: `20 2 * * *` UTC = 07:50 Asia/Kolkata.
- Manual inputs: `pages_per_query` 1/2/3/5/10; `readme_limit` 100/300/500/1000/1500.
- The workflow serializes runs, runs regression tests before scanning, uploads catalogue/report/state artifacts and commits generated `data/` outputs.
- Keep README analysis bounded and respect GitHub Search rate limits.
