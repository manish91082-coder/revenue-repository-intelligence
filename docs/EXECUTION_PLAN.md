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

- [x] Define a modular revenue architecture with separate bounded contexts for lead/demand, CRM, offers/catalogue, orders/subscriptions, billing, payment adapters, settlement, fulfilment, support, ledger and analytics.
- [x] Define the repository plug-in admission lifecycle: DISCOVERED → README_VERIFIED → STATIC_AUDIT_COMPLETE → LICENSE_CLEARED → DEPENDENCY_REPRODUCIBLE → ISOLATED_TESTED → CONTRACT_TESTED → ECONOMICALLY_VALIDATED → PRODUCTION_APPROVED → LIVE_RECONCILED.
- [x] Create [Ecosystem Blueprint](ECOSYSTEM_BLUEPRINT.md) with revenue pathways, event contracts, integration sequence and economics.
- [x] Create machine-readable [Repository Integration Registry](../data/ecosystem/repository_integration_registry.json) for per-repository role, evidence, connections, risks and gate status.
- [x] Static inspect Aimeos, Paymenter, Dokan, Twenty and n8n; exclude third-party API Evangelist profile repositories from integration candidates.
- [ ] Complete deeper file-level source, license, dependency and CI/test inventory for each shortlisted repository.
- [ ] Discover a commercially compatible workflow orchestrator and India-compatible payment adapter; audit official terms, settlement, refund and webhook behavior.
- [ ] Select a single marketplace stack only after comparative prototype evidence (Aimeos OR Dokan, not both as order masters).
- [ ] Choose a first paid B2B service offer based on real buyer evidence, price, acceptance criteria and measurable fulfilment.
- [ ] Run candidate tests only after static/security/license gates in disposable isolated environments with synthetic data and no production credentials.
- [ ] Build one thin vertical slice and verify webhook signatures, idempotency, retries, replay safety, settlement and ledger reconciliation.
- [ ] Require positive contribution after refunds, payment fees, fulfillment, hosting/API, support, acquisition and tax before scaling.

## Phase 2B architecture guardrails

- Repository discovery never auto-promotes a candidate to integration-ready.
- One bounded context owns each canonical entity; external system IDs are mapped to internal immutable IDs.
- Connect through versioned REST/OpenAPI contracts and signed, idempotent webhooks/events.
- Keep a transactional outbox/inbox, retry/dead-letter handling, correlation IDs, audit logs and rollback path.
- Treat provider-authoritative settlement and reconciliation as the cash truth; order creation or payment redirect is not proof of cash.
- Keep trading/DeFi isolated from the core business workflow and require separate risk approval.
- No all-at-once integration. First vertical slice is lead/CRM → offer/quote → invoice/payment adapter → fulfilment → ledger.
