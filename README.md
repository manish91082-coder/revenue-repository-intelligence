# GitHub Revenue Repository Intelligence (GRRI)

**Automated discovery, classification and evidence-led cataloguing of public GitHub repositories that can generate revenue or materially enable revenue generation.**

Repository owner target: `manish91082-coder`  
Project slug: `revenue-repository-intelligence`  
Project status: **LIVE. Run #35 succeeded on classifier v2.3: 17,804 catalogue records, 5,819 raw-byte README hashes, 2,942 current-v2.3 README classifications and 2,754 exact README-verified relevance candidates. All 128 deterministic shards, manifest aggregate and gzip export were independently verified; all 16,913 Run #34 repository IDs are preserved and 891 new IDs were added. Run #35 regression-test step passed; main CI Run #4 passed 62/62 tests. The ecosystem integration registry contains 30 records (26 software/component or integration-reference rows, including 2 reference-only Paymenter India gateway adapters; 1 workflow-template asset and 3 API-profile exclusions).**
Current checkpoint: `GRRI-PHASE-2-004`  
Last updated: 2026-12-17

> This project discovers public repositories and evaluates their documented capabilities. It does **not** claim that a repository or its users have earned money merely because code can create content, find leads, trade, accept payments, or automate a business. Revenue claims must be separately evidenced and classified.

**Run #35 storage gate:** the first hosted sharded generation is verified (128/128 shards, manifest aggregate and gzip checksums pass, all 16,913 Run #34 IDs preserved, 891 new IDs and none lost). Run #36 remains the second-success stability gate. See [Run #35 migration audit](docs/RUN35_SHARDED_MIGRATION_AUDIT.md).

## 1. Mission

Build a continuously updated, searchable, category-wise intelligence registry of public GitHub repositories that:

1. directly collect or facilitate money (commerce, billing, subscriptions, checkout, donations, affiliate commissions, marketplaces, creator memberships, etc.);
2. acquire customers or demand (lead generation, sales outreach, CRM, marketing, content distribution, audience growth);
3. deliver products or fulfil orders (e-commerce operations, supplier routing, print-on-demand, digital delivery, logistics);
4. provide revenue-enabling infrastructure (AI agents, workflow automation, API monetisation, data services, developer tools, hosting);
5. execute financial activity (algorithmic trading, market making, arbitrage, DeFi), with risk and realised-profit evidence clearly distinguished.

The long-term objective is to identify reusable, maintained, legally usable and technically credible components for an autonomous revenue system such as Mission AI / Nexus Autonomous Cloud Work Engine. The registry itself is a research and decision-support system. Its rule-based relevance scores are discovery/triage signals, not commercial recommendations or proof of revenue. It does not operate a business, send outreach, trade, or move money.

## 2. What this system will and will not claim

### It will

- Search public GitHub repository metadata using a curated set of revenue-related search families.
- Deduplicate candidates by GitHub repository ID and canonical `owner/name`.
- Inspect public README files as untrusted text; it never executes discovered repository code.
- Capture repository metadata, topics, license, language, activity, stars, forks, README evidence excerpts, categories, capabilities, dependencies and audit flags.
- Assign a transparent, rule-based relevance score and confidence level.
- Maintain JSONL, CSV, category Markdown, run summaries and machine-readable state.
- Run daily in GitHub Actions and support manual dispatch with adjustable scan depth.
- Preserve scan history/checkpoints and avoid silently promoting claims to verified revenue.

### It will not

- Claim to scan every public GitHub repository exhaustively. GitHub Search is query-driven, has result caps, and cannot guarantee discovery of repositories whose name, description, topics or indexed content do not match the search families.
- Treat stars, forks, downloads, trading volume, a demo, a README statement, an invoice, a created order or an initiated payment as proof of realised revenue or profit.
- Run code, Docker images, installation scripts, Actions workflows, binaries or notebooks from discovered repositories.
- Automatically contact prospects, publish content, open stores, execute trades, buy services, pay invoices, create accounts or move funds.
- Bypass repository licensing, platform policies, privacy law, anti-spam rules, financial controls or human approvals.
- Use an external LLM/API key by default. Initial classification is deterministic and free of paid model dependencies.

## 3. Current bootstrap status

| Item | Status | Notes |
|---|---|---|
| GitHub target account | Identified | `manish91082-coder` |
| Repository name | Selected | `revenue-repository-intelligence` |
| Public visibility | Required | Repository must be public |
| Local project scaffold | Prepared | See repository tree and downloadable bootstrap bundle |
| Scanner implementation | Implemented and locally validated | Python standard library only |
| Search taxonomy | Prepared | Multiple commercial and revenue-enabling categories |
| GitHub Actions workflow | Prepared | Daily schedule + manual dispatch |
| Tests | PASS | Run #35 regression-test step succeeded; main CI Run #4 passed 62/62 scanner + storage tests; candidate repository test suites remain unexecuted |
| Latest hosted scan | PASS — run #35 | 132 search passes; 8,806 results; 4,637 unique repositories seen; 1,500 README analyses in the run |
| GitHub repository creation | **COMPLETE** | Public repository verified: `https://github.com/manish91082-coder/revenue-repository-intelligence`; default branch `main`; admin/push access confirmed. |
| Initial repository commit | VERIFIED | `05b5eb3063ac0b3395f266d5d1b87d7fd906dc1a`; preserved in Git history. |
| Source/catalogue publication | **COMPLETE** | Full source tree, scanner, tests, workflow, taxonomy, research seed and generated exports are published on `main`. |
| Hosted first scan | **COMPLETE** | Run #15 succeeded; [workflow result](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/49952656541), catalogue commit `356de3ac`. |
| Latest generated catalogue | **17,804 records** | Run #35 v2.3: 5,819 SHA-256 verified; 11,792 pending; 193 unavailable; 2,754 current README-verified relevance candidates. |
| Independent revenue verification | **0 / 0** | Actual revenue and net profit remain unverified for every record. |

## 4. Fast execution model

### Discovery pipeline

```text
GitHub Actions (daily / manual)
        |
        v
Load search taxonomy + prior catalog
        |
        v
GitHub Search REST API (multiple query families / sort orders)
        |
        v
Normalize + deduplicate by repository ID and full_name
        |
        +--> metadata-only classification for all discovered candidates
        |
        v
Prioritize README analysis backlog (bounded batch per run)
        |
        v
Fetch README as plain text (never execute repository code)
        |
        v
Rule-based category + capability + evidence classification
        |
        v
Merge/upsert into canonical JSONL catalog
        |
        +--> CSV export
        +--> category-wise Markdown index
        +--> latest summary + dated report
        +--> state/checkpoint
        |
        v
GitHub Actions commits changed data to default branch
        |
        v
Public catalog available from GitHub
```

### Speed and quota controls

- One authenticated GitHub Search request can return up to 100 repositories per page.
- The workflow defaults to one page per query and uses a controlled request interval; a manual run can increase pages.
- Two sort passes (`updated` and `stars`) broaden discovery without asking for every page of every search.
- README analysis is bounded per run and unfinished README work is kept in a backlog. This prevents a single run from becoming unbounded.
- README downloads use a small thread pool because they are raw public text downloads, while Search requests are throttled separately.
- HTTP 403/429 responses respect `Retry-After` and `X-RateLimit-Reset`; retries use exponential backoff and stop rather than hammering GitHub.
- The `GITHUB_TOKEN` is supplied by GitHub Actions. No personal access token or external secret is required for the default public scan.
- Defaults are configurable in `config/settings.json` and workflow inputs.

See [Data model](docs/DATA_DICTIONARY.md), [Taxonomy](docs/CLASSIFICATION_TAXONOMY.md), [Verification policy](docs/VERIFICATION_POLICY.md), [Architecture](docs/ARCHITECTURE.md), [Rules](docs/PROJECT_RULES.md), [Continuity](docs/PROJECT_CONTINUITY.md), and the [Catalogue Scale and Sharding Plan](docs/CATALOGUE_SCALE_AND_SHARDING_PLAN.md).

## 5. Repository layout

```text
.
├── .github/workflows/revenue-repository-scan.yml
├── config/
│   ├── search_queries.json
│   └── settings.json
├── data/
│   ├── catalog/
│   │   ├── CATALOG_MANIFEST.json    # checksummed pointer to current generation
│   │   ├── shards/generations/      # deterministic 128-bucket JSONL generations
│   │   ├── repositories.csv         # spreadsheet export
│   │   └── CATALOG_BY_CATEGORY.md   # human-readable directory
│   ├── reports/
│   │   ├── latest_summary.json
│   │   ├── initial-discovery-evidence-2026-12-16.json
│   │   └── YYYY-MM-DD-summary.md
│   └── state/scan_state.json        # checkpoint and execution counters
├── docs/
│   ├── ARCHITECTURE.md
│   ├── CLASSIFICATION_TAXONOMY.md
│   ├── DATA_DICTIONARY.md
│   ├── EXECUTION_PLAN.md
│   ├── INITIAL_DISCOVERY_EVIDENCE.md
│   ├── ECONOMIC_PATHWAY_ASSESSMENT.md
│   ├── OPERATIONS.md
│   ├── PROJECT_CONTINUITY.md
│   ├── PROJECT_RULES.md
│   ├── STATUS.md
│   └── VERIFICATION_POLICY.md
├── seed/initial_candidates.json    # leads from initial human research; not verified records
├── src/scanner.py
├── tests/test_scanner.py
├── CONTRIBUTING.md
├── LICENSE
├── SECURITY.md
└── README.md
```

## 6. Data storage decisions

| Format | Location | Purpose | Why |
|---|---|---|---|
| Manifest + shards | `data/catalog/CATALOG_MANIFEST.json` and `data/catalog/shards/generations/<generation>/*.jsonl` | Canonical catalogue with 128 deterministic immutable-ID buckets and per-shard checksums | Avoids the monolithic 50 MB file; reads fail closed on manifest/shard mismatch |
| Gzip JSONL | `data/catalog/shards/generations/<generation>/repositories.jsonl.gz` | Deterministic portable export of the full logical catalogue | One compressed artifact per generation; retained with its shard generation |
| CSV | `data/catalog/repositories.csv` | Excel / Google Sheets review | Easy filtering, pivoting and manual triage |
| Markdown | `data/catalog/CATALOG_BY_CATEGORY.md` | Human-readable public index | Browsable on GitHub without a database |
| JSON | `data/reports/latest_summary.json` | Latest scan metrics | Machine-readable dashboard input |
| Markdown | `data/reports/YYYY-MM-DD-summary.md` | Dated run report | Audit trail and progress history |
| JSON | `data/state/scan_state.json` | Last successful run, counters, backlog | Restart and continuity checkpoint |
| JSON | `data/ecosystem/repository_integration_registry.json` | Per-repository revenue pathway, proposed connections, license/dependency/test gates | Plug-in admission and ecosystem decision record |
| Markdown | `docs/ECOSYSTEM_BLUEPRINT.md` | Bounded-context architecture and interoperability contract | Shared system design |
| JSON | `seed/initial_candidates.json` | Starting leads | Explicitly separated from discovered/verified records |

A database is intentionally not required for the first phase. Git is the durable, free, versioned store. If the registry grows beyond the practical limits of Git-based files, a database/object-store layer can be added in a separate, evidence-backed phase without breaking the JSONL schema.

## 7. How to run

### Local (Python 3.11+; no third-party packages)

```bash
python src/scanner.py --dry-run --max-pages-per-query 1
python -m unittest discover -s tests -v
```

To actually query GitHub locally, set `GITHUB_TOKEN` to a token with public read access. The hosted workflow uses the built-in token automatically.

### GitHub Actions

1. Create a **public** repository named `revenue-repository-intelligence` under `manish91082-coder`, or use the authenticated GitHub CLI helper in Codespaces. The connected zero-cost GitHub tool currently has no repository-create endpoint. `scripts/create_public_repository.sh` creates the repository when absent, or publishes into it only when it is genuinely empty. It fails closed for non-empty repositories.
2. Upload/commit this project tree to the default branch.
3. In **Settings → Actions → General**, ensure Actions are enabled and workflow permissions permit the workflow's declared `contents: write` permission.
4. Open **Actions → Revenue Repository Intelligence Scan → Run workflow** for the first scan. Scheduled execution is daily at 02:20 UTC (07:50 IST).
5. Review the run summary, commit and `data/catalog/` outputs.

The scanner reads a valid manifest-backed shard generation. On the first migration only, when no manifest exists, it reads `repositories.jsonl`, publishes and verifies the 128-shard generation, then removes the legacy monolith. A present but corrupt manifest fails closed rather than silently falling back. Run #35 is the first independently verified hosted generation; Run #36 must pass before stability is declared. See [Run #35 migration audit](docs/RUN35_SHARDED_MIGRATION_AUDIT.md). The workflow commits generated catalog files only when they change. Manual inputs: `pages_per_query` (1–10) and `readme_limit` (0–1500). Start with defaults; increase gradually after observing API quota and runtime.

## 8. Evidence status and decision discipline

Every record has `actual_revenue_verified`. It defaults to `false`. The automated scanner cannot set it to `true` based only on repository docs. It records evidence as one of:

- `CAPABILITY_DOCUMENTED`: code/docs indicate a revenue-related capability.
- `COMMERCIAL_PRODUCT_SIGNAL`: repository presents a commercial service or operational product.
- `SELF_REPORTED_REVENUE_CLAIM`: repository asserts revenue/earnings/GMV/profit; this remains self-reported.
- `INDEPENDENT_REVENUE_EVIDENCE`: reserved for a human-reviewed, independent primary source that directly supports realised revenue.
- `INSUFFICIENT_EVIDENCE`: signals are too weak or ambiguous.

Do not confuse gross merchandise value, payment volume, order value, subscribers, downloads, trading volume, MRR screenshots, testimonials or projected revenue with independently verified net profit. See [Verification policy](docs/VERIFICATION_POLICY.md).

## 9. Quality principles

- Evidence first, claims second.
- Discover broadly, classify conservatively.
- Never execute discovered code.
- Preserve source URLs and timestamps.
- Keep raw claims distinct from independently verified facts.
- Deduplicate by immutable GitHub repository ID and canonical full name.
- Keep licensing and maintenance visible before recommending reuse.
- Public repository only; never include secrets, access tokens, personal data or private repo content.
- No automated business actions in this discovery project.

## 10. Project references

- [GitHub Search REST API](https://docs.github.com/en/rest/search/search)
- [GitHub REST API rate limits](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api)
- [GitHub Actions workflow syntax](https://docs.github.com/en/actions/writing-workflows/workflow-syntax-for-github-actions)
- [GitHub Actions scheduled workflows](https://docs.github.com/en/actions/writing-workflows/choosing-when-your-workflow-runs/events-that-trigger-workflows#schedule)
- [GITHUB_TOKEN authentication](https://docs.github.com/en/actions/security-for-github-actions/security-guides/automatic-token-authentication)

---

**Historical snapshot (Run #33, 2026-12-17):** Run #33 used classifier `2.2-third-party-api-profile-gated`, with 49 GRRI regression tests passed and 16,040 catalogue records. It is superseded by Runs #34 and #35; retain its metrics only for historical comparison. No candidate repository was executed or runtime-tested; independently verified actual revenue and net profit were 0 / 0.


### Search coverage note

The default search plan runs the metadata search in `name,description,topics` using `updated` and `stars` ordering, plus a separate `in:readme` search for each category family. With the current 33 query families, this is **132 search requests** at one page each: two metadata sorts, one README query and one fork-inclusive README query per family. Each page can return up to 100 results, giving up to 13,200 raw result slots before duplicates. At the configured 2.2-second pacing this takes roughly 4.3 minutes for search requests alone, excluding README analysis and Actions startup. GitHub's repository search supports `in:readme`; see the [official repository search qualifiers](https://docs.github.com/en/search-github/searching-on-github/searching-for-repositories#search-by-repository-name-description-or-the-contents-of-the-readme-file). Forks are included as separate candidates in the dedicated `fork:true` README pass. Search API has its own rate limit, so do not remove pacing. [GitHub Search API rate limit](https://docs.github.com/en/rest/search/search).


## Initial live discovery snapshot (2026-12-16)

A connector-assisted discovery snapshot executed 58 broad and category-gap queries, then fetched public GitHub REST metadata and default-branch README/README.rst for 41 selected public repositories across 26 revenue-related categories. See [`docs/INITIAL_DISCOVERY_EVIDENCE.md`](docs/INITIAL_DISCOVERY_EVIDENCE.md) and [`data/reports/initial-discovery-evidence-2026-12-16.json`](data/reports/initial-discovery-evidence-2026-12-16.json). These records are a bounded research sample, not the first hosted automated scan. All 41 candidates currently have `actual_revenue_verified=false` and `net_profit_verified=false`; no customer settlement or net-profit evidence was independently audited. The imported README excerpts have been reviewed, but all 41 imported records still require a first-hosted-run raw-byte SHA-256 capture.


## Revenue ecosystem architecture and repository integration

The discovery catalogue is now paired with a second, stricter integration register. The [Revenue Ecosystem Blueprint](docs/ECOSYSTEM_BLUEPRINT.md) defines the modular business architecture, event/API contracts, revenue pathways, settlement ledger, unit economics and plug-in admission gates. The machine-readable [Repository Integration Registry](data/ecosystem/repository_integration_registry.json) records each repository's proposed role, revenue path, connection points, source evidence, license/dependency risks, test status and next gate.

**Important distinction:** Run #31's 2,484 records are current-classifier README-verified relevance leads, not deployment-ready components. The integration register starts with 8 audited/held/excluded records. Production-ready integrations: 0; candidate repository runtime tests executed: 0; independently verified actual revenue and net profit: 0. Source audit work is static only.

Run #31 used classifier v2.1. A v2.2 correction is staged on [grri/phase-2-ecosystem-blueprint-v2](https://github.com/manish91082-coder/revenue-repository-intelligence/tree/grri/phase-2-ecosystem-blueprint-v2). It separates third-party API profile repositories from actual API products while retaining first-party API products and SDKs. The scan must run again after merge before v2.2 counts are reported.


## Expanded revenue ecosystem repository audit

The integration register now covers 12 software/component candidates plus 3 explicit third-party API profile exclusions. Added static audit records for Dolibarr, ERPNext, Chatwoot, Activepieces, Kestra, Cashfree PHP SDK and Razorpay PHP SDK. See [the detailed registry](data/ecosystem/repository_integration_registry.json) for source hashes, proposed connections, revenue pathways, licensing, dependency risks and next gates.

Architecture decisions: ERPNext vs Dolibarr are alternatives for the single finance/inventory source of truth; Activepieces Community is the first workflow-orchestration candidate and Kestra is the heavier event/data alternative; Chatwoot is conditional for support/retention; Cashfree and Razorpay SDKs are payment adapters, not revenue generators. No candidate code or tests have been run. Run #33 regression tests have passed and catalogue discovery is still in progress.


## Analytics and customer lifecycle layers

Registry expanded with Apache Superset (read-only BI/reporting) and Listmonk (consent-based email acquisition/retention). The integration register now has 17 records. Superset's heavy test/runtime profile makes it a later-stage reporting layer; Listmonk requires AGPL and email-consent/deliverability controls. Neither has been installed or executed.

## Current ecosystem references

- [Revenue Ecosystem Blueprint](docs/ECOSYSTEM_BLUEPRINT.md)
- [Repository Integration Registry](data/ecosystem/repository_integration_registry.json)
- [Current Status](docs/STATUS.md)
- [Project Continuity](docs/PROJECT_CONTINUITY.md)


## Prioritized repository audit intake — Phase 2B-003

The Run #33 shortlist was independently recomputed at **1,464** using the exact classifier/hash/revision gate. A curated cohort of **14** repositories has been selected for static audit, with three metadata-qualified high-fit leads (Aimeos, Paymenter and Dokan) held separately until their README and hash verification is complete.

- Human audit queue: [docs/AUDIT_INTAKE_QUEUE.md](docs/AUDIT_INTAKE_QUEUE.md)
- Machine-readable queue: [data/ecosystem/repository_audit_intake.json](data/ecosystem/repository_audit_intake.json)
- Repository integration registry: [data/ecosystem/repository_integration_registry.json](data/ecosystem/repository_integration_registry.json)

Recurso is the P0 conditional India-first billing candidate. Current source contains GSTR-1/GSTR-3B builders, government JSON mappers and authenticated routes, plus PostgreSQL ledger-invariant CI. ITC data, CDNUR, CA/GSTN validation, network egress proof, currency coverage and NIC IRN cancellation remain unresolved.

Classifier **v2.3** adds `WORKFLOW_TEMPLATE_COLLECTION` for JSON workflow portfolios such as Redsf/n8n-workflows; the n8n runtime remains a separate software candidate. v2.3 is merged and Actions-verified in Runs #34 and #35. Runs #35 and #36 are two consecutive verified hosted sharded generations; the storage stability gate is satisfied.


**Aimeos vs Dokan delta audit (17 Dec 2026):** Aimeos promoted as active audit candidate #15 and conditional Laravel-native commerce core; ten internal dev-master dependencies and missing lockfile remain P1 reproducibility gate despite four green CircleCI PHP/MySQL contexts. Dokan remains alternative/watch-only; E2E is not green and Stripe block-checkout validation remains open. See [Aimeos/Dokan audit](docs/AIMEOS_DOKAN_DELTA_AUDIT.md).


**Run #36 storage stability accepted:** 18,844 catalogue records; 128/128 verified shards; previous generation retained; 65/65 PR/main CI tests passed including 14 storage tests. [Run #36 audit](docs/RUN36_SHARDED_SCAN_AUDIT.md).


**Aimeos 2026.10 vs Saleor 3.23.51:** Aimeos 2026.10 LTS is the conditional primary for Laravel-centric commerce; Saleor 3.23.51 is the headless/API-first comparator. Three Aimeos component licence metadata mismatches and the consuming-app lock/SBOM/India PSP gates remain open. See [architecture decision](docs/AIMEOS_SALEOR_COMMERCE_DECISION.md).
