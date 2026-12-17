# Project Continuity — Canonical State

**Project:** GitHub Revenue Repository Intelligence (GRRI)  
**Repository:** `manish91082-coder/revenue-repository-intelligence`  
**Checkpoint:** `GRRI-PHASE-2-004`  
**Version:** `2.3-workflow-template-collection-gated`  
**Last updated:** 2026-12-17  
**Latest verified scan:** Run #34, classifier v2.3  
**Paid dependencies:** None in the default discovery scanner path  
**TinyFish:** Excluded.

## Authoritative current execution — Run #34 (2026-12-17)

Run #34 supersedes the Run #33 snapshot below.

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

### New scale warning

The Run #34 publish log warned that `data/catalog/repositories.jsonl` had reached **50.92 MB**, above GitHub's recommended 50 MB file size. The push still succeeded. A deterministic 128-shard JSONL catalogue and checksummed manifest are now the next scale-control design; implementation is not yet complete. See [Catalogue Scale and Sharding Plan](CATALOGUE_SCALE_AND_SHARDING_PLAN.md).

### Current execution decisions

1. **Complete:** exact Run #34 shortlist recomputed from the raw artifact: 1,484. Current software audit cohort refreshed to 14 (13 retained from Run #33 + Paymenter); the Run #33 cohort remains archived for comparison.
2. **Complete:** Paymenter has moved out of the metadata-pending lane and is now a current v2.3 shortlist member. Aimeos and Dokan remain README/hash-pending. Redsf/n8n-workflows is separated into the single workflow-template asset lane.
3. **Next engineering gate:** implement and CI-test deterministic catalogue sharding before materially larger catalogue growth.
4. Continue evidence-led source, license, dependency/SBOM, security and CI audit, starting with conditional P0 Recurso and specialist Paymenter billing in parallel.
5. Keep candidate execution, production selection, outreach, payments and money movement blocked until their separate legal, technical and buyer-economics gates pass.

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
- **Not yet merged or hosted:** current `main` and its live catalogue remain unchanged; wait for the PR CI gate and first hosted sharded run before marking migration complete.


## Sharded storage deployment checkpoint — 17 December 2026

- PR [#8](https://github.com/manish91082-coder/revenue-repository-intelligence/pull/8) merged as `9054324f42f58bb202ce0dfffe1a5387edcf2980`.
- PR CI Run #3 and main CI Run #4 each passed **62/62** tests (51 original scanner tests + 11 storage tests), with both Python compile checks successful.
- First hosted migration is [Run #35](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/50057862732). Its test step is successful; discovery is still in progress.
- Do not advance the latest verified catalogue beyond Run #34 until Run #35's artifact and main commit are verified. Required: manifest schema, 128 shard checksums/counts, unique IDs, exact candidate shortlist, README accounting and storage metadata. After the first successful generation, retain it and Run #34 recoverability; a second consecutive sharded scan is still required.


## Recurso P0 expanded audit — Phase 2B-004

- Source revision inspected: `recurso-dev/recurso@f3eb050ff6d811031708d1da632dd631b9ade37b`.
- Full file-level findings and SHAs: [RECURSO_PHASE_2B_004_AUDIT.md](RECURSO_PHASE_2B_004_AUDIT.md).
- P1 holds: GST export currency, CDNUR, ITC, false-success NIC cancellation, and unguarded functional-currency ledger postings.
- P2 holds: webhook atomic claim/replay, IRN cancellation clock source, GSTN Offline Tool/CA validation, deployment-level residency egress proof.
- Updated positive evidence: currency exponent helper exists for zero/two/three decimals; self-hosted mode has targeted egress unit tests; tenant-bound webhook checks exist; CI configuration includes a PostgreSQL/Redis migration cycle and race-enabled tests.
- Candidate source/tests remain unexecuted; no live provider keys, GSTN/IRP credentials or payments were used. Verified revenue and profit remain 0/0.
