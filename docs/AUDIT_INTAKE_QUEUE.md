# Prioritized Repository Audit Intake

**Checkpoint:** GRRI-PHASE-2-003  
**Source:** Run #33, classifier v2.2, 17 December 2026  
**Curated cohort:** 14 repositories from the exact 1,464-record shortlist  
**Separate README-pending leads:** 3  
**Current catalogue:** Run #34, classifier v2.3 (17 December 2026)  
**Frozen cohort source:** Run #33, classifier v2.2; refresh against Run #34 before promotion  
**Candidate runtime tests:** 0  
**Production-approved integrations:** 0

## Exact shortlist predicate

The frozen baseline shortlist was independently recomputed from Run #33's JSONL catalogue and equals **1,464**. Run #34 has since published a v2.3 catalogue with **1,484 reported README-verified relevance candidates**. Recompute the exact Run #34 admission predicate before changing this curated cohort or promoting new leads. The admission predicate requires:

1. Repository type `SOFTWARE_OR_INFRASTRUCTURE_PROJECT`.
2. Not a superseded owner/name identity.
3. Revenue relevance not `REFERENCE_OR_RESOURCE_DIRECTORY` or `REVIEW_REQUIRED`.
4. Score at least 18.
5. README fetched and analysed with a valid full 64-character raw-byte SHA-256.
6. Current classifier version `2.2-third-party-api-profile-gated`.
7. Analysed push revision matches pushed revision when present.

This proves discovery evidence integrity only. It does not prove source safety, legal reuse rights, runtime quality, commercial fit or earnings.

## Curated audit cohort

| Priority | Repository | Role | Decision |
|---|---|---|---|
| P0 | [recurso-dev/recurso](https://github.com/recurso-dev/recurso) | India-first SaaS billing, metering and ledger | Conditional first billing core; CA/GSTN, egress and currency gates remain |
| P1 | [saleor/saleor](https://github.com/saleor/saleor) | Headless commerce and order API | Commerce alternative; heavy Python/Postgres/Valkey stack |
| P1 | [getlago/lago](https://github.com/getlago/lago) | Usage billing and subscriptions | AGPL comparison hold; not co-selected with Recurso |
| P2 | [polarsource/polar](https://github.com/polarsource/polar) | Hosted Merchant-of-Record provider | External provider only; India seller eligibility not confirmed |
| P2 | [Paymug/paymug](https://github.com/Paymug/paymug) | Digital-product storefront and subscriptions | Mixed Apache/Commercial license and Cloudflare dependency hold |
| P2 | [meteroid-oss/meteroid](https://github.com/meteroid-oss/meteroid) | Usage billing alternative | AGPL comparison only |
| P2 | [velobase/velobase-harness](https://github.com/velobase/velobase-harness) | AI SaaS starter | Boilerplate, not a financial ledger |
| P2 | [eracle/OpenOutreach](https://github.com/eracle/OpenOutreach) | B2B lead research and outreach CLI | Paid data-provider and privacy/anti-spam/human-review hold |
| P2 | [coollabsio/coolify](https://github.com/coollabsio/coolify) | Self-hosted deployment platform | Internal infrastructure option, not a revenue engine |
| P2 | [theopenlane/core](https://github.com/theopenlane/core) | B2B compliance automation | Conditional vertical-service option; broad cloud dependencies |
| P1 | [frappe/erpnext](https://github.com/frappe/erpnext) | ERP, finance, inventory and manufacturing | Alternative ERP to Dolibarr; GPL/release review |
| P2 | [chatwoot/chatwoot](https://github.com/chatwoot/chatwoot) | Customer support and retention | Conditional; reconcile catalogue NOASSERTION with file-level licenses |
| P1 | [Dolibarr/dolibarr](https://github.com/Dolibarr/dolibarr) | SMB ERP, CRM, invoicing and stock | Alternative ERP to ERPNext; GPL and component review |
| P3 | [Redsf/n8n-workflows](https://github.com/Redsf/n8n-workflows) | Importable workflow JSON templates | Asset-only; classifier v2.3 will separate it from deployable software |

Full IDs, README hashes, evidence states, source-file digests, risk notes and next gates are in the [machine-readable intake](../data/ecosystem/repository_audit_intake.json).

## Recurso: first conditional billing-core candidate

Current source inspection confirms the following exists:
- GSTR-1 and GSTR-3B service builders.
- Government-format JSON mappers.
- Authenticated `GET /v1/india/gstr1` and `GET /v1/india/gstr3b` routes.
- A PostgreSQL-backed randomized ledger-invariant test.
- CI configured for PostgreSQL/Redis, migration up/down/up round-trip, `go test -race`, and an explicit assertion that the ledger invariant test did not skip.
- `RESIDENCY_MODE=self_hosted` documentation and focused egress-guard unit tests.
- Tenant-bound webhook connection handling and inbound webhook dedup wiring.

**This is not production approval.** Important remaining gaps:
- GSTR-3B ITC rows are zero because purchase-side input-credit data is not modeled.
- GSTR-1 v1 omits unregistered credit notes (CDNUR) and records an omission count.
- GSTN Returns Offline Tool validation and independent Chartered Accountant sign-off are not evidenced.
- Residency is documented and selected egress paths have unit tests, but network-level egress proof has not been run.
- Single-functional-currency design and 3-decimal currency/recognition coverage need review.
- NIC CancelIRN is described by the repository's own evidence as partial/soft no-op.
- An older India spec still says GSTR-3B is missing; current source/routes contradict that text, so documentation must be synchronized.
- The project CI/test suite was inspected, not executed in this audit.

## Separate metadata-pending lane

These are high-fit leads but are **not** members of the current verified shortlist:

| Repository | Run #33 status | Next action |
|---|---|---|
| [aimeos/aimeos-laravel](https://github.com/aimeos/aimeos-laravel) | ID 31541210; score 36; README not attempted | Fetch/hash README; pin dev-master dependencies; compare with Saleor |
| [Paymenter/Paymenter](https://github.com/Paymenter/Paymenter) | ID 547094968; score 45; README not attempted | Fetch/hash README; audit provisioning, refunds and settlement; hosting billing only |
| [getdokan/dokan](https://github.com/getdokan/dokan) | ID 80500715; score 44; README not attempted | Fetch/hash README; inspect full GPL scope and WooCommerce compatibility |

## Architecture choice rules

- Select one billing core: Recurso is P0; Lago and Meteroid are AGPL alternatives, not additional ledgers.
- Select one storefront/order master: Saleor, Aimeos or Dokan, not several at once.
- Select one ERP/stock master: ERPNext or Dolibarr.
- Treat Paymenter as hosting/service-provisioning billing only.
- Treat Polar as a hosted MoR provider, subject to India seller and payout eligibility.
- Use an orchestration runtime only after commercial licensing and sandbox gates. Redsf/n8n-workflows is a template library, not the runtime.
- Keep CRM, support, payment adapters, ERP and revenue ledger as separate bounded contexts with versioned APIs and idempotent events.

## Execution gates

Static source audit → file-level/transitive license review → security and secrets review → dependency lock/SBOM → isolated synthetic-data tests → adapter contract tests → real buyer and price validation → settlement/refund/fee reconciliation → production approval.

Run #34 validates the GRRI scanner only (51 tests); no candidate repositories, scripts, actions, packages, workflows, containers or binaries have been executed. No candidate test suites have been run. No outreach or payment was attempted.