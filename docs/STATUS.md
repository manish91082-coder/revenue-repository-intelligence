# Current Project Status

**As of:** 2026-12-17  
**Checkpoint:** `GRRI-PHASE-2-004`  
**Overall:** DISCOVERY OPERATIONAL ON CLASSIFIER V2.3; RUN #35 VERIFIED; 30-RECORD INTEGRATION REGISTER; FIRST HOSTED SHARDED GENERATION VERIFIED; STATIC AUDITS IN PROGRESS; SECOND SHARDED SCAN PENDING

## Current verified execution — Run #35

| Item | Verified result |
|---|---|
| Workflow | [Run #35 — 50057862732](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/50057862732) |
| Conclusion | **SUCCESS** |
| Generated-data commit | [316a02c1daccd8d1247bc2a0b48763f5fa471882](https://github.com/manish91082-coder/revenue-repository-intelligence/commit/316a02c1daccd8d1247bc2a0b48763f5fa471882) |
| Artifact | revenue-repository-catalog-35, ID 17121015037 |
| Artifact SHA-256 / size | c6f17f114936db3018c92b4844c984781d5eeaca66c9f8901175f11db77d831d / 21,381,381 bytes |
| Workflow completed | 2026-12-17T13:09:43Z |
| Classifier | 2.3-workflow-template-collection-gated |
| Regression gate | Run #35 test step SUCCESS; main CI Run #4 passed 62/62 tests and compile |
| Discovery | 132 search passes; 8,806 results; 4,637 unique repositories; 1,500 README analyses; 0 search errors |

### Run #35 catalogue snapshot

| Metric | Count |
|---|---:|
| Catalogue records | **17,804** |
| Exact eight-condition README-verified candidates | **2,754** |
| Metadata-qualified leads awaiting README | 2,381 |
| README SHA-256 verified | 5,819 |
| README hash backlog | 11,792 |
| README unavailable | 193 |
| Current-v2.3 classifier README records | 2,942 |
| Classification refresh backlog | 2,877 |
| Combined analysis queue | 14,669 |
| Superseded owner/name identities | 7 |
| Verified actual revenue / net profit | **0 / 0** |

README accounting: **5,819 + 11,792 + 193 = 17,804**.

All 16,913 Run #34 IDs were preserved; 891 new IDs were added and none lost. Aimeos, Paymenter and Dokan are now hash/current-v2.3 verified. The curated 14-row cohort remains frozen pending prioritised delta review. Candidate runtime tests and production approvals remain 0.

### Sharded storage verification

- Manifest and 128/128 shards present; every shard byte count, record count and SHA-256 passed.
- 17,804 unique IDs; zero fallback identities, duplicates or misbucketed records.
- Aggregate shard SHA-256: eac220427d434da2017469355060a7c41099bdceae23bf63b35826d69ece7bfa.
- Gzip export: 7,565,716 bytes; SHA-256: c46ac02c160e08572a7c639f0dc413a21cc053ead40dc989b4c59498bed8a926; decompressed JSONL is deterministic.
- Main Git tree contains manifest/all shards; old monolithic JSONL is absent.
- Run #35 is generation one. Run #36 completed the second consecutive successful hosted sharded scan; the migration stability gate is satisfied.
- Full audit: [RUN35_SHARDED_MIGRATION_AUDIT.md](RUN35_SHARDED_MIGRATION_AUDIT.md).
## Commerce candidate delta — Aimeos vs Dokan

Aimeos is active P1 audit candidate #15, conditional Laravel-native commerce core: four CircleCI PHP/MySQL contexts passed; dependency reproducibility P1 remains open (ten internal dev-master dependencies, no lockfile, composer update CI). Dokan stays alternative/watch-only: E2E run 50053020271 cancelled with five failing shards; stale assertion and fixture defects separated; Stripe block-checkout mount validation remains open. Saleor is comparator. See [AIMEOS_DOKAN_DELTA_AUDIT.md](AIMEOS_DOKAN_DELTA_AUDIT.md). Active cohort 15; production approvals 0.
## Historical execution — Run #34

| Item | Verified result |
|---|---|
| Workflow | [Run #34 — 50046660376](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/50046660376) |
| Conclusion | **SUCCESS** |
| Scanner head SHA | `54948aa46f5e90acf50d1a01ecb03848359a66fd` |
| Generated-data commit | [`bcd08129dc0d944895b3a62ad867be4a0c14799e`](https://github.com/manish91082-coder/revenue-repository-intelligence/commit/bcd08129dc0d944895b3a62ad867be4a0c14799e) |
| Artifact | `revenue-repository-catalog-34`, ID `17113375543` |
| Artifact SHA-256 | `e105a005a99330496d31bb06ef89c1ab92e14c75d9b94a9d7a1ec8158783e9e3` |
| Artifact size | 12,732,152 bytes |
| Workflow completed | 2026-12-17T12:06:58Z |
| Classifier | `2.3-workflow-template-collection-gated` |
| GRRI regression suite | **51 / 51 passed** |
| Discovery | 33 query families / 132 search passes |
| Search results | 8,806 |
| Unique repositories observed | 4,696 |
| README analyses | 1,500 |
| Search errors | 0 |

### Run #34 catalogue snapshot

| Metric | Count |
|---|---:|
| Catalogue records | **16,913** |
| README-verified relevance candidates | **1,484** |
| Metadata-qualified leads awaiting README | 3,854 |
| Raw-byte README SHA-256 verified | 5,783 |
| README hash backlog | 10,951 |
| README unavailable | 179 |
| Current-v2.3 classifier README records | 1,498 |
| Classification-version refresh backlog | 4,285 |
| Combined README/type/classification queue | 15,236 |
| Unknown repository types | 28 |
| Above-threshold unknown records held for review | 3 |
| Third-party API profile types | 17 |
| Workflow-template collection types | 1 |
| Independently verified actual revenue | **0** |
| Independently verified net profit | **0** |

README accounting: **5,783 verified + 10,951 pending + 179 unavailable = 16,913**.

The 1,484 records are README/classifier-qualified discovery leads only. They have not automatically passed source, license, dependency, security, runtime, commercial or production gates. The 51 tests validate GRRI's own scanner/classifier; candidate repository test suites executed remain **0**.

### Catalogue scale and rollout state

The Run #34 50.92 MB monolithic catalogue has been migrated. PR #8 is merged; Run #35's first hosted 128-shard generation passed independent integrity and main-tree checks. The legacy monolith is absent from main. Run #36 must pass as the second consecutive sharded generation before stability is declared. See [Catalogue Scale and Sharding Plan](CATALOGUE_SCALE_AND_SHARDING_PLAN.md).

## Historical execution — Run #33 (superseded by Run #34)

| Item | Verified result |
|---|---|
| Workflow | [Run #33 — 50037618256](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/50037618256) |
| Conclusion | SUCCESS |
| Scanner head SHA | `d2bcebc0175ab7bb0706a11ba421e6f24e26903f` |
| Generated-data commit | [`32405ba986277615933cfb27ab5d2200b9f14a75`](https://github.com/manish91082-coder/revenue-repository-intelligence/commit/32405ba986277615933cfb27ab5d2200b9f14a75) |
| Artifact | `revenue-repository-catalog-33`, ID `17107299125` |
| Artifact SHA-256 | `6bd3d33cf9a075d10cd777c6a9f77b37c13c6ad9c9271efe697be1c50f6e9cb7` |
| Artifact size | 12,617,997 bytes |
| Summary generated | 2026-12-17T11:02:25Z |
| Workflow completed | 2026-12-17T11:15:29Z |
| Classifier | `2.2-third-party-api-profile-gated` |
| GRRI scanner regression suite | **49 / 49 passed** |
| Discovery | 33 query families / 132 search passes |
| Search results | 8,805 |
| Unique repositories observed in run | 4,722 |
| README analyses in run | 1,500 |
| Search errors | 0 |

## Historical catalogue snapshot — Run #33

| Metric | Count |
|---|---:|
| Immutable repository records | **16,040** |
| Current-v2.2 README-verified candidate shortlist | **1,464** |
| Metadata-qualified leads awaiting README verification | 3,924 |
| README raw-byte SHA-256 verified | 5,923 |
| README hash backlog | 9,940 |
| README unavailable / not found | 177 |
| Current-v2.2 README records | 1,497 |
| Classification-version refresh backlog | 4,426 |
| Combined README/type/classification queue | 14,366 |
| Hashed records pending repository-type review | 0 |
| Unknown repository types | 28 |
| Above-threshold unknown records held out for review | 3 |
| Third-party API profile types detected catalogue-wide | 17 |
| Superseded repository identities due owner/name reuse | 5 |
| Independently verified actual revenue | **0** |
| Independently verified net profit | **0** |

README accounting: **5,923 verified + 9,940 pending + 177 unavailable = 16,040**.

**Interpretation:** 1,464 is the current-classifier README-verified relevance shortlist. It does not mean 1,464 repositories have passed source audit, license review, dependency review, runtime tests or production approval. The scanner's category counts and relevance scores are triage signals, not commercial validation.

## Leading category signals

| Category | Records |
|---|---:|
| Payments, checkout and invoicing | 824 |
| E-commerce and marketplaces | 735 |
| SaaS and subscription billing | 631 |
| AI agents and workflow automation | 438 |
| Affiliate and referral | 431 |
| Business operations and revenue enablers | 285 |
| Lead generation and sales | 260 |
| Open-source funding | 230 |
| Booking and on-demand | 191 |
| DeFi and on-chain finance | 162 |

These are catalogue classification counts, not deployable products or evidence of earnings.

## Revenue ecosystem architecture and registry

- Blueprint: [`docs/ECOSYSTEM_BLUEPRINT.md`](ECOSYSTEM_BLUEPRINT.md)
- Machine-readable register: [`data/ecosystem/repository_integration_registry.json`](../data/ecosystem/repository_integration_registry.json)
- Registry size: **17 records = 14 software/component candidates + 3 manually reviewed third-party API-profile exclusions**.
- The Run #33 classifier detected **17 third-party API-profile repository records catalogue-wide**. This broader classifier count is distinct from the three profile repositories individually documented in the integration registry.
- Architecture flow: Demand/lead → CRM → offer/quote → order/subscription → payment adapter → provider settlement → fulfilment/support → reconciled revenue ledger → read-only analytics.
- Current first-cash hypothesis: a productized B2B Lead-to-Cash / Quote-to-Payment Automation Pack, with setup/migration fee plus a recurring managed-support fee after buyer validation.
- Production-ready integrations: **0**.
- Candidate repositories executed, installed or runtime-tested: **0**.

## Static-audit decisions currently recorded

| Repository | Proposed role | Decision / remaining gate |
|---|---|---|
| Aimeos | Commerce and marketplace | Conditional primary; pin `dev-master` dependencies, lockfile and tests |
| Dokan | WordPress/WooCommerce marketplace | Alternative to Aimeos; verify full GPL scope and platform compatibility |
| Paymenter | Hosting subscription billing | Specialized only; validate provisioner, payment and settlement adapters |
| Twenty | CRM | AGPL/Enterprise file-level license boundary review |
| Activepieces | Workflow automation | Community core only; exclude commercial Enterprise paths without license |
| Kestra | Event/data orchestration | Secondary alternative; plugin/dependency license and operational review |
| n8n | Workflow automation | Hold for scope-specific commercial license or replacement |
| ERPNext | ERP / manufacturing / inventory | Alternative ERP master; version, Frappe and GPL review |
| Dolibarr | SMB ERP / CRM / invoicing | Alternative ERP master; dependency notices/trademark review |
| Chatwoot | Customer support / retention | MIT core only; Enterprise and messaging-channel terms review |
| Cashfree SDK | India payment adapter | Candidate only; incomplete generated API test samples and merchant terms remain open |
| Razorpay SDK | Payment adapter alternative | Candidate only; current SDK/API and merchant terms remain open |
| Superset | Read-only BI | Defer until paid reporting need; read-only curated-data access |
| Listmonk | Email acquisition/retention | AGPL and consent, suppression, deliverability review |

**Do not deploy all alternatives together.** Choose one ERP/stock master, one order/storefront master, one orchestrator and one payment provider for the first vertical slice. Payment adapters do not generate revenue by themselves.

## Evidence and safety status

- Candidate project source code, dependencies, containers and workflows were not executed or installed.
- Candidate project runtime tests: **0**. The 49 passing tests validate GRRI's scanner/classifier, not the candidate repositories.
- No production credentials were used.
- Provider-authoritative settlement and ledger/bank reconciliation are required before revenue can be marked verified.
- GitHub search remains query-driven and capped; discovery is not exhaustive.
- README claims, stars, forks, badges, downloads and demo environments are not independent revenue proof.

## Immediate next execution phase

1. Continue the daily scan and README hash queue; process the 4,426 classifier refresh and 9,940 raw README backlog in bounded runs.
2. Promote high-signal candidates from the 1,464 shortlist into a prioritized audit intake queue; do not auto-add unreviewed results as integrations.
3. Complete source/CI/test inventory, license and dependency SBOM, security/advisory, release and reproducibility review for the 14 component candidates.
4. Compare ERPNext vs Dolibarr, Aimeos vs Dokan, and Activepieces vs Kestra; pick one per bounded context.
5. Validate buyer demand and one paid B2B offer before building broad infrastructure.
6. Only after static/security/license gates, run candidate tests in disposable, isolated environments with synthetic data and no production secrets.
7. Contract-test webhook signatures, idempotency, replay, retries, refunds, settlement and ledger reconciliation.
8. Require positive contribution after delivery, gateway, infrastructure/API, support, customer acquisition, refunds and tax costs before scaling.

**Current truth:** discovery is operational on v2.2; integration design and repository static audits are active; production integrations and independently verified revenue remain zero.


## Historical Phase 2B-003 — Run #33 prioritized audit intake and staged classifier v2.3

- Historical Run #33 v2.2 shortlist independently reproduced: **1,464**; superseded by Run #34/v2.3.
- Run #33's 14-row audit cohort is retained as historical baseline.
- Human queue: [`docs/AUDIT_INTAKE_QUEUE.md`](AUDIT_INTAKE_QUEUE.md).
- Machine queue: [`data/ecosystem/repository_audit_intake.json`](../data/ecosystem/repository_audit_intake.json).
- Integration registry expanded to **28 rows**: 24 software/component candidates, 1 template-only asset, 3 third-party API-profile exclusions.
- Recurso P0 expanded audit: P1 holds are GST INR guard, CDNUR, purchase-side ITC, NIC CancelIRN no-op/local false-success and functional-currency enforcement. P2 holds are webhook atomic idempotency, IRN AckDate-based cutoff, GSTN schema/CA validation and network-level egress proof. The current currency helper supports 0/2/3-decimal currencies; broad exponent support is no longer the blocker.
- Scanner target v2.3: `2.3-workflow-template-collection-gated`. Two tests separate Redsf's workflow-template portfolio from actual n8n runtime.
- v2.3 was merged to main and validated by Run #34; it is no longer merely staged.
- Candidate source/tests executed: **0**. Production-ready integrations: **0**. Independently verified revenue/net profit: **0 / 0**.


## Run #34 exact shortlist and audit-intake reconciliation (historical)

- Independently downloaded and parsed the Run #34 raw catalogue artifact; the exact eight-condition v2.3 admission predicate returns **1,484**, matching the published summary.
- Current software audit cohort: **14** (13 continuing verified software candidates from Run #33 + Paymenter newly admitted at score 67).
- `Redsf/n8n-workflows` is now in a separate template-asset lane and is not a deployable integration candidate.
- `Paymenter/Paymenter` has a SHA-256 verified, current-classifier README and passes the exact shortlist. It remains P2 specialist hosting subscription billing; the payment/provisioning source audit is active.
- As of Run #34 these remained README/hash pending; Run #35 has since verified both (Aimeos 57; Dokan 48). They qualify for audit-priority review but are not automatically added to the frozen 14-row cohort.
- The machine-readable audit intake and human queue have been updated. Candidate project runtime tests remain 0; production approvals 0; verified revenue/profit 0/0.
- Next execution gate: deterministic 128-shard catalogue migration and integrity tests; continue Recurso P0 and Paymenter specialist source diligence.


## Paymenter source-audit checkpoint — partial, gates open

Paymenter is now admitted to the 14-row software audit cohort, but the focused static review supports only a **conditional hosting-billing component** decision. Its built-in Stripe/PayPal/Mollie adapters do not establish domestic India collection; four P1 findings remain around India provider eligibility, refund idempotency/atomicity, Stripe event replay and Mollie invoice matching. Three P2 findings remain around fees/settlement, provisioning state and provider-specific test coverage. The full evidence and source SHAs are recorded in the registry and [audit queue](AUDIT_INTAKE_QUEUE.md).

No candidate project runtime tests were executed and production approval remains 0. Next: audit custom Cashfree/Razorpay gateway feasibility and the refund/webhook contracts, while catalogue sharding remains the next repository engineering gate.


## India gateway adapter discovery — reference-only

Two Paymenter-specific community repositories were found and statically inspected: Cashfree-Paymenter and Razorpay-Paymenter. Both are MIT but stale (last pushed April 2025), claim Paymenter v1.x compatibility, have no tests/CI in the inspected repository trees, do not mark secret settings encrypted, do not implement refunds, and lack durable event-dedup/complete invoice reconciliation. The exact findings and source SHAs are in the registry. **Neither should be deployed unchanged.** A hardened rebuild specification is now committed at [INDIA_GATEWAY_ADAPTER_SPEC.md](INDIA_GATEWAY_ADAPTER_SPEC.md).


**Latest integration registry size:** 30 records (26 software/component or integration-reference rows, including 2 reference-only Paymenter India gateway adapters; 1 template asset; 3 API-profile exclusions). The 14-row current Run #34 software audit cohort is unchanged; the two gateway-reference repositories are not members of the catalogue shortlist.


## Catalogue sharding — deployment history

The staging/merge phase is complete. PR #8 merged to main; PR CI Run #3 and main CI Run #4 each passed 62/62 tests and compile checks. Run #35 published the first fully verified hosted generation. Run #36 remains the second-success stability gate.

## Recurso Phase 2B-004 — P0 static audit expanded

- Detailed report: [RECURSO_PHASE_2B_004_AUDIT.md](RECURSO_PHASE_2B_004_AUDIT.md).
- Current source revision: `f3eb050ff6d811031708d1da632dd631b9ade37b`.
- Decision remains conditional; no production approval. Candidate runtime tests executed: **0**.
- P1: GST currency, CDNUR, ITC, remote NIC cancellation, functional-currency ledger guard.
- P2: atomic webhook inbox, IRP AckDate-based 24-hour cutoff, official schema/CA acceptance and self-host network egress proof.
- Current currency exponent support for 0/2/3 decimal currencies is confirmed and the old broad missing-support note is superseded.


## Latest hosted storage checkpoint — Run #36 verified

- [Run #36](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/50074550088) SUCCESS; generated-data commit `cfe819083aa9e2e9e7a650cdf972a7f1b515e57a`.
- Artifact 17126848271, 38,379,478 bytes, SHA-256 `767691d93a9b8a09ae6841bf9f54dfd01a6f6481fa2ec8c8190a96853d4796a7`.
- 18,844 records, 128/128 shards verified, 18,844 immutable IDs, zero fallback identities; gzip export record-equivalent; Run #35 previous generation retained; monolithic JSONL absent.
- PR #9 merged; PR CI Run #6 and main CI Run #7 passed 65/65 tests (14 storage cases).
- The two-consecutive-hosted-success gate is **SATISFIED**. Future scans retain checksum, previous-generation and fail-closed monitoring.
- Full audit: [RUN36_SHARDED_SCAN_AUDIT.md](RUN36_SHARDED_SCAN_AUDIT.md).

## Aimeos dependency-plan correction

The Aimeos library's missing `composer.lock` is not itself a downstream deployment defect. The consuming Laravel application must own the authoritative lockfile. Ten direct plus one transitive `dev-master` requirements remain mutable; stable-tag provenance, consuming-app lock, SBOM and locked CI remain open. See [AIMEOS_DEPENDENCY_PINNING_PLAN.md](AIMEOS_DEPENDENCY_PINNING_PLAN.md).


## Commerce architecture decision — Aimeos 2026.10 vs Saleor 3.23.51

- Aimeos `2026.10.2` is the **conditional primary** for Laravel-centric commerce. Its ten direct internal components and one transitive base dependency have stable 2026.10 tags resolved to source commit SHAs.
- Three component licence metadata/header mismatches remain P1 legal/maintainer clarifications: ai-admin-graphql, ai-cms-grapesjs, ai-admin-mcp. The consuming Laravel app must own the authoritative composer.lock; full solve, SBOM, composer audit and locked CI remain pending.
- Saleor `3.23.51` is the headless API-first comparator. It has a stable `uv.lock`, explicit payment-app idempotency/refund contract, but requires PostgreSQL, Valkey/Redis, Celery, Uvicorn and separate storefront/dashboard operations. Deferred subscription webhooks are not immutable event snapshots.
- India Cashfree/Razorpay adapters and independent ledger/settlement reconciliation are required for either platform.
- Full decision: [AIMEOS_SALEOR_COMMERCE_DECISION.md](AIMEOS_SALEOR_COMMERCE_DECISION.md). Cohort remains 15; production approvals 0; candidate runtime tests 0.
