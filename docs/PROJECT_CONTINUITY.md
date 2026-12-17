# Project Continuity — Canonical State

**Project:** GitHub Revenue Repository Intelligence (GRRI)  
**Repository:** `manish91082-coder/revenue-repository-intelligence`  
**Checkpoint:** `GRRI-PHASE-2-004`  
**Version:** `2.3-workflow-template-collection-gated`  
**Last updated:** 2026-12-17  
**Latest verified scan:** Run #35, classifier v2.3  
**Paid dependencies:** None in the default discovery scanner path  
**TinyFish:** Excluded.

## Authoritative current execution — Run #35 (2026-12-17)

- Workflow: [Run #35 — 50057862732](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/50057862732), **SUCCESS**; completed 2026-12-17T13:09:43Z.
- Scanner checkout SHA: 9054324f42f58bb202ce0dfffe1a5387edcf2980; generated-data commit: [316a02c1daccd8d1247bc2a0b48763f5fa471882](https://github.com/manish91082-coder/revenue-repository-intelligence/commit/316a02c1daccd8d1247bc2a0b48763f5fa471882).
- Artifact: revenue-repository-catalog-35, ID 17121015037, SHA-256 c6f17f114936db3018c92b4844c984781d5eeaca66c9f8901175f11db77d831d, 21,381,381 bytes.
- Classifier v2.3; Run #35 regression-test step passed; main CI Run #4 passed 62/62 tests (51 scanner + 11 storage) and compile checks.
- Discovery: 33 query families / 132 passes; 8,806 results; 4,637 unique repositories; 1,500 README analyses; zero search errors.
- Catalogue: 17,804 records; exact eight-condition rankable shortlist 2,754; metadata-qualified leads awaiting README 2,381.
- README partition: 5,819 verified + 11,792 pending + 193 unavailable = 17,804. Current classifier README 2,942; refresh backlog 2,877; combined queue 14,669.
- Run #34 identity reconciliation: all 16,913 prior IDs preserved; 891 new IDs; zero lost IDs.
- Aimeos (57), Paymenter (67) and Dokan (48) are README/hash/current-v2.3 verified. The curated 14-row cohort remains frozen pending prioritised delta review; Aimeos/Dokan are not auto-added.
- Storage: manifest data/catalog/CATALOG_MANIFEST.json; generation gen-20261217T125604Z; 128/128 shards passed byte/count/SHA checks; aggregate eac220427d434da2017469355060a7c41099bdceae23bf63b35826d69ece7bfa; deterministic gzip 7,565,716 bytes, SHA c46ac02c160e08572a7c639f0dc413a21cc053ead40dc989b4c59498bed8a926; 17,804 unique IDs; zero fallback identities. Main tree contains shards/manifest; legacy monolith absent.
- Independently verified actual revenue: 0; net profit: 0. Candidate runtime tests: 0; production-approved integrations: 0.
- Run #35 is generation one. Run #36 must pass as the second consecutive hosted sharded scan before storage stability is declared.
- Full audit: [RUN35_SHARDED_MIGRATION_AUDIT.md](RUN35_SHARDED_MIGRATION_AUDIT.md).
## Commerce delta decision — Aimeos and Dokan

Run #35 promotes Aimeos (ID31541210, score57, MIT) as active audit candidate #15 and conditional Laravel-native core. P1: ten internal dev-master packages, no composer.lock, composer update CI; four CircleCI contexts passed but Scrutinizer errored.

Dokan (ID80500715, score48, GPL-2.0-or-later) remains alternative/watch-only. E2E run50053020271 cancelled (10 pass, 5 fail, 4 cancelled). Product requireds assertion is stale, vendor resubmit fixture uses admin-owned media, permission path 404; Stripe block-checkout mount remains unresolved. Latest develop has refund re-credit fix with three tests; green PHPUnit exact-revision not verified.

Saleor remains comparator. Full audit: [AIMEOS_DOKAN_DELTA_AUDIT.md](AIMEOS_DOKAN_DELTA_AUDIT.md). Candidate runtime tests0; revenue/net profit0/0.
## Historical execution — Run #34 (2026-12-17)

Run #34 was superseded by the verified Run #35 snapshot above.

- Workflow: [Run #34 — 50046660376](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/50046660376), **SUCCESS**.
- Scanner head: `54948aa46f5e90acf50d1a01ecb03848359a66fd`; generated-data commit: [`bcd08129dc0d944895b3a62ad867be4a0c14799e`](https://github.com/manish91082-coder/revenue-repository-intelligence/commit/bcd08129dc0d944895b3a62ad867be4a0c14799e).
- Artifact: `revenue-repository-catalog-34`, ID `17113375543`, SHA-256 `e105a005a99330496d31bb06ef89c1ab92e14c75d9b94a9d7a1ec8158783e9e3`, 12,732,152 bytes.
- Workflow completed: `2026-12-17T12:06:58Z`.
- Classifier: `2.3-workflow-template-collection-gated`; **51 GRRI regression tests passed**. The logs explicitly show the portfolio-vs-runtime regression tests passing.
- Discovery: 33 query families / 132 passes; 8,806 results; 4,696 unique repositories; 1,500 README analyses; zero search errors.
- Catalogue: 16,913 records; 1,484 reported README-verified relevance candidates; 3,854 metadata-qualified leads awaiting README verification.
- README partition: 5,783 SHA-256 verified + 10,951 pending + 179 unavailable = 16,913.
- Current classifier README records: 1,498; classifier refresh backlog: 4,285; combined analysis queue: 15,236.
- Repository types: 17 third-party API profiles; 1 workflow-template collection. `Redsf/n8n-workflows` is a template asset, while the actual n8n runtime remains a separate software candidate.
- Actual revenue independently verified: **0**; net profit independently verified: **0**. Candidate repo runtime tests: **0**; production-approved integrations: **0**.

### Catalogue scale and migration state

The Run #34 monolithic catalogue (50.92 MB) has been migrated to deterministic 128-shard JSONL. PR #8 is merged; Run #35 passed independent artifact, manifest, per-shard, aggregate, gzip and main-tree checks. The legacy monolithic JSONL is no longer on main. Run #34's artifact remains the recoverable baseline; Run #36 must pass before sharded storage is declared stable. See [Catalogue Scale and Sharding Plan](CATALOGUE_SCALE_AND_SHARDING_PLAN.md).

### Current execution decisions

1. Run #35 independently reproduces the v2.3 rankable predicate: 2,754 candidates versus 1,484 in Run #34. The +1,270 delta requires prioritisation, not automatic audit cohort inclusion.
2. Aimeos, Paymenter and Dokan are README/hash/current-classifier verified. The curated 14-row cohort remains frozen until the delta review selects additions.
3. PR #8 merged; the first hosted sharded generation is verified. Run #36 is the second consecutive-storage stability gate.
4. Continue Recurso P0 and Paymenter specialist source audits; keep candidate execution and money movement behind legal, technical and buyer-economics gates.

## Mission lock

Discover, classify and preserve evidence about public GitHub repositories with capabilities that may directly generate revenue or materially enable revenue generation. Build a category-wise research catalogue and a separate, evidence-led integration register for downstream Mission AI / Nexus diligence.

GRRI remains a research and decision-support system. It does not operate a store, contact prospects, execute discovered code, install candidate dependencies, trade, or move money. Discovery does not imply deployment approval.

## Historical execution — Run #33 (superseded by Run #34)

- Workflow: [50037618256](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/50037618256), SUCCESS.
- Scanner head SHA: `d2bcebc0175ab7bb0706a11ba421e6f24e26903f`.
- Generated-data commit: [`32405ba986277615933cfb27ab5d2200b9f14a75`](https://github.com/manish91082-coder/revenue-repository-intelligence/commit/32405ba986277615933cfb27ab5d2200b9f14a75).
- Artifact: `revenue-repository-catalog-33`, ID `17107299125`.
- Artifact SHA-256: `6bd3d33cf9a075d10cd777c6a9f77b37c13c6ad9c9271efe697be1c50f6e9cb7`.
- Artifact size: 12,617,997 bytes.
- Summary generated: `2026-12-17T11:02:25Z`; workflow completed: `2026-12-17T11:15:29Z`.
- Classifier: `2.2-third-party-api-profile-gated`.
- GRRI scanner suite: **49 tests passed**.
- Discovery: 33 query families / 132 passes; 8,805 results; 4,722 unique repositories observed; 1,500 README analyses; no search errors.

## Historical catalogue snapshot — Run #33

| Metric | Count |
|---|---:|
| Catalogue records | 16,040 |
| Current-v2.2 README-verified shortlist | 1,464 |
| Metadata-qualified leads awaiting README verification | 3,924 |
| Raw-byte README SHA-256 verified | 5,923 |
| README hash pending | 9,940 |
| README unavailable | 177 |
| Current-v2.2 README classifications | 1,497 |
| Classification refresh queue | 4,426 |
| Combined README/type/classification queue | 14,366 |
| Hashed repository-type review queue | 0 |
| Unknown repository types | 28 |
| Above-threshold unknown records held for review | 3 |
| Catalogue-wide third-party API profile type | 17 |
| Superseded owner/name reuse identities | 5 |
| Actual revenue independently verified | 0 |
| Net profit independently verified | 0 |

README accounting: `5,923 + 9,940 + 177 = 16,040`.

The 1,464 shortlist records meet the discovery engine's current README/classifier admission gate only. They have not automatically passed source, license, dependency, security, runtime, commercial or production checks.

## Classifier v2.2 validation

- Dedicated type: `THIRD_PARTY_API_PROFILE`.
- Provenance language takes precedence over copied descriptions of upstream products.
- Regression suite includes exclusion tests for API Evangelist `octane`, `spod`, `polar-sh` and retention tests for first-party API products/SDKs.
- Run #33 successfully ran the expanded **49-test** suite and the normal 132-pass discovery workflow using v2.2.
- The catalogue now contains 17 `THIRD_PARTY_API_PROFILE` records. The manually inspected integration registry contains 3 explicit API Evangelist examples; these counts have different scopes.

## Ecosystem design and register

- Architecture: [docs/ECOSYSTEM_BLUEPRINT.md](ECOSYSTEM_BLUEPRINT.md).
- Machine-readable repository registry: [data/ecosystem/repository_integration_registry.json](../data/ecosystem/repository_integration_registry.json).
- 17 registry rows: 14 component candidates and 3 manually audited profile exclusions.
- Main data publication: generated-data commit above; all ecosystem doc/registry updates through PR #2, #4 and #5 are on main.

### Domain ownership and module selection

- **CRM/customer identity:** Twenty remains a candidate pending AGPL/Enterprise file boundary review.
- **Commerce/order:** Aimeos is conditional primary; Dokan is an alternative for a WordPress/WooCommerce stack. Do not make both the same order master.
- **ERP/finance/inventory:** ERPNext and Dolibarr are alternatives; select one source of truth for the business.
- **Hosting billing:** Paymenter is only for hosting/service subscription provisioning.
- **Workflow orchestration:** Activepieces Community core is first candidate; Kestra is a heavier data/event alternative; n8n is held pending commercial licensing.
- **Support/retention:** Chatwoot conditional, Enterprise and channel provider terms remain open.
- **Payment:** Cashfree SDK candidate; Razorpay alternative. Merchant eligibility, KYC, fees, payout, refunds, disputes, sandbox and settlement validation remain open.
- **Analytics:** Superset is read-only and deferred until a paid reporting need.
- **Email lifecycle:** Listmonk requires AGPL and consent/deliverability review.

## First commercial validation hypothesis

A service-led **Lead-to-Cash / Quote-to-Payment Automation Pack** for one SMB vertical:
`qualified lead → CRM → proposal/quote → invoice/payment link → signed/idempotent payment event → delivery checklist → support → provider settlement and ledger reconciliation → KPI report`.

Potential revenue model: one-time setup/migration fee + a monthly managed automation/support retainer + scoped paid connector/custom workflow work. This is a hypothesis only. Buyer interviews, willingness to pay, service delivery effort, provider costs and positive contribution margin must be established before calling it a business.

## Plug-in admission lifecycle

`DISCOVERED → README_VERIFIED → STATIC_AUDIT_COMPLETE → LICENSE_CLEARED → DEPENDENCY_REPRODUCIBLE → ISOLATED_TESTED → CONTRACT_TESTED → ECONOMICALLY_VALIDATED → PRODUCTION_APPROVED → LIVE_RECONCILED`.

Every repository must record immutable source revision, README and license provenance, full file-level/transitive license review, lockfiles/SBOM, security review, CI/test inventory, isolated test evidence, API/webhook contracts, runbook, costs, buyer value, rollback and support owner. Failed gates remain HOLD with evidence.

## Evidence/safety invariants

- Candidate source code, Actions, packages, containers, scripts and binaries are not executed during discovery/static audit.
- Candidate runtime tests executed: 0. GRRI's 49 passing tests validate GRRI itself only.
- No production secrets are used in audit.
- `actual_revenue_verified` and `net_profit_verified` stay false until independent primary evidence and cash reconciliation are reviewed.
- Provider-authoritative settlement plus fees, refunds, disputes and bank credits are the cash truth; a checkout redirect or order-created event is not.
- BI is read-only; CRM, ERP, payment, commerce and ledger each have bounded ownership.
- Email campaigns require consent, suppression/unsubscribe, bounce/complaint and deliverability policy.
- GitHub Search is query-driven and capped, not exhaustive.

## Immediate next actions

1. Continue daily scans; maintain the current v2.2 README hash and classification queues.
2. Create a prioritized audit intake from the 1,464 current shortlist plus 3,924 metadata leads; rank by buyer problem, commercial fit, license, maintenance, security and implementation effort.
3. Deep static-audit all 14 component candidates: source boundaries, tests/CI, file/dependency licenses, advisories, lockfiles, release cadence, configuration and costs.
4. Select one ERP, one CRM approach, one orchestration platform, one commerce/order system and one payment adapter for the first vertical slice.
5. Validate one buyer and one priced B2B offer before building the full product ecosystem.
6. Run candidate test suites only after static/security/license/dependency gates in disposable sandboxes with synthetic data.
7. Contract-test signatures, idempotency, duplicate/replay, timeout, refunds, settlement and finance reconciliation.
8. Prove positive unit contribution after all variable costs and tax before scaling.

**Historical state:** Run #33 v2.2 was superseded by Run #34 v2.3. Current authoritative Run #34 state is recorded at the top of this file. Ecosystem static audits remain active; no candidate is approved for production and no project revenue is independently verified.


## GRRI-PHASE-2-003 — Audit intake / classifier v2.3

- Historical Run #33/v2.2 shortlist: 1,464. Current Run #34/v2.3 exact shortlist: 1,484, independently recomputed from the raw JSONL artifact. Current curated software audit cohort: 14 entries (13 carried forward + Paymenter); the Run #33 cohort is preserved in `historical_selected_cohort_run33`. Redsf/n8n-workflows is separately held as one template asset; Aimeos and Dokan remain the two README/hash-pending metadata leads.
- Human-readable plan: [AUDIT_INTAKE_QUEUE.md](AUDIT_INTAKE_QUEUE.md).
- Repository integration register now has 30 records: 26 software/component or integration-reference rows (including two Paymenter gateway reference adapters), one workflow-template asset, and three API-profile exclusions.
- Recurso's Phase 2B-004 expanded audit is recorded in `docs/RECURSO_PHASE_2B_004_AUDIT.md`. Current P1 issues: GST export has no INR guard while the mapper uses `/100`; CDNUR is omitted; GSTR-3B ITC is zero without purchase-side data; NIC CancelIRN is a no-op while the service marks the invoice locally cancelled; functional currency is not enforced on ledger posting. P2 issues include non-atomic webhook dedup, CreatedAt used instead of IRP AckDate for the cancellation window, and no network-level self-host egress proof. The previous broad 3-decimal-support concern is superseded: current currency helpers implement 0/2/3 decimal exponents.
- Its CI config requires Postgres/Redis, migration up/down/up, `go test -race` and a non-skipped randomized ledger invariant test, but candidate CI was inspected rather than executed.
- v2.3 adds `WORKFLOW_TEMPLATE_COLLECTION` for n8n JSON template portfolios and tests preserving the actual n8n platform as software. Branch: [grri/phase-2-audit-intake-v2.3](https://github.com/manish91082-coder/revenue-repository-intelligence/tree/grri/phase-2-audit-intake-v2.3).
- Run #34 v2.3 is now the latest verified hosted scan; its 51-test gate and full 132-pass discovery both succeeded.
- No candidate project code, dependencies, scripts, workflows or test suites have been executed. Production integrations remain 0 and verified revenue/profit remain 0/0.


## Run #34 exact intake reconciliation — completed

- Raw artifact `revenue-repository-catalog-34` was downloaded and parsed record-by-record. The full eight-condition Run #34/v2.3 admission predicate independently returns **1,484**, matching the published summary.
- The prior 14-row cohort was checked individually: 13 software candidates still pass. `Redsf/n8n-workflows` is moved to the separate template-only asset lane.
- `Paymenter/Paymenter` (ID 547094968, score 67, stars 2,895, README SHA-256 `0c3f4c016f24dec7c4fae50fd37bcf12b01e7fd68a8bc8f2cf542c275d4554c2`) newly passes the exact gate and is added as P2 specialist hosting subscription billing, not a general marketplace or first billing ledger.
- `aimeos/aimeos-laravel` and `getdokan/dokan` remain NOT_ATTEMPTED and are held outside the shortlist.
- Machine intake and human queue are refreshed. Reconciliation action is complete. Candidate source/tests remain unexecuted.


## Paymenter focused source audit — 17 December 2026

- Source revision inspected: `Paymenter/Paymenter@e36ffddff4a713a9a3a9b7cfddf0eb924a275791`.
- Decision remains **conditional hosting-billing component only**. It is not selected as a general billing core or India domestic payment engine.
- Four P1 findings are recorded in the integration registry and human audit queue: India provider fit; refund remote/local atomicity and lack of explicit idempotency keys; Stripe webhook timestamp/event replay handling; Mollie invoice amount/currency verification.
- Three P2 findings: incomplete provider fee/payout reconciliation; provisioning state set active before async server jobs complete (jobs use tries=1/timeout=120); provider refund/replay/settlement tests absent from inspected test files.
- Positive evidence: MIT; invoice/subscription and gateway adapter architecture; payment transaction upsert with invoice lock; Stripe HMAC verification; PayPal provider signature verification; Mollie provider API status fetch; declared PHP 8.3/8.4 x SQLite/MariaDB CI matrix.
- Official India provider restrictions checked: Stripe invite-only with local UPI/netbanking/BNPL/EMI unavailable; PayPal domestic receipt unavailable for India accounts; Mollie merchant onboarding restricted to EEA/Switzerland/UK. A custom India-compatible gateway is a separate required audit.
- Candidate code/dependencies/tests were not executed; no production credentials or payments used.
- Machine registry: `data/ecosystem/repository_integration_registry.json`; detailed human findings: `docs/AUDIT_INTAKE_QUEUE.md`.


## India gateway references and rebuild decision — 17 December 2026

- Two existing Paymenter community adapters were located: [Cashfree-Paymenter](https://github.com/sarthakjainxyz/Cashfree-Paymenter) and [Razorpay-Paymenter](https://github.com/sarthakjainxyz/Razorpay-Paymenter).
- Both declare MIT; both were last pushed in April 2025, have 4/2 and 2/1 stars/forks, claim Paymenter v1.x compatibility, and contain no test directory/CI workflow in their small eight-file trees.
- Static review found missing `encrypted => true` for API/webhook secrets, absent explicit CSRF middleware bypass relative to first-party Paymenter Stripe/Mollie routes, no refund support, no durable webhook event deduplication, and gaps in invoice amount/currency reconciliation. Razorpay does not persist its `x-razorpay-event-id`; Cashfree records order ID/order amount rather than payment identity/captured payment amount.
- Decision: both are **reference-only / rebuild required**. Do not deploy unchanged.
- Hardened acceptance specification created: [INDIA_GATEWAY_ADAPTER_SPEC.md](INDIA_GATEWAY_ADAPTER_SPEC.md). It defines secure secrets, webhook inbox, amount/currency validation, monotonic state, refund operation idempotency, settlement and provisioning controls.
- No candidate code, dependencies or tests executed; no merchant credentials used.


## Integration registry reconciliation

The canonical integration register now has **30 records**: 26 software/component or integration-reference rows (including 2 Paymenter India gateway adapters held as reference-only), one workflow-template asset, and three API-profile exclusions. This does not change the independently recomputed Run #34 catalogue shortlist (1,484) or its 14-row curated software audit cohort.


## Catalogue sharding implementation — staged branch, 17 December 2026

- Implementation branch: [`grri/phase-2-catalogue-sharding`](https://github.com/manish91082-coder/revenue-repository-intelligence/tree/grri/phase-2-catalogue-sharding), based on current `main` at `11abcf7bd66d9ae8ef0acd8539f822ad7ff787d1`.
- New module: `src/catalogue_storage.py`; scanner integration: `src/scanner.py`; new storage suite: `tests/test_catalogue_storage.py` (11 tests).
- Architecture: immutable generations under `data/catalog/shards/generations/gen-<scan-id>/`, 128 deterministic repository-ID buckets, checksummed `CATALOG_MANIFEST.json`, generation-specific gzip export, legacy fallback only without manifest, fail-closed corruption handling, current + previous generation retention.
- Local storage suite: **11/11 passed**. Full Run #34 artifact migration: **16,913/16,913 records preserved**, 1,484 exact shortlist members preserved, 5,783 README hashes, 10,951 pending, 179 unavailable, all repository-type counts and verification fields unchanged.
- Dedicated PR workflow added: `.github/workflows/catalogue-storage-ci.yml`. It runs compile + all unit tests only and does not start the repository discovery scanner on pull requests.
- Historical staging note superseded: PR #8 merged, and hosted Runs #35 and #36 verified the sharded catalogue.


## Sharded storage deployment checkpoint — verified 17 December 2026

- PR #8 merged to main; PR CI Run #3 and main CI Run #4 each passed 62/62 tests and Python compile checks.
- Hosted Run #35 and its Actions artifact, all 128 shards, aggregate checksum, gzip export, README accounting, unique IDs and main Git tree were independently verified.
- All 16,913 Run #34 identities were preserved; 891 new IDs added; none removed. The monolithic JSONL was removed only after successful sharded publication.
- Run #36 provided the second consecutive hosted sharded success; storage stability gate is satisfied. See [Run #35 migration audit](RUN35_SHARDED_MIGRATION_AUDIT.md).

## Recurso P0 expanded audit — Phase 2B-004

- Source revision inspected: `recurso-dev/recurso@f3eb050ff6d811031708d1da632dd631b9ade37b`.
- Full file-level findings and SHAs: [RECURSO_PHASE_2B_004_AUDIT.md](RECURSO_PHASE_2B_004_AUDIT.md).
- P1 holds: GST export currency, CDNUR, ITC, false-success NIC cancellation, and unguarded functional-currency ledger postings.
- P2 holds: webhook atomic claim/replay, IRN cancellation clock source, GSTN Offline Tool/CA validation, deployment-level residency egress proof.
- Updated positive evidence: currency exponent helper exists for zero/two/three decimals; self-hosted mode has targeted egress unit tests; tenant-bound webhook checks exist; CI configuration includes a PostgreSQL/Redis migration cycle and race-enabled tests.
- Candidate source/tests remain unexecuted; no live provider keys, GSTN/IRP credentials or payments were used. Verified revenue and profit remain 0/0.


## Run #36 — second hosted sharded generation verified

- Workflow [50074550088](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/50074550088) SUCCESS; scan ID `20261217T142156Z`; generated-data commit `cfe819083aa9e2e9e7a650cdf972a7f1b515e57a`.
- 18,844 catalogue records; 128 shards; all 18,844 immutable IDs; zero fallback; aggregate digest `88c4dfb71e44559fbb8c54cce324c28ea004e15bef80a39e4b0e2e9b92078654`.
- Artifact ZIP digest `767691d93a9b8a09ae6841bf9f54dfd01a6f6481fa2ec8c8190a96853d4796a7`; gzip export digest `fc8a677463e969bc3c272841eca4314f526ede3afa4fcb6f2dc2ac43fecdc9d1`; record equivalence passed; Run #35 generation retained; monolith absent.
- PR #9 merged; PR and main CI passed 65/65 tests, including 14 storage tests.
- Two consecutive hosted sharded scans are complete. The stability gate is satisfied. Full evidence: [RUN36_SHARDED_SCAN_AUDIT.md](RUN36_SHARDED_SCAN_AUDIT.md).

## Aimeos dependency pin status

Ten direct and one transitive mutable Aimeos dependencies are inventoried in [AIMEOS_DEPENDENCY_PINNING_PLAN.md](AIMEOS_DEPENDENCY_PINNING_PLAN.md). Aimeos is a Composer library; downstream deployed application must commit its own lockfile. Stable-tag provenance, consuming-app lock, SBOM and locked CI remain open.


## Commerce architecture decision — stable release lines

The earlier Aimeos mutable `dev-master` inventory described the development branch. The selected release line is Aimeos `2026.10.2`; all ten direct internal `2026.10.*` component tags plus transitive `aimeos-base 2026.10.2` were resolved to commit SHAs. The root is MIT, but several components are LGPL. Three metadata/header mismatches need maintainer/legal clarification. The consuming Laravel app still needs its own composer.lock, SBOM, Composer audit and locked CI.

Saleor `3.23.51` is retained as a headless comparator: BSD-3-Clause, Python 3.12, committed uv.lock, payment-app idempotency/refund contract, but PostgreSQL/Valkey/Celery and separate frontend/dashboard operations. Deferred subscription webhooks reflect generation-time state; they are not a financial ledger. Aimeos/Saleor full comparison: [AIMEOS_SALEOR_COMMERCE_DECISION.md](AIMEOS_SALEOR_COMMERCE_DECISION.md).

The active 15-candidate cohort is unchanged; Dokan is watch-only, Aimeos conditional primary, Saleor comparator. No candidate code/packages executed; production approval 0 and verified revenue/profit 0/0.
