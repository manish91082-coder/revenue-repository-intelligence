# Project Continuity — Canonical State

**Project:** GitHub Revenue Repository Intelligence (GRRI)  
**Repository:** `manish91082-coder/revenue-repository-intelligence`  
**Checkpoint:** `GRRI-PHASE-1-005`  
**Version:** `1.3.0-overview-scoped-relevance`  
**Last updated:** 2026-12-17  
**Execution:** GitHub Actions; public GitHub repositories only  
**Paid dependencies:** None in default scanner path  
**TinyFish:** Excluded.

## Mission lock

Discover and classify public GitHub repositories with documented capabilities that may directly generate revenue or materially enable revenue generation. Maintain a searchable, category-wise evidence registry for downstream diligence by Mission AI / Nexus Autonomous Cloud Work Engine.

GRRI remains a research and decision-support system. It never executes discovered code, sends outreach, publishes content, trades, operates a store or moves money.

## Latest successful scan — run #24

- Workflow: [49965253506](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/49965253506)
- Result: SUCCESS; regression tests, discovery, artifact upload and generated-data commit all passed.
- Artifact: `revenue-repository-catalog-24`, ID `17075903642`.
- Generated-data commit / current main after scan: `15dfafb244a9ed755e51bf8f5af1d46d6a096777`.
- Scan ID: `20261217T030945Z`.
- Queries attempted: 132; results received: 8,806; unique repositories seen during this scan: 4,646.
- Total canonical records: 11,136.

### Run #24 catalogue accounting

| Metric | Count |
|---|---:|
| Raw-byte README SHA-256 verified | 7,313 |
| README hash pending / not attempted | 3,658 |
| README unavailable / not found | 165 |
| Total catalogue records | 11,136 |
| Unknown repository types | 28 |
| Excluded reference/resource/security/opportunity directories | 943 |
| Historical score-qualified records before strict gate | 6,844 |
| `REVIEW_REQUIRED` among old score-qualified set | 53 |
| Score saturated at 100 | 863 |
| Independently verified actual revenue / net profit | 0 / 0 |

README arithmetic: **7,313 + 3,658 + 165 = 11,136**.

The 6,844 historical score-qualified count includes 53 rows whose relevance label was `REVIEW_REQUIRED`; those should never have entered the candidate list. The old count is retained as an audit observation, not as a verified shortlist total.

## Targeted repository discovery and license verification

The exact GitHub immutable IDs are present in the run #24 catalogue:

- [aimeos/aimeos-laravel](https://github.com/aimeos/aimeos-laravel), ID `31541210`: MIT licence in the actual LICENSE file; composer manifest describes a Laravel e-commerce package supporting marketplace configurations. README SHA-256 still pending in run #24.
- [Paymenter/Paymenter](https://github.com/Paymenter/Paymenter), ID `547094968`: MIT licence in LICENSE; composer manifest requires PHP `^8.3 || ^8.4` and Laravel `^13.0`. It is specialist hosting billing / invoicing software. README SHA-256 still pending.
- [getdokan/dokan](https://github.com/getdokan/dokan), ID `80500715`: GitHub license metadata is null, but `dokan.php` and WordPress `readme.txt` state GPLv2 or later. It is a WooCommerce multivendor plugin. README SHA-256 still pending.
- These records entered through normal scanner discovery; they were not manually inserted into generated catalogue.

## Run #24 false-positive audit

The artifact exposed key weaknesses of full-README keyword scoring:

- 53 `REVIEW_REQUIRED` records were allowed through a score-only eligibility gate.
- 863 scores reached 100, reducing ranking discrimination.
- `cursor/plugins` (official plugin catalogue), `vanshb03/New-Grad-2027`, `maurobonfietti/remote-jobs`, and `jobright-ai/2026-Software-Engineer-New-Grad` were classed as software leads despite being plugin/job catalogues.
- `aws/aws-sdk-ruby` was tagged for direct monetization because the full SDK service table mentioned unrelated AWS marketplace/payment/subscription services.
- Run #24 already correctly excluded `vanshb03/Summer2027-Internships` and `perixtar/Tech-OA-Interview-Questions`.

## Phase 1-005: strict scoring and versioned refresh

The next scanner revision is intentionally narrow and backed by regression tests:

1. `extract_readme_signal_text` extracts the concise README overview/features while omitting Markdown tables, code blocks and catalog rows.
2. Full README still contributes category tags and directory detection, but only metadata plus the overview can increase the score, business-model candidates and relevance label.
3. `REVIEW_REQUIRED` is explicitly rejected by `is_rankable_candidate` regardless of any legacy score.
4. Opportunity-directory filters identify new-grad job lists and remote job collections; reference-directory filters identify official plugin catalogues.
5. `CLASSIFICATION_VERSION = 2.0-overview-scoped` marks legacy READMEs for versioned recalculation.
6. Classification-refresh backlog is a distinct queue from raw README hash backlog and hashed type-review backlog.
7. Queue priority: unknown types first, then candidate-eligible records before manual-review-only records.

### Queue baseline immediately before run #25

| Queue | Records |
|---|---:|
| Raw README hash pending | 3,658 |
| Hash-verified README needing classification refresh | 7,313 |
| Hash-verified README needing repository-type review | 0 |
| README unavailable | 165 |
| Combined README/type/classification analysis queue | 10,971 |

The refresh set is not a missing-hash set. All 7,313 already have a complete raw-byte digest; their relevance labels and scores were produced by the earlier, noisier classifier.

## Identity, evidence and security rules

- GitHub repository ID is the immutable identity. Owner/name can be reused after deletion/recreation.
- Superseded repository IDs are retained historically but excluded from current ranking.
- Unknown repository types and reference/opportunity/security directories stay out of the candidate list.
- Scores are triage signals, never proof of commercial viability or revenue.
- `actual_revenue_verified` and `net_profit_verified` remain false until human-reviewed independent primary evidence exists.
- README claims, testimonials, stars, forks, downloads, GMV, payment volume and trading volume do not establish realized revenue or profit.
- Never execute/install code, Dockerfiles, package scripts, workflows, notebooks or binaries from discovered repositories.
- Review full licence and transitive dependency obligations, maintenance, security, hosting/API costs, buyer demand, settlement, refunds, taxes and net unit economics before any reuse recommendation.
- GitHub Search is query-driven and capped; never claim exhaustive coverage.

## Exact next execution point

**Run #25: regression suite + 33-family scan.**

1. Confirm tests pass and workflow checks out the latest `main`.
2. Confirm the classification-refresh backlog is counted independently from hash backlog.
3. Verify the README accounting remains exactly 7,313 + 3,658 + 165 = 11,136 before reanalysis updates counts.
4. Audit new classifications for `cursor/plugins`, the job-list repositories and `aws/aws-sdk-ruby`.
5. Confirm Aimeos, Paymenter and Dokan move to `FETCHED_AND_ANALYZED` with a full raw-byte SHA-256.
6. Review candidate count/score distribution after versioned refresh; don't increase scan pages until precision improves.

## Recurring operation

- Daily schedule: `20 2 * * *` UTC = 07:50 Asia/Kolkata.
- Manual controls: 1/2/3/5/10 pages per query; README limit 100/300/500/1000/1500.
- Serialized concurrency, latest-main checkout, tests-before-scan, artifact upload and rebase-safe data publication remain mandatory.
