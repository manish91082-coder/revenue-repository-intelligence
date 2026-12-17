# Project Continuity — Canonical State

**Project:** GitHub Revenue Repository Intelligence (GRRI)  
**Repository:** `manish91082-coder/revenue-repository-intelligence`  
**Checkpoint:** `GRRI-PHASE-2-001`  
**Version:** `2.0.0-ecosystem-integration-blueprint`  
**Last updated:** 2026-12-17  
**Latest successful scan:** Run #30  
**Paid dependencies:** None in default scanner path  
**TinyFish:** Excluded.

## Mission lock

Discover, classify and preserve evidence about public GitHub repositories with capabilities that may directly generate revenue or materially enable revenue generation. Maintain a searchable category-wise registry and a separate defensible candidate shortlist for downstream Mission AI / Nexus diligence.

GRRI is a research and decision-support system only. It does not execute discovered code, send outreach, operate stores, trade, publish content or move money.

## Latest verified execution — run #30

- Workflow: [49995513180](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/49995513180), SUCCESS.
- Regression suite: 46 tests passed.
- Search taxonomy: 33 families / 132 passes.
- Search results received: 8,806; unique repositories seen: 4,370; README analyses this run: 1,500; search errors: 0.
- Artifact: `revenue-repository-catalog-30`, ID `17088623554`.
- Generated-data commit and current main: `94d63c05a53c49326324711e172c4654a0f1d0e8`.
- Artifact generated at: `2026-12-17T06:51:24Z`; workflow completed at `2026-12-17T07:04:18Z`.

## Catalogue snapshot

| Metric | Count |
|---|---:|
| Immutable repository IDs | 13,513 |
| Software / infrastructure projects | 12,259 |
| Reference / resource directories | 1,142 |
| Opportunity directories | 66 |
| Security research collections | 18 |
| Unknown repository type | 28 |
| Superseded repository identities | 5 |
| Explicit reference/resource exclusions reported | 1,226 |
| Current-version README-verified candidate leads | 1,327 |
| Metadata-qualified leads awaiting README verification | 4,575 |
| Independently verified actual revenue | 0 |
| Independently verified net profit | 0 |

## README integrity

The run #30 JSONL artifact was downloaded and independently recounted:

- `FETCHED_AND_ANALYZED` with valid full-byte SHA-256: 6,494
- `NOT_ATTEMPTED` / hash pending: 6,850
- `NOT_FOUND_OR_UNAVAILABLE`: 169
- Reconciliation: **6,494 + 6,850 + 169 = 13,513**

## Classification and candidate gate v2.1

Version: `2.1-badge-and-readme-integrity-gated`

A repository enters the current candidate shortlist only if:
1. Repository type is `SOFTWARE_OR_INFRASTRUCTURE_PROJECT`.
2. It is not a superseded owner/name identity.
3. It is not `REFERENCE_OR_RESOURCE_DIRECTORY` or `REVIEW_REQUIRED`.
4. Relevance score passes the configured threshold.
5. README status is `FETCHED_AND_ANALYZED`.
6. Full raw-byte SHA-256 is valid.
7. Classification version equals the current v2.1 version.
8. If `pushed_at` exists, it matches `analyzed_pushed_at`.

Artifact-level independent recount confirms all **1,327** listed candidate records satisfy these conditions. Current classification counters:
- Current-version, hash-verified README rows: 1,497
- Hashed README rows awaiting v2.1 refresh: 4,997
- Raw README hash backlog: 6,850
- Hashed unknown-type review queue: 0
- Combined analysis queue: 11,847

The 4,575 metadata-qualified leads awaiting README verification remain in the registry and are not merged into the 1,327 verified shortlist.

## Current category profile

Top categories by current verified candidate membership:
- Payments, checkout and invoicing: 720
- E-commerce and marketplaces: 606
- SaaS and subscription billing: 558
- AI agents and workflow automation: 423
- Affiliate/referral systems: 352

These are software capability signals, not realized revenue proof or commercial recommendations.

## Targeted leads and readiness

The following exact repository IDs were discovered normally, but are still `NOT_ATTEMPTED` for README processing and therefore not shortlist-eligible:
- [aimeos/aimeos-laravel](https://github.com/aimeos/aimeos-laravel), ID `31541210`, MIT.
- [Paymenter/Paymenter](https://github.com/Paymenter/Paymenter), ID `547094968`, MIT; PHP 8.3+ / Laravel 13.
- [getdokan/dokan](https://github.com/getdokan/dokan), ID `80500715`, GPLv2-or-later in plugin header/readme; GitHub repository license field null.

## Residual precision issue requiring next correction

`api-evangelist/octane`, ID `1268470776`, is still included in the current candidate list despite its README explicitly stating that it is an independent third-party profile of another company's API, not the API operator. This is a verified false positive.

Next correction:
- Filter third-party API profile repositories from product-candidate classification.
- Audit related API Evangelist repositories (including profile/provenance language) so they are not mistaken for the commercial API product.
- Add exact regression tests for the phrase `This is not our API` and equivalent third-party profile disclosures.
- Preserve true API products and SDKs; the rule must target *profiles/catalogues*, not all APIs or API documentation.

## Recent workflow history

- Run #28 [49989234488]: SUCCESS, 43 tests; catalogue 12,635; classifier v2.0 overview-scoped.
- Run #29 [49995154840]: FAILED at tests before discovery; no scan was run and no catalogue data was published.
- Run #30 [49995513180]: SUCCESS, 46 tests, 132 search passes, artifact and generated-data commit published.

## Exact next execution point

**GRRI-PHASE-1-007.3 — third-party API-profile precision correction, then README queue continuation.**

1. Add API-profile / third-party provenance exclusion patterns and a distinct explanation reason.
2. Add tests that exclude `api-evangelist/octane` while retaining genuine API products / SDKs.
3. Inspect related API Evangelist repositories for the same profile markers.
4. Run the full regression suite; then execute the normal 33-family scan.
5. Inspect artifact and confirm API profiles are held out.
6. Continue README hashing (6,850) and v2.1 refresh (4,997), prioritizing the 4,575 metadata-qualified candidates and the three targeted leads.
7. Only after precision is acceptable, begin commercial due diligence.

## Evidence, security and financial boundaries

- README claims, testimonials, stars, forks, downloads, GMV, payment volume and trading volume do not prove realized revenue or profit.
- `actual_revenue_verified` and `net_profit_verified` remain false until human-reviewed independent primary evidence exists.
- Treat repository content and links as untrusted. Never execute/install source, scripts, Actions, containers, notebooks or binaries.
- Assess license and dependency obligations, maintenance, security, hosting/API costs, buyer demand, settlement, refunds, tax and net unit economics before reuse recommendations.
- GitHub Search is query-driven and capped; never claim exhaustiveness.

## Recurring operation

- Daily schedule: `20 2 * * *` UTC = 07:50 Asia/Kolkata.
- Manual controls: pages per query 1/2/3/5/10; README limit 100/300/500/1000/1500.
- Serialized concurrency, latest-main checkout, tests-before-scan, artifact upload and rebase-safe generated-data publication remain mandatory.


## Parallel ecosystem workstream — GRRI-PHASE-2-001 (2026-12-17)

- Blueprint: [docs/ECOSYSTEM_BLUEPRINT.md](ECOSYSTEM_BLUEPRINT.md).
- Repository-by-repository decision register: [data/ecosystem/repository_integration_registry.json](../data/ecosystem/repository_integration_registry.json).
- Feature branch: [grri/phase-2-ecosystem-blueprint](https://github.com/manish91082-coder/revenue-repository-intelligence/tree/grri/phase-2-ecosystem-blueprint).
- Classifier v2.2 patch: `2.2-third-party-api-profile-gated`; branch commits `8edbfbf644961ea8a2b0d42d11fdd644726777d2` (scanner) and `03d49f36026a49d49e12fc1bf8dc5ae3618a02e2` (three regression tests). It detects API Evangelist provenance disclosures, creates a dedicated `THIRD_PARTY_API_PROFILE` repository type and preserves ordinary first-party API product/SDK eligibility.
- Ecosystem design and registry branch commits: `dd94116af0ce29dbca9b4754255e09cd96656a99` and `2316d1a0e5930905cf256f333e6c98d50de95b66`.
- Initial register includes 8 source-audited/held/excluded records. README and selected license/manifests/config files were inspected. No source execution, dependency installation, build, runtime test or production credential use occurred.
- Aimeos: conditional primary commerce candidate, but multiple `dev-master` dependencies and no root composer.lock at inspected path mean dependency reproducibility and test inventory are not cleared.
- Paymenter: candidate for hosting subscription billing only; MIT declared, PHP 8.3/8.4 + Laravel 13 + MariaDB stack; Unit/Feature suites are configured but were not run.
- Dokan: GPLv2-or-later WordPress/WooCommerce marketplace alternative, not to be co-selected with Aimeos for the same order domain; full license scope remains under review.
- Twenty: CRM candidate with mostly AGPLv3 code, enterprise-marked commercial files and some MIT packages; file-level boundary review required.
- n8n: held from commercial redistribution/hosted resale assumptions due Sustainable Use License and Enterprise-file restrictions; replace or obtain a scope-specific license decision.
- `api-evangelist/octane`, `spod`, `polar-sh`: third-party API profiles and are explicitly excluded as executable products.
- Latest verified discovery remains Run #30. Run #31 is **not yet verified**; it will be triggered by merging the classifier source/test changes and will refresh current-v2.2 coverage.
- Production-ready integrations 0; independent actual revenue and net profit 0. Capability and source evidence do not establish earnings.
