# Project Continuity — Canonical State

**Project:** GitHub Revenue Repository Intelligence (GRRI)  
**Repository:** `manish91082-coder/revenue-repository-intelligence`  
**Checkpoint:** `GRRI-PHASE-2-001`  
**Version:** `2.0.0-ecosystem-integration-blueprint`  
**Last updated:** 2026-12-17  
**Latest verified scan:** Run #31, classifier v2.1  
**Scanner target:** `2.2-third-party-api-profile-gated` (staged, not yet workflow-verified)  
**Paid dependencies:** None in the default scanner path  
**TinyFish:** Excluded.

## Mission lock

Discover, classify and preserve evidence about public GitHub repositories with capabilities that may directly generate revenue or materially enable revenue generation. Build a category-wise registry and a separate, evidence-led integration register for downstream Mission AI / Nexus diligence.

GRRI is a research and decision-support system. It does not execute discovered code, install candidate dependencies, send outreach, operate stores, trade or move money. Repository candidates do not become production components automatically.

## Latest verified scan — Run #31

- Workflow: [50011977033](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/50011977033), SUCCESS.
- Scan head SHA: `ee58f3d028a62bf967d495ab05c98f40c8dc20d2`.
- Generated-data commit: `27ebaff24be3bb67fb91aa80d5e8a03a7885d0cc`.
- Artifact: `revenue-repository-catalog-31`, ID `17097625666`.
- Artifact digest: `sha256:2c58a7013f9f56168a1f1c48251e2cc9c58c452a53296437fb585a53a50c1b6c`.
- Summary generated: `2026-12-17T08:37:53Z`; workflow completed `2026-12-17T08:51:04Z`.
- Regression suite: 46 / 46 passed.
- Search taxonomy: 33 families / 132 passes; 8,806 search results; 4,662 unique repositories observed; 1,500 README analyses; 0 search errors.

## Catalogue snapshot — Run #31

| Metric | Count |
|---|---:|
| Immutable repository IDs | 14,780 |
| Software / infrastructure projects | 13,459 |
| Reference / resource directories | 1,205 |
| Opportunity directories | 70 |
| Security research collections | 18 |
| Unknown repository types | 28 |
| Superseded name-reuse identities | 5 |
| Current v2.1 README-verified candidate leads | 2,484 |
| Metadata-qualified leads awaiting README verification | 3,041 |
| Independently verified actual revenue | 0 |
| Independently verified net profit | 0 |

README accounting: 6,245 raw-byte SHA-256 verified + 8,361 pending + 174 unavailable = 14,780.  
Classifier v2.1 refresh queue: 3,328; combined README/type/classification queue: 11,689.

## Classifier correction staged — v2.2

- Target version: `2.2-third-party-api-profile-gated`.
- Classifier file commit on feature branch: `10e080d90e7e4211319538ff435cdcee24d02286`.
- Regression tests commit: `aa159c42bf2557fe076acc156a68c904c65725ae`.
- New type: `THIRD_PARTY_API_PROFILE`; excluded from product/monetization candidate admission.
- New tests: exclude API Evangelist's `octane`, `spod`, `polar-sh`, while preserving first-party API products and SDKs.
- The three new tests have **not yet run** in GitHub Actions. Run #31 used v2.1 and passed 46 tests. A later scan must prove v2.2 and the expanded suite.

## Revenue ecosystem documents

- Architecture and execution design: [docs/ECOSYSTEM_BLUEPRINT.md](ECOSYSTEM_BLUEPRINT.md).
- Per-repository decisions and source evidence: [data/ecosystem/repository_integration_registry.json](../data/ecosystem/repository_integration_registry.json).
- Active feature branch: [grri/phase-2-ecosystem-blueprint-v2](https://github.com/manish91082-coder/revenue-repository-intelligence/tree/grri/phase-2-ecosystem-blueprint-v2).
- The initial integration registry contains 8 records (5 potential software modules, 3 profile exclusions).
- Production-ready integrations: 0.

### Repository decisions

- **Aimeos:** conditional primary commerce candidate; several dependencies use `dev-master`; lockfile/test inventory and payment/settlement behavior need deeper review.
- **Paymenter:** specialized hosting billing candidate; not a general storefront/marketplace; PHPUnit Unit and Feature suites are configured but not run.
- **Dokan:** GPLv2-or-later WordPress/WooCommerce marketplace alternative; don't co-select with Aimeos for the same order domain.
- **Twenty:** CRM candidate; mostly AGPLv3 with commercial Enterprise-marked files and selected MIT packages; file-level boundary review is required.
- **n8n:** held from commercial redistribution/hosted resale assumption under its Sustainable Use/Enterprise licensing; investigate a permissively licensed alternative.
- **API Evangelist profile repos:** exclude as products; their README provenance says the profile is not the API operator.

### First revenue validation route

Prioritize a productized B2B implementation / automation service rather than building a full marketplace before buyer validation:

`Demand/lead → CRM → offer/quote → invoice/payment adapter → service fulfilment → provider settlement reconciliation → ledger/unit economics`.

A marketplace is the next track after supply, customer demand, fulfilment, returns and transaction economics are proven. Paymenter belongs only in a hosting/service subscription track. Trading/DeFi remains isolated from the core business.

## Plug-in admission lifecycle

`DISCOVERED → README_VERIFIED → STATIC_AUDIT_COMPLETE → LICENSE_CLEARED → DEPENDENCY_REPRODUCIBLE → ISOLATED_TESTED → CONTRACT_TESTED → ECONOMICALLY_VALIDATED → PRODUCTION_APPROVED → LIVE_RECONCILED`.

Every repository must have immutable source revision, readme/license/dependency provenance, full file-level license inventory, reproducible dependencies, SBOM, static/security review, supported test inventory, isolated synthetic-data tests, adapter contract tests, cost model, buyer evidence and rollback/support plan. Failed gates remain HOLD with an evidence-backed reason.

## Evidence and safety invariants

- `actual_revenue_verified` and `net_profit_verified` stay false until primary evidence is independently reviewed.
- Provider-authoritative settlement and bank/ledger reconciliation establish cash; order creation, payment redirects and screenshots do not.
- No discovered source, scripts, Actions, packages, containers, notebooks or binaries are executed during discovery/static audit.
- Candidate runtime tests are only considered after static, license, dependency and security gates, in an ephemeral isolated environment with synthetic data and no production credentials.
- GitHub Search is capped and query-driven, not exhaustive.
- No production approval is implied by README verification or the catalogue score.

## Immediate next actions

1. Merge v2.2 classifier + regression tests, run the pipeline and verify profile exclusion; update counts only from the new artifact.
2. Continue README hashing and classifier refresh as independent queues; prioritize metadata-qualified high-signal repos.
3. Deep-audit Aimeos, Paymenter, Dokan and Twenty source layouts, CI, tests, dependencies, license boundaries, security advisories and maintenance.
4. Find a commercially compatible workflow orchestrator and an India-compatible gateway adapter; inspect merchant terms, fees, refunds, webhooks, settlement reports and payout constraints.
5. Select one first B2B offer from evidence of a real buyer, delivery workflow, price and acceptance criteria.
6. Only after license/security/reproducibility gates, run repository test suites in isolated disposable environments.
7. Build one thin vertical slice and reconcile provider settlement, refund, fees, fulfilment and contribution economics.

Actual revenue/net profit remains independently verified at 0 / 0. The project is at repository selection and architecture stage, not live revenue operations.


## Expanded repository audit — Phase 2B-002

Seven additional repositories were statically inspected and added to the JSON register (12 software candidates/component adapters plus three explicit third-party API profile exclusions):
- Dolibarr — GPL-3+ SMB ERP/CRM/stock/invoicing; dependency inventory in COPYRIGHT; CC BY 4.0 documentation images and trademark usage rules require care.
- ERPNext — GPLv3 ERP for accounting, inventory and manufacturing; Python >=3.14 and Frappe >=17 development dependency in current pyproject; CI workflow uses a MariaDB test environment.
- Chatwoot — MIT outside enterprise directory; enterprise/LICENSE requires a valid subscription/seat for production enterprise code; committed Gemfile.lock and frontend tests.
- Activepieces — MIT core; Enterprise/cloud directory separately licensed; Bun lockfile and unit/E2E test scripts present.
- Kestra — Apache-2.0 root project; Java 25 Gradle toolchain; Enterprise features/plugins need separate license mapping.
- Cashfree PHP SDK — Apache-2.0; settlement, reconciliation and webhook verification docs inspected; generated API test source contains incomplete/TODO tests.
- Razorpay PHP SDK — MIT; settlement/refund/webhook documentation and HMAC signature source/tests inspected; README's PHP support text appears dated.
No new candidate source was executed, built or tested. Static test inventory is not test execution. See the updated [repository integration registry](../data/ecosystem/repository_integration_registry.json) for hashes, paths, intended revenue paths, connection contracts, risks and next gate.

## Run #33
- Workflow: [50037618256](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/50037618256).
- At this checkpoint, regression-test step passed and repository discovery was still in progress.
- Do not use Run #33 figures until artifact and catalogue commit are confirmed.
- Run #31 remains the latest fully verified scan in this document; it ran with classifier v2.1. Run #32 failed before discovery due a historical-report test assumption; PR #3 corrected report version provenance. Run #33 will be the first attempt to validate v2.2.


## Analytics and lifecycle marketing additions

- **Apache Superset:** Apache-2.0 BI candidate. Python >=3.11, pinned requirements and a unit-test CI workflow were inspected; CI documents an approximately 42-minute full unit suite on two-worker runners. Design it as a read-only consumer of curated data. No tests run.
- **Listmonk:** AGPLv3 email/newsletter candidate, Go 1.27.3, PostgreSQL, go.mod/go.sum and Go test files present. Before customer campaigns, require AGPL review, explicit consent, suppression/unsubscribe, bounce/complaint handling, sender identity and deliverability checks. No tests run.
- Registry size after this addition: 17 records, with 14 software/component candidates and 3 profile exclusions.
