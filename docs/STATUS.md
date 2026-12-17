# Current Project Status

**As of:** 2026-12-17  
**Checkpoint:** `GRRI-PHASE-2-001`  
**Overall:** RUN #31 SUCCESSFUL; ECOSYSTEM BLUEPRINT AND INTEGRATION REGISTER CREATED; CLASSIFIER V2.2 PATCH AWAITS WORKFLOW VERIFICATION

## Latest verified execution — Run #31

| Item | Verified result |
|---|---|
| Workflow | [Run #31 — 50011977033](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/50011977033) |
| Conclusion | SUCCESS |
| Head SHA at scan | `ee58f3d028a62bf967d495ab05c98f40c8dc20d2` |
| Generated-data commit | `27ebaff24be3bb67fb91aa80d5e8a03a7885d0cc` |
| Artifact | `revenue-repository-catalog-31`, ID `17097625666` |
| Artifact SHA-256 | `2c58a7013f9f56168a1f1c48251e2cc9c58c452a53296437fb585a53a50c1b6c` |
| Summary generated | 2026-12-17T08:37:53Z |
| Workflow completed | 2026-12-17T08:51:04Z |
| Regression suite | 46 / 46 passed |
| Discovery | 33 query families / 132 search passes |
| Search results | 8,806 |
| Unique repositories observed in run | 4,662 |
| README analyses | 1,500 |
| Search errors | 0 |

## Current catalogue snapshot

| Metric | Count |
|---|---:|
| Unique immutable repository IDs | 14,780 |
| Software / infrastructure projects | 13,459 |
| Reference / resource directories | 1,205 |
| Opportunity directories | 70 |
| Security research collections | 18 |
| Unknown repository types | 28 |
| Superseded name-reuse identities | 5 |
| Current v2.1 README-verified candidate leads | **2,484** |
| Metadata-qualified leads awaiting README verification | 3,041 |
| Independently verified actual revenue | **0** |
| Independently verified net profit | **0** |

## README and classifier integrity

Run #31 accounting:
- Full raw-byte README SHA-256 verified: 6,245
- README hash pending: 8,361
- README unavailable / not found: 174
- Reconciliation: **6,245 + 8,361 + 174 = 14,780**

Classifier state at Run #31:
- Active classifier: `2.1-badge-and-readme-integrity-gated`
- README rows classified by current v2.1: 2,917
- Hashed README rows pending version refresh: 3,328
- Combined README/type/classification analysis queue: 11,689
- Unclassified records above score threshold held for review: 3

Run #31 predates classifier v2.2. Do not attribute any Run #31 count to the new third-party API profile exclusion.

## Capability distribution

Top category counts from the Run #31 summary:
- Payments, checkout and invoicing: 1,144
- E-commerce and marketplaces: 986
- SaaS and subscription billing: 869
- AI agents and workflow automation: 705
- Affiliate and referral: 624
- Business operations and revenue enablers: 395
- Lead generation and sales: 331
- Booking and on-demand: 303

These are capability signals, not proof that a repository or its users earn money.

## Parallel revenue ecosystem — Phase 2B

- Blueprint: [docs/ECOSYSTEM_BLUEPRINT.md](ECOSYSTEM_BLUEPRINT.md)
- Machine-readable integration register: [data/ecosystem/repository_integration_registry.json](../data/ecosystem/repository_integration_registry.json)
- Feature branch: [grri/phase-2-ecosystem-blueprint-v2](https://github.com/manish91082-coder/revenue-repository-intelligence/tree/grri/phase-2-ecosystem-blueprint-v2)
- Initial register: 8 records — Aimeos, Paymenter, Dokan, Twenty, n8n, and three API Evangelist profile exclusions.
- Aimeos: conditional primary commerce candidate; `dev-master` dependencies and missing inspected root lockfile block dependency reproducibility approval.
- Paymenter: specialized hosting subscription billing candidate, not a general marketplace.
- Dokan: alternative WordPress/WooCommerce marketplace route; do not combine with Aimeos as a second order master.
- Twenty: CRM candidate requiring file-level AGPL and enterprise license boundary review.
- n8n: held from commercial redistribution/hosted resale assumption pending a scope-specific license decision or replacement.
- API Evangelist `octane`, `spod` and `polar-sh`: third-party API profiles, not the upstream APIs or software products.

## Safety and evidence status

- Candidate source code, packages, scripts, Actions and containers were not executed or installed.
- Candidate project test suites were not run; only the GRRI scanner regression suite was run in Run #31.
- No production credentials were used.
- Production-ready integrations: **0**.
- Independently verified actual revenue / net profit: **0 / 0**.
- GitHub search is query-driven and capped; discovery is not exhaustive.
- Repository-authored claims, badges, stars, downloads and demo screens are not independent evidence of revenue.

## Next gate

Merge the v2.2 classifier change and its 3 new regression tests, run the workflow, verify the new artifact removes known API profile false positives while preserving first-party APIs/SDKs, then continue the README hash and classifier refresh queues in parallel with the deeper static repository audits.


## Parallel repository audit expansion

- Added 7 additional records to the integration registry: Dolibarr, ERPNext, Chatwoot, Activepieces, Kestra, Cashfree PHP SDK and Razorpay PHP SDK.
- Current registry size: 15 records (12 software/component candidates and 3 third-party API profile exclusions).
- Key decisions:
  - ERPNext and Dolibarr are ERP alternatives; choose one source of truth.
  - Activepieces is the first workflow-orchestration candidate for the service-led MVP; Kestra is the heavier data/event orchestration alternative. n8n remains on commercial-use hold.
  - Chatwoot is a support/retention candidate; enterprise directory requires separate subscription licensing.
  - Cashfree and Razorpay are payment SDK candidates only; no live gateway approval, merchant status, or fees verified.
  - Cashfree's inspected API test samples include TODO/incomplete placeholders, so test coverage needs stronger independent validation.
- Candidate code, dependencies, containers and project tests executed: **none**. GRRI scanner test step in Run #33 has succeeded; full scan/publish still in progress at the time of this checkpoint.


## Analytics and growth module expansion

Two additional records were added to the registry: Apache Superset and Listmonk. The register now contains 17 total records (14 software/component candidates and 3 third-party profile exclusions).

- **Apache Superset:** conditional read-only BI candidate; Apache-2.0, Python >=3.11, pinned requirements, but a broad dependency/data connector surface. Its CI states the full Python test suite takes about 42 minutes on two-worker runners. Defer until there is a paid reporting need.
- **Listmonk:** conditional email marketing/retention candidate; AGPLv3, Go 1.27.3, PostgreSQL, go.sum and Go test files. Full test-workflow audit, AGPL review, consent, unsubscribe, bounce, complaint and deliverability gates remain open.

No candidate runtime tests have been run. Analytics is read-only; email metrics such as opens and clicks are not revenue. Only paid, reconciled orders count.
