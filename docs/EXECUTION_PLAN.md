# Execution Plan

## Phase 0 — Bootstrap — COMPLETE

- [x] Define mission, scope and no-drift boundary.
- [x] Define revenue capability and evidence taxonomy.
- [x] Build JSONL canonical store and CSV/Markdown/JSON exports.
- [x] Implement scanner, regression suite and GitHub Actions.
- [x] Publish operating documentation and continuity records.
- [x] Establish latest-main checkout, serialized concurrency, artifact upload and rebase-safe publication.

## Phase 1 — Discovery engine — OPERATIONAL

- [x] 33 query families × 4 bounded search passes = 132 search requests.
- [x] Search public GitHub metadata and README content without executing source.
- [x] Deduplicate by immutable GitHub repository ID.
- [x] Track owner/name reuse and superseded historical identities.
- [x] Track full raw-byte README SHA-256 coverage.
- [x] Separate unknown, directory, opportunity and software repository types.
- [x] Run #30 completed with 13,513 repository IDs and no search errors.

## Phase 1.5 — Candidate integrity — OPERATIONAL, PRECISION REVIEW CONTINUES

- [x] Use overview-scoped relevance signals instead of incidental full README tables.
- [x] Exclude Sponsor image badges as substantive open-source funding evidence.
- [x] Hold REVIEW_REQUIRED, excluded repository types and superseded identities out of candidate ranking.
- [x] Require current classifier version, fetched README and valid full raw-byte SHA-256.
- [x] Require analysed repository revision to match current pushed revision when available.
- [x] Independently recount run #30 artifact: all 1,327 candidate rows pass the current admission contract.
- [ ] Filter third-party API profiles such as `api-evangelist/octane` without excluding genuine API products and SDKs.

## Phase 2 — Evidence-led catalogue quality — LIVE

- [ ] Complete raw README hashing: 6,850 remain pending; 169 are unavailable.
- [ ] Complete classifier v2.1 refresh: 4,997 hashed records remain on older versions.
- [ ] Process the 4,575 metadata-qualified leads awaiting README verification.
- [ ] Prioritize README processing for Aimeos, Paymenter and Dokan.
- [ ] Review unknown repository types and newly discovered reference/profile patterns.
- [ ] Track release cadence, CI, issues/PR health, security disclosures and dependency risk without executing candidate code.
- [ ] Keep human-review provenance for license, security and business-model checks.

## Phase 3 — Commercial reuse diligence — NOT STARTED

- [ ] Separate reuse/implementation fit from revenue relevance and actual revenue evidence.
- [ ] Audit full license text and transitive dependency obligations.
- [ ] Assess source architecture, build process, security posture, maintenance and support burden.
- [ ] Estimate hosting, model/API, payment, support, refunds, tax and operating costs.
- [ ] Validate buyer demand, distribution, payment settlement and net unit economics.
- [ ] Produce reuse / fork / integrate / reject decisions with evidence and testable rationale.
- [ ] Independently verify realized revenue only when primary corroboration is available.

## Phase 4 — Mission AI / Nexus integration intelligence — NOT STARTED

- [ ] Map vetted candidates to orchestration, billing, commerce, customer acquisition and operations capabilities.
- [ ] Identify overlaps, dependency chains, license conflicts and integration effort.
- [ ] Prepare integration plans only; GRRI does not automatically deploy or transact.

## Phase 5 — Scale — GATED BY QUALITY

- [ ] Increase pages per query only after false-positive, recall, deduplication and rate-limit reviews.
- [ ] Add query rotation/date windows when measurable recall gains justify it.
- [ ] Migrate storage or add a searchable UI only when repository scale warrants it.

## Acceptance criteria

- Tests pass before any discovery scan.
- Search provenance and errors are recorded.
- JSONL, CSV, category indexes, reports and state update together.
- README verified + pending + unavailable reconciles exactly to catalogue total.
- Raw README hash backlog and classifier-refresh backlog remain separate.
- Only current-version, full-byte-verified records enter the candidate shortlist.
- Actual revenue and net-profit verification are never auto-promoted.
- No discovered repository code is executed.


## Phase 2B — Parallel revenue ecosystem intelligence — ACTIVE

- [x] Define the modular business architecture: demand and leads, CRM, offer/catalogue, order/subscription, billing, payment adapters, settlement, fulfilment, support/retention, revenue ledger and analytics.
- [x] Define the plug-in lifecycle: DISCOVERED → README_VERIFIED → STATIC_AUDIT_COMPLETE → LICENSE_CLEARED → DEPENDENCY_REPRODUCIBLE → ISOLATED_TESTED → CONTRACT_TESTED → ECONOMICALLY_VALIDATED → PRODUCTION_APPROVED → LIVE_RECONCILED.
- [x] Create [Ecosystem Blueprint](ECOSYSTEM_BLUEPRINT.md) with revenue pathways, event contracts, integration sequence and unit economics.
- [x] Create machine-readable [Repository Integration Registry](../data/ecosystem/repository_integration_registry.json) for per-repository roles, links, revenue paths, license/dependency risks, test status and next gates.
- [x] Static inspect Aimeos, Paymenter, Dokan, Twenty and n8n; confirm three API Evangelist third-party profile repositories for exclusion.
- [x] Verify Run #31 success and capture its artifact, digest, metrics and scan provenance in the registry.
- [ ] Merge classifier v2.2 and 3 new tests; verify v2.2 in the next scan.
- [ ] Complete deeper static source, license, dependency, CI and test inventory for each shortlisted repository.
- [ ] Discover commercially compatible workflow orchestration and India-compatible payment adapters; audit official terms, settlement, refund and webhook behavior.
- [ ] Select one marketplace stack only after comparative evidence (Aimeos OR Dokan, not both as order masters).
- [ ] Choose the first B2B paid service offer using real buyer evidence, price, delivery cost and acceptance criteria.
- [ ] Run candidate project tests only after static/security/license/dependency gates in disposable isolated environments with synthetic data and no production credentials.
- [ ] Build one thin vertical slice and contract-test webhook signatures, idempotency, retries, replay safety, refunds and settlement reconciliation.
- [ ] Require positive contribution after processing fees, refunds, supplier/fulfilment, hosting/API, acquisition, support and tax before scaling.

## Phase 2B architecture guardrails

- Discovery candidates never auto-promote to integration-ready.
- One bounded context owns each canonical entity; external IDs are mapped to internal immutable IDs.
- Integrate with versioned REST/OpenAPI contracts and signed, idempotent events/webhooks.
- Keep transactional outbox/inbox, correlation IDs, retry/dead-letter handling, audit logs and rollback path.
- Provider settlement and ledger reconciliation, not payment redirects/order status, are the cash truth.
- Keep trading/DeFi segregated from the core operating business with separate risk approval.
- No all-at-once integration: first vertical slice is lead/CRM → offer/quote → invoice/payment adapter → fulfilment → ledger.


## Phase 2B-002 expanded audit decisions

- [x] Static inspect Dolibarr and its GPL/dependency/trademark inventory.
- [x] Static inspect ERPNext manifest, GPL license and MariaDB CI workflow.
- [x] Inspect Chatwoot MIT/Enterprise license split, Ruby/JS dependency manifests and test scripts.
- [x] Inspect Activepieces MIT/Enterprise split, Bun lockfile and test scripts.
- [x] Inspect Kestra Apache-2.0 root license and Java 25 Gradle build profile.
- [x] Inspect Cashfree PHP SDK settlement/reconciliation/webhook signature surfaces and test files.
- [x] Inspect Razorpay PHP SDK settlement/refund/webhook signature surfaces and unit-test files.
- [ ] Compare ERPNext vs Dolibarr against the actual first business vertical and operating model; select only one finance/stock master.
- [ ] Audit Chatwoot channel provider terms, data protection, webhook authentication and enterprise directory boundaries.
- [ ] Select Activepieces Community vs Kestra after building a synthetic workflow matrix; avoid n8n commercial assumptions until license is cleared.
- [ ] Complete Cashfree/Razorpay current SDK/API compatibility, merchant KYC, current fees, refunds/disputes, payout SLA and sandbox test verification.
- [ ] Audit dependency SBOMs and upstream release/maintenance/advisory history for every candidate before isolated execution.


## Phase 2B analytics and demand-generation work

- [x] Static inspect Apache Superset license, Python manifest, pinned requirements and Python unit-test CI.
- [x] Static inspect Listmonk AGPLv3 license, Go module/sums and selected Go unit-test files.
- [ ] Implement a read-only curated analytics layer and select BI only after a paid reporting use case is confirmed.
- [ ] Audit every Listmonk sending provider, sender domain authentication, consent source, unsubscribe/suppression, bounce/complaint and legal basis before sending customer email.
- [ ] Tie campaign attribution to CRM and provider-settled orders; never book opens/clicks as revenue.


## Phase 2B-003 — Run #33 v2.2 and ecosystem audit — VERIFIED CHECKPOINT

- [x] Merge v2.2 third-party API profile classifier and three regression tests.
- [x] Add classifier-version provenance to generated summary and historical-report queue test.
- [x] Verify Run #33 with classifier `2.2-third-party-api-profile-gated`.
- [x] Verify 49/49 GRRI scanner tests pass.
- [x] Verify 132 search passes, 4,722 unique repositories observed, 1,500 README analyses, zero search errors.
- [x] Verify 16,040 catalogue records and publish artifact `17107299125` with SHA-256.
- [x] Verify generated data commit `32405ba986277615933cfb27ab5d2200b9f14a75` on main.
- [x] Publish 17-record ecosystem registry: 14 software/component candidates + 3 manually reviewed API profile exclusions.
- [x] Complete initial static checks across commerce, CRM, billing, ERP, support, orchestration, payment adapters, analytics and email lifecycle.
- [ ] Fix scan-state completion timestamp semantics: scanner currently stamps `last_scan_completed_at` at scan start; use actual end-of-run time in a follow-up scanner patch.
- [ ] Prioritize a smaller audit cohort from 1,464 current README-verified leads and 3,924 metadata leads.
- [ ] Complete file-level license and dependency SBOM/source/CI/test/security review of all 14 registry components.
- [ ] Confirm buyer segment and validate a paid Lead-to-Cash / Quote-to-Payment service offer with real evidence.
- [ ] Compare alternatives and select one ERP, commerce/order, orchestrator and payment gateway.
- [ ] Run candidate tests only after static/license/dependency/security gates in disposable isolated environments.
- [ ] Build one synthetic-data vertical slice and contract-test payment signatures, webhook idempotency, fulfilment, refunds and settlement reconciliation.
- [ ] Start a customer pilot only with explicit approval, an accepted delivery scope and provider-authoritative cash evidence.

## Current prioritization rule

Do not add every catalogue candidate to the live architecture. Score audit intake candidates by: (1) direct buyer pain and willingness-to-pay evidence, (2) revenue path clarity, (3) license and distribution rights, (4) maintenance/security/CI quality, (5) dependency reproducibility, (6) time-to-first-customer, and (7) positive contribution margin potential. A repository earns integration only after all applicable promotion states in the Ecosystem Blueprint.


## Phase 2B-003 — Prioritized audit intake and classifier precision — ACTIVE

- [x] Recompute the exact Run #33 shortlist from the raw JSONL artifact: 1,464.
- [x] Select 14 audit candidates from the verified shortlist and keep Aimeos/Paymenter/Dokan in a separate README-pending lane.
- [x] Inspect Recurso's billing, GSTR-1/GSTR-3B, mapper, routes, ledger invariant CI and residency guard source.
- [x] Record Recurso's outstanding CA/GSTN, ITC/CDNUR, network-egress, currency and NIC CancelIRN gaps.
- [x] Inspect commerce/billing/provider/starter/ERP/lead-gen candidates: Saleor, Lago, Polar, Paymug, Meteroid, Velobase, OpenOutreach, Coolify, Openlane, ERPNext, Chatwoot, Dolibarr and workflow-template portfolio.
- [x] Add human-readable and machine-readable audit intake files.
- [x] Extend integration registry to 28 records, separating a workflow-template asset from deployable software.
- [x] Stage classifier v2.3 type `WORKFLOW_TEMPLATE_COLLECTION` and two regression tests.
- [ ] Merge v2.3 and verify the next scan; until then Run #33 v2.2 remains latest verified.
- [ ] Continue v2.2 README hash and classifier refresh queues (9,940 hash pending; 4,426 classification refresh).
- [ ] Re-verify README/license/current classifier for Aimeos, Paymenter, Dokan, Twenty and Listmonk.
- [ ] Complete Recurso independent CA/GSTN, egress, currency, webhook and NIC cancellation diligence.
- [ ] Complete file-level/transitive license, SBOM, security and CI/test audit for P0/P1 components.
- [ ] Validate a real paid B2B Lead-to-Cash offer before deploying any broad stack.
- [ ] Run candidate tests only after license, security and reproducibility gates, in isolated synthetic-data environments.
- [ ] Build one thin vertical slice and reconcile provider settlement, refunds, fees and contribution economics.
