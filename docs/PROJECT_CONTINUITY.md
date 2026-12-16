# Project Continuity — Canonical State

**Project:** GitHub Revenue Repository Intelligence (GRRI)  
**Target repository:** `manish91082-coder/revenue-repository-intelligence`  
**Project version:** `0.8.0-public-repository-created`  
**Checkpoint:** `GRRI-BOOTSTRAP-003`  
**Last continuity update:** 2026-12-16  
**Mission owner:** `manish91082-coder`  
**Execution mode:** GitHub Actions, public GitHub repositories only  
**Primary language:** Python 3.12  
**Default storage:** Git-managed JSONL, CSV, Markdown and JSON  
**External paid dependencies:** None in the default scanner path  
**TinyFish dependency:** None; do not use TinyFish for this project.

## 1. Mission lock

Discover and classify public GitHub repositories that can directly generate revenue or materially enable a revenue-generating operation. Maintain a continuously refreshed, category-wise catalogue with repository metadata, README evidence, licensing, maintenance signals, economic pathways and explicit verification boundaries.

The registry is a research/intelligence system only. It does not operate businesses, send outreach, publish content, trade, or move money. It must not claim a repository or its users earned money unless independent evidence is recorded.

## 2. Verified remote facts

- The connected GitHub identity is `manish91082-coder`.
- Target repository exists: `https://github.com/manish91082-coder/revenue-repository-intelligence`.
- Repository visibility is `public`; default branch is `main`.
- Connected GitHub permission snapshot: admin/maintain/pull/push/triage all true.
- Initial commit: `05b5eb3063ac0b3395f266d5d1b87d7fd906dc1a` (`Initial commit`, 2026-12-16T15:05:25Z).
- Initial commit tree contained only `README.md`. The current Actions run list returned `total_count=0`.
- Do not modify any other project repository to work around a GRRI publication issue.
- TinyFish is explicitly excluded.

## 3. Verified local package and research

- The complete project bootstrap package is `revenue-repository-intelligence-bootstrap.zip` / `.tar.gz`; it contains the scanner, 29 search families, workflow, tests, documentation, catalogue, reports, state, seed and checksum manifest.
- Current canonical research catalogue: 41 unique public repositories; 38 meet the current rule-score threshold. This is a curated sample, not exhaustive GitHub coverage.
- 58 connector-assisted search queries were used to find candidates; GitHub metadata and default-branch README/README.rst content were reviewed for 41 selected repositories.
- All 41 records remain `actual_revenue_verified=false` and `net_profit_verified=false`.
- Hummingbot's published trading-volume statement is not revenue/profit proof.
- 41 connector README reviews exist; 0 imported records yet have scanner-obtained raw-byte SHA-256; first hosted scan backlog is 41.
- Scanner hashes the complete raw README response stream and analyses only a bounded decoded prefix. A README counts as scanner-verified only with a complete 64-character SHA-256 and an analysed revision that matches repository `pushed_at`.
- Local tests: 20/20 pass. Python compilation, workflow YAML, JSON configs, Bash syntax and archive integrity checks passed in the last local validation.
- Last local dry run: `20261216T135034Z`, `DRY_RUN`, zero network requests; this validated output generation only, not live discovery.

## 4. Current completion state

| Work item | State |
|---|---|
| Mission and no-drift rules | COMPLETE |
| 26-category taxonomy | COMPLETE v1.1 |
| Verification/evidence policy | COMPLETE v1.0 |
| Python scanner and README safety boundary | IMPLEMENTED; locally tested |
| JSONL/CSV/category/report/state exports | IMPLEMENTED |
| GitHub Actions daily + manual workflow | PREPARED in local package; not yet hosted |
| Public target repository | COMPLETE; public, `main`, admin/push verified |
| Existing target remote initial commit | VERIFIED; README-only starter commit SHA recorded above |
| Full project tree pushed to GitHub | PENDING FIRST PUBLICATION |
| First hosted scan | NOT RUN; Actions reports zero runs |
| 41 imported README raw-byte hashes | PENDING FIRST HOSTED FETCH |
| Actual revenue/net profit verified | 0 / 0 |
| Local candidate research catalogue | COMPLETE SAMPLE: 41 unique records |

## 5. Exact next execution point

**Resume from `GRRI-BOOTSTRAP-003`: publish the complete project tree as a fast-forward child of the existing `main` commit.**

1. Confirm the exact target is public and its `main` tree contains only the starter `README.md`.
2. Publish the full directory and populated initial catalogue without force-pushing or resetting the initial commit.
3. Verify the remote file tree, final commit SHA and the presence of `.github/workflows/revenue-repository-scan.yml`.
4. Dispatch the first scan with `pages_per_query=1`, `readme_limit=500` (or let the workflow's push trigger start it).
5. Inspect GitHub Actions logs, run ID, artifacts and generated `data/` commit.
6. Confirm the 41 imported repositories are re-fetched; raw-byte README SHA-256 values should be complete 64-character hex digests and match the inspected pushed revision.
7. Audit false positives, deduplication, rate limits, query coverage, failures and new categories before increasing scan depth.

## 6. Recurring discovery operation

- Daily scheduled workflow: `02:20 UTC` = `07:50 Asia/Kolkata`.
- Manual depth controls: 1, 2, 3, 5 or 10 pages per query; README limits of 100, 300, 500, 1000 or 1500.
- Search is query-driven and bounded by GitHub Search API limits. It is not an exhaustive crawl of every public repository.
- Each run updates JSONL, CSV, category Markdown, dated report, latest summary and checkpoint state, then commits `data/` if changed.
- Scanner never executes discovered repository code and never performs revenue actions.

## 7. State update rules

- Update this file after each actual publication/Actions run, including UTC timestamp, commit SHA, run ID/URL, counts and errors.
- Never record `SUCCESS` unless the relevant result was observed and outputs inspected.
- Keep capability claims, self-reported revenue claims, transaction evidence and independently verified net profit separate.

## 8. Canonical files

- `README.md`: mission, architecture and operating status.
- `docs/PROJECT_CONTINUITY.md`: this resume checkpoint.
- `docs/STATUS.md`: current completion state.
- `docs/PROJECT_RULES.md`: no-drift and safety constraints.
- `docs/PROJECT_MEMORY.md`: durable architecture decisions.
- `docs/ACCESS_BLOCKER.md`: publication/run gate and recovery.
- `docs/INITIAL_DISCOVERY_EVIDENCE.md`: connector-assisted 41-record evidence snapshot.
- `docs/ECONOMIC_PATHWAY_ASSESSMENT.md`: buyer, payment, delivery, cost and verification gates.
- `data/catalog/repositories.jsonl`: canonical record store.
- `data/catalog/repositories.csv`: spreadsheet export.
- `data/catalog/CATALOG_BY_CATEGORY.md`: category index.
- `src/scanner.py`: public GitHub scanner/classifier/exporter.
- `config/search_queries.json`: search families.
- `config/settings.json`: bounded scan settings.
- `.github/workflows/revenue-repository-scan.yml`: daily/manual Actions scan.
- `tests/`: local regression suite.
