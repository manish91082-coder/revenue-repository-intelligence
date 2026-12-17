# Project Continuity — Canonical State

**Project:** GitHub Revenue Repository Intelligence (GRRI)  
**Repository:** `manish91082-coder/revenue-repository-intelligence`  
**Checkpoint:** `GRRI-PHASE-2-002`  
**Version:** `2.1.0-v2.2-ecosystem-registry`  
**Last updated:** 2026-12-17  
**Latest verified scan:** Run #33, classifier v2.2  
**Paid dependencies:** None in the default discovery scanner path  
**TinyFish:** Excluded.

## Mission lock

Discover, classify and preserve evidence about public GitHub repositories with capabilities that may directly generate revenue or materially enable revenue generation. Build a category-wise research catalogue and a separate, evidence-led integration register for downstream Mission AI / Nexus diligence.

GRRI remains a research and decision-support system. It does not operate a store, contact prospects, execute discovered code, install candidate dependencies, trade, or move money. Discovery does not imply deployment approval.

## Latest verified execution — Run #33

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

## Catalogue snapshot — Run #33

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

**Current state:** v2.2 discovery is operational and its Run #33 artefact is published to main. Ecosystem design and static audits are active; no candidate is yet approved for production and no project revenue is independently verified.


## GRRI-PHASE-2-003 — Audit intake / classifier v2.3

- Source shortlist from Run #33 has been independently reconstructed as 1,464 entries. The 14-row curated static-audit cohort is saved in `data/ecosystem/repository_audit_intake.json`; three README-pending metadata leads (Aimeos, Paymenter, Dokan) are kept separately.
- Human-readable plan: [AUDIT_INTAKE_QUEUE.md](AUDIT_INTAKE_QUEUE.md).
- Repository integration register now has 28 records: 24 software/component candidates, one workflow-template asset, three third-party API-profile exclusions.
- Recurso is P0 conditional billing candidate. Current main source has GSTR-1/GSTR-3B builder, mapper, test and API route. GSTR-3B ITC is zero without purchase-side data; GSTR-1 v1 omits CDNUR; GSTN offline-tool validation and CA review not evidenced; residency network proof not done; single-functional-currency/exponent coverage and NIC CancelIRN remain open.
- Its CI config requires Postgres/Redis, migration up/down/up, `go test -race` and a non-skipped randomized ledger invariant test, but candidate CI was inspected rather than executed.
- v2.3 adds `WORKFLOW_TEMPLATE_COLLECTION` for n8n JSON template portfolios and tests preserving the actual n8n platform as software. Branch: [grri/phase-2-audit-intake-v2.3](https://github.com/manish91082-coder/revenue-repository-intelligence/tree/grri/phase-2-audit-intake-v2.3).
- Run #33 v2.2 remains latest verified; v2.3 has not yet run in Actions.
- No candidate project code, dependencies, scripts, workflows or test suites have been executed. Production integrations remain 0 and verified revenue/profit remain 0/0.
