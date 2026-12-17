# Prioritized Repository Audit Intake

**Checkpoint:** GRRI-PHASE-2-004 · Run #36 storage stable · Aimeos/Saleor architecture delta reviewed
**Cohort origin:** Run #34 original 14 plus Aimeos as active audit candidate #15
**Current active software audit cohort:** 15 repositories (Run #34 curated 14 + Aimeos candidate #15)  
**Workflow-template asset lane:** 1 (Redsf/n8n-workflows; not deployable software)  
**Commerce decision:** Aimeos 2026.10.2 conditional primary; Saleor 3.23.51 comparator; Dokan alternative/watch-only
**Current catalogue:** Run #36 v2.3; 18,844 records; 3,958 broad classifier relevance records (not exact shortlist count)
**Cohort evolution:** Run #34 14-row baseline plus Aimeos; no production approval
**Candidate runtime tests:** 0  
**Production-approved integrations:** 0

## Exact shortlist predicate

The Run #33 cohort is historical. Run #34's v2.3 predicate returned 1,484 candidates; Run #35's raw artifact returned **2,754 / 2,754** under the eight-condition predicate. Run #36 has 18,844 records and 3,958 broad classifier relevance records; the broad relevance metric is not the exact eight-condition shortlist. The active cohort is Run #34's curated 14 plus Aimeos as audit candidate #15. Dokan remains alternative/watch-only and is not co-selected. Redsf remains a template asset. Audit admission is not production approval. The admission predicate requires:

1. Repository type `SOFTWARE_OR_INFRASTRUCTURE_PROJECT`.
2. Not a superseded owner/name identity.
3. Revenue relevance not `REFERENCE_OR_RESOURCE_DIRECTORY` or `REVIEW_REQUIRED`.
4. Score at least 18.
5. README fetched and analysed with a valid full 64-character raw-byte SHA-256.
6. Current classifier version `2.3-workflow-template-collection-gated`.
7. Analysed push revision matches pushed revision when present.

This proves discovery evidence integrity only. It does not prove source safety, legal reuse rights, runtime quality, commercial fit or earnings.

## Curated audit cohort

| Priority | Repository | Role | Decision |
|---|---|---|---|
| P0 | [recurso-dev/recurso](https://github.com/recurso-dev/recurso) | India-first SaaS billing, metering and ledger | Conditional billing core only; P1 GST INR/CDNUR/ITC, NIC CancelIRN and functional-currency gates remain open |
| P1 | [saleor/saleor](https://github.com/saleor/saleor) | Headless commerce and order API | Stable 3.23.51 comparator; API-first with PostgreSQL/Valkey/Celery and separate storefront/dashboard operations |
| P1 | [aimeos/aimeos-laravel](https://github.com/aimeos/aimeos-laravel) | Laravel-native commerce and marketplace engine | Active candidate #15; conditional primary for Laravel-centric commerce; 2026.10 LTS tag graph verified; 3 licence metadata mismatches, consuming-app lock/SBOM and India PSP adapter pending |
| P1 | [getlago/lago](https://github.com/getlago/lago) | Usage billing and subscriptions | AGPL comparison hold; not co-selected with Recurso |
| P2 | [polarsource/polar](https://github.com/polarsource/polar) | Hosted Merchant-of-Record provider | External provider only; India seller eligibility not confirmed |
| P2 | [Paymug/paymug](https://github.com/Paymug/paymug) | Digital-product storefront and subscriptions | Mixed Apache/Commercial license and Cloudflare dependency hold |
| P2 | [meteroid-oss/meteroid](https://github.com/meteroid-oss/meteroid) | Usage billing alternative | AGPL comparison only |
| P2 | [velobase/velobase-harness](https://github.com/velobase/velobase-harness) | AI SaaS starter | Boilerplate, not a financial ledger |
| P2 | [eracle/OpenOutreach](https://github.com/eracle/OpenOutreach) | B2B lead research and outreach CLI | Paid data-provider and privacy/anti-spam/human-review hold |
| P2 | [coollabsio/coolify](https://github.com/coollabsio/coolify) | Self-hosted deployment platform | Internal infrastructure option, not a revenue engine |
| P2 | [theopenlane/core](https://github.com/theopenlane/core) | B2B compliance automation | Conditional vertical-service option; broad cloud dependencies |
| P2 | [Paymenter/Paymenter](https://github.com/Paymenter/Paymenter) | Hosting subscriptions and service provisioning | Specialized only; not general marketplace or universal billing; validate provider webhooks, refunds, settlement and provisioning |
| P1 | [frappe/erpnext](https://github.com/frappe/erpnext) | ERP, finance, inventory and manufacturing | Alternative ERP to Dolibarr; GPL/release review |
| P2 | [chatwoot/chatwoot](https://github.com/chatwoot/chatwoot) | Customer support and retention | Conditional; reconcile catalogue NOASSERTION with file-level licenses |
| P1 | [Dolibarr/dolibarr](https://github.com/Dolibarr/dolibarr) | SMB ERP, CRM, invoicing and stock | Alternative ERP to ERPNext; GPL and component review |
| P3 | [Redsf/n8n-workflows](https://github.com/Redsf/n8n-workflows) | Importable workflow JSON templates | Asset-only; classifier v2.3 will separate it from deployable software |

Full IDs, Run #34 README hashes, evidence states, source-file digests, risk notes and next gates are in the [machine-readable intake](../data/ecosystem/repository_audit_intake.json).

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
- Current currency helper now implements 0/2/3 decimal exponents; this supersedes the old generic 3-decimal-support concern. The remaining blocker is the missing functional-currency enforcement at ledger posting and INR guard in GST exports.
- NIC `CancelIRN` is not merely partial: current adapter returns `nil` without calling IRP, while `EInvoiceService` persists local `CANCELLED`. This is a P1 false-success issue.
- An older India spec still says GSTR-3B is missing; current source/routes contradict that text, so documentation must be synchronized.
- The CI workflow is configured for PostgreSQL/Redis migrations, `go test -race` and a non-skipped ledger invariant, but candidate test suites were not executed and no fresh CI pass was independently verified in this audit.

## Separate workflow-template asset lane

- [Redsf/n8n-workflows](https://github.com/Redsf/n8n-workflows): classified by Run #34 as `WORKFLOW_TEMPLATE_COLLECTION`, score 17, reference/resource relevance. It remains a manual-review asset, not an executable runtime or software integration. Do not count it among the 14 software audit candidates.

## Run #35 commerce delta decision

- **Aimeos** (ID 31541210, score 57, MIT, PHP) is active audit candidate #15 and conditional Laravel-native commerce core. Four CircleCI PHP8.2–8.5/MySQL8 contexts passed; Scrutinizer errored. Ten direct plus one transitive internal Aimeos packages use `dev-master`. The library's missing lockfile does not constrain consumers; the consuming Laravel app must own the authoritative lock. P1: stable tag provenance, root lock, SBOM and locked CI.
- **Dokan** (ID 80500715, score 48, GPL-2.0-or-later) remains WordPress/Woo alternative/watch-only. E2E dispatch cancelled with five failed shards. Product assertion is stale; resubmit fixture uses admin-owned media; permission route returns 404. Stripe block-checkout mount timeout is unresolved P1 validation. Refund re-credit fix awaits green PHPUnit and idempotency/partial-refund coverage.
- **Saleor** remains a cross-stack comparator. Do not co-select two marketplace cores.

Full evidence: [AIMEOS_DOKAN_DELTA_AUDIT.md](AIMEOS_DOKAN_DELTA_AUDIT.md).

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

Run #35's workflow regression-test step succeeded; main CI Run #4 passed 62/62 GRRI scanner + storage tests. No candidate repositories, scripts, actions, packages, workflows, containers or binaries have been executed. No candidate test suites have been run. No outreach or payment was attempted.

## Paymenter: focused source audit — Phase 2B-004

**Repository:** [Paymenter/Paymenter](https://github.com/Paymenter/Paymenter)  
**Inspected source revision:** `e36ffddff4a713a9a3a9b7cfddf0eb924a275791` (master, 10 December 2026)  
**Catalogue evidence:** Run #34/v2.3; repository ID 547094968; score 67; README SHA-256 `0c3f4c016f24dec7c4fae50fd37bcf12b01e7fd68a8bc8f2cf542c275d4554c2`.  
**License:** MIT declared in `composer.json` and GitHub; LICENSE file inspected.  
**Decision:** **CONDITIONAL HOSTING-BILLING COMPONENT ONLY**. Not the general commerce master, universal billing ledger or India domestic payment core.

### Evidence confirmed

- PHP `^8.3 || ^8.4`, Laravel `^13.0`, MariaDB/MySQL production profile; CI declares PHP 8.3/8.4 with SQLite and MariaDB 11/12 matrices.
- Invoice and invoice-transaction models, invoice snapshots, adjustment/credit notes, partial payments, gateway fees and refunds are present. Transaction amount, refund and fee fields use decimal(17,2); initial transaction amount/fee schema uses decimal(17,2).
- Gateway contract supports payment, billing agreements and optional refunds. Built-in Stripe, PayPal and Mollie extensions were inspected.
- The payment helper locks the invoice and upserts by provider transaction ID within the invoice relation, helping suppress duplicate payment rows for the same invoice/provider transaction.
- On invoice settlement, service activation/renewal and server create/unsuspend jobs are triggered.

### Findings and severity

| Severity | Area | Finding | Decision impact |
|---|---|---|---|
| P1 | India provider fit | Built-in Stripe is invite-only in India and does not support local UPI/netbanking/BNPL/EMI; PayPal India cannot receive domestic payments; Mollie merchant onboarding is limited to EEA/Switzerland/UK. | No India-first domestic billing approval. Custom Cashfree/Razorpay gateway required. |
| P1 | Refund consistency | External refund API is called while a database transaction/row lock is open, then local refunded amount and credit note are updated. Inspected refund requests lack explicit provider idempotency keys and the returned provider refund status is not reconciled. | Ambiguous timeout/rollback can create provider/local divergence and duplicate-refund risk. Hold live refunds. |
| P1 | Stripe webhook replay | HMAC signature and hash_equals exist, but inspected validator has no timestamp freshness tolerance and no durable provider event-ID receipt ledger. | Add bounded timestamp checks, event dedup and replay tests. Payment-transaction upsert alone does not protect every subscription/setup side effect. |
| P1 | Mollie invoice match | Callback fetches payment from Mollie and checks paid status, then trusts metadata invoice_id and amount; inspected handler does not explicitly verify local invoice currency/amount/status before writing payment. | Add invoice existence, currency, amount, remaining balance and merchant checks. |
| P2 | Fee/settlement | Stripe retrieves balance-transaction fee; PayPal paths carry fees; Mollie path does not record a fee in the inspected flow. No authoritative payout-to-bank reconciliation was identified in this focused review. | Separate provider settlement ledger required for net revenue. |
| P2 | Provisioning | Paid-invoice flow dispatches server jobs but locally activates/extends the service; CreateJob/UnsuspendJob have one attempt and 120-second timeout. | Add provisioning state/retry/dead-letter and reconciliation before uptime commitments. |
| P2 | Tests | Inspected invoice tests cover payment totals/partials/overpayments and local refund calculations; provider refund/replay/settlement tests were not found in the inspected files. | Require gateway contract tests and synthetic sandbox validation after security/dependency gates. |

India policy evidence: [Stripe India invite-only](https://support.stripe.com/questions/stripe-accounts-are-invite-only-in-india?locale=en-GB), [Stripe supported methods in India](https://support.stripe.com/questions/supported-payment-methods-currencies-and-businesses-for-stripe-accounts-in-india?locale=en-GB), [PayPal India domestic receipt restriction](https://securepayments.paypal.com/in/cshelp/article/can-i-use-paypal-to-receive-payments-from-indian-customers-help1049), [Mollie merchant-country eligibility](https://help.mollie.com/hc/en-gb/articles/115002116105-Can-I-use-Mollie-s-services-in-my-country).

**Audit boundary:** This is focused static source review, not a full-source, dependency/SBOM, legal, security or runtime approval. No dependencies were installed, no candidate code/tests were executed, and no production credentials or payments were used. The registry stores file SHAs and detailed findings.

**Next gate:** inspect Cashfree/Razorpay-compatible custom gateway feasibility; audit provider refund idempotency and webhook event storage; complete lockfile/SBOM/security review; then execute isolated tests only after all gates pass.


## India gateway adapter references — focused static review

Two Paymenter-specific community adapters were discovered and inspected. They are not promoted into the 14-row revenue-software shortlist; they are reference integrations only.

| Repository | Last source push | Stars / forks | License | Compatibility claim | Decision |
|---|---|---:|---|---|---|
| [sarthakjainxyz/Cashfree-Paymenter](https://github.com/sarthakjainxyz/Cashfree-Paymenter) | 11 Apr 2025 | 4 / 2 | MIT | Paymenter v1.x | Reference only; rebuild required |
| [sarthakjainxyz/Razorpay-Paymenter](https://github.com/sarthakjainxyz/Razorpay-Paymenter) | 10 Apr 2025 | 2 / 1 | MIT | Paymenter v1.x | Reference only; rebuild required |

Both repositories have only eight tracked files and no test directory or CI workflow in the inspected trees. Both store API/webhook credential configuration without Paymenter's `encrypted => true` option; the current Paymenter `EditGateway` writer defaults missing encryption metadata to false. Both webhook routes also omit the explicit `PreventRequestForgery` removal seen in the inspected first-party Stripe/Mollie routes, so the route middleware must be verified. Neither adapter implements the base Gateway refund contract. Cashfree uses order ID/order amount rather than a stored payment identity and lacks local invoice amount/currency reconciliation. Razorpay does not persist the provider `x-razorpay-event-id`, does not use `hash_equals`, and lacks explicit invoice amount/currency reconciliation.

**Decision:** do not copy/deploy unchanged. Rebuild from current Paymenter extension contract and official provider APIs, using [India Gateway Adapter Specification](INDIA_GATEWAY_ADAPTER_SPEC.md). The spec requires encrypted secrets, CSRF-scoped webhook handling, event inbox/dedup, amount/currency validation, monotonic payment state, idempotent/refund-state reconciliation, provider settlement matching and provisioning outbox/retries.

Official engineering references: [Cashfree signature verification](https://www.cashfree.com/devstudio/preview/pg/tools/webhookVerification), [Cashfree PHP integration](https://www.cashfree.com/blog/payment-gateway-integration-in-php/), [Razorpay webhook event IDs and idempotency](https://razorpay.com/blog/payment-gateway-webhooks-india/), [Razorpay security checklist](https://security.razorpay.com/security/checklist/).

No candidate code or dependencies were executed or installed. No merchant credentials were used and no payment/refund was attempted.


## Recurso: expanded Phase 2B-004 source audit

The current-source review supersedes the earlier high-level note. Detailed file hashes, findings and acceptance gates are in [RECURSO_PHASE_2B_004_AUDIT.md](RECURSO_PHASE_2B_004_AUDIT.md).

| Severity | Area | Current finding | Gate |
|---|---|---|---|
| P1 | GST INR handling | GSTR-1 query does not select/filter invoice currency; government mapper hardcodes minor-units-to-rupees at /100. Foreign currency documents are supported. | Enforce INR-only return input or translate with auditable FX provenance. |
| P1 | GSTR-1 CDNUR | Unregistered credit/debit notes are explicitly skipped; no CDNUR output mapper. | Implement and reconcile CDNUR. |
| P1 | GSTR-3B ITC | Purchase-side input credit is absent; ITC net fields are emitted as zero placeholders. | Model purchases and ITC eligibility. |
| P1 | IRN cancellation | NIC adapter is a no-op returning nil; service then marks local invoice cancelled. | Implement real NIC Cancel API, e-way-bill guard and remote confirmation. |
| P1 | Functional currency | ADR-010 says the one-currency-per-book guard is a follow-up; RecordInvoice posts invoice.Total with no currency enforcement. | Enforce or translate before posting. |
| P2 | Webhook dedup | WasProcessed then process then MarkProcessed is not an atomic claim; concurrent duplicate failure events can repeat dunning/notification side effects. | Atomic inbox/lease and concurrency tests. |
| P2 | IRN cancellation clock | 24-hour check uses Invoice.CreatedAt, not IRP acknowledgement/generation time. | Use AckDate with timezone-aware validation. |
| P2 | Compliance and residency proof | Official GSTN schema/Offline Tool and CA validation not evidenced; self-host egress has unit tests but no network-level proof. | Official schema/CA and deployment egress acceptance. |

**Currency correction:** the current `CurrencyExponent` helper supports 0-, 2- and 3-decimal currencies. This is not the outstanding risk. The outstanding issue is that the GST return mapper assumes INR paise and the ledger does not enforce its documented functional-currency boundary.

Official references checked: [GST Portal GSTR-1 guide, including Table 9B CDNUR](https://tutorial.gst.gov.in/userguide/returns/Creation_of_Outward_Supplies_Return_in_GSTR-1.htm); [GSTN FAQ, including IRN cancellation through Cancel API within 24 hours and active e-way-bill restriction](https://www.gstn.org.in/faqs-category-details).


## Run #36 sharded storage stability gate — VERIFIED

[Run #36](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/50074550088) succeeded. Artifact 17126848271, SHA-256 `767691d93a9b8a09ae6841bf9f54dfd01a6f6481fa2ec8c8190a96853d4796a7`. 18,844 records, 128/128 shards, 18,844 immutable repository IDs, zero fallback identities. Shard/gzip digests and record equivalence verified; Run #35 previous generation retained; legacy monolith absent. PR #9 merged; PR CI Run #6 and main CI Run #7 passed 65/65 tests, including 14 storage tests. Full [Run #36 audit](RUN36_SHARDED_SCAN_AUDIT.md).


## Aimeos vs Saleor architecture decision — 17 December 2026

- **Conditional primary:** [Aimeos 2026.10.2](https://github.com/aimeos/aimeos-laravel/tree/2026.10.2) for a Laravel-centric commerce implementation. Its ten direct components plus one transitive base package have matching 2026.10 tags and commit refs. Three SPDX/LICENCE-header mismatches remain; consuming-app lock, SBOM, Composer audit and India PSP/ledger acceptance are not complete.
- **Comparator:** [Saleor 3.23.51](https://github.com/saleor/saleor/releases/tag/3.23.51), stable BSD-3-Clause headless GraphQL engine with committed `uv.lock`, Postgres, Valkey/Redis, Celery, and separately deployed storefront/dashboard. It has explicit payment app idempotency and refund primitives; deferred subscription webhooks are not immutable event snapshots.
- **Dokan** remains alternative/watch-only. Do not operate multiple catalogue/order masters.
- Full evaluation: [AIMEOS_SALEOR_COMMERCE_DECISION.md](AIMEOS_SALEOR_COMMERCE_DECISION.md). The 15-candidate cohort is unchanged; production approval remains 0.
