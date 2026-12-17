# Recurso — Phase 2B-004 Expanded Static Audit

**Checkpoint:** GRRI-PHASE-2-004  
**Audit date:** 17 December 2026  
**Candidate:** [recurso-dev/recurso](https://github.com/recurso-dev/recurso)  
**Source revision inspected:** `f3eb050ff6d811031708d1da632dd631b9ade37b` (main; commit date 2 December 2026; repository `pushed_at` metadata verified as `2026-12-11T06:25:55Z`)  
**License declared:** MIT  
**Catalogue evidence:** Run #34 / classifier v2.3; the repository remains a README-qualified candidate with self-reported revenue evidence only.  
**Decision:** **P0 CONDITIONAL INDIA BILLING CORE — HOLD FOR STATUTORY, CURRENCY AND MONEY-INTEGRITY GATES.**

This is a source-level research audit. No source code, build, dependency, database migration, candidate test suite, live API call or payment was executed.

## 1. Updated findings versus the previous audit

An earlier note said currency exponent coverage and 3-decimal arithmetic needed review. That broad gap is now superseded: current `internal/core/domain/currency.go` implements exponent-aware helpers for zero-, two- and three-decimal currencies.

The current issue is different and more material: **currency exponent support exists, but the India GST mapper and general-ledger posting path do not enforce the required currency boundary.** The GST mapper still converts raw values with `float64(paise)/100`, and the GSTR-1 database query does not select or filter invoice currency.

## 2. Findings

### P1 — GSTR exports can treat non-INR invoice minor units as INR

**Evidence**
- `internal/adapter/db/invoice_repository.go`, source SHA `3bdefca264f48f9d47956b75cad7a340cf748a21`: `GetGSTR1Invoices` selects invoice number, dates, GSTIN/place-of-supply, subtotal/tax split and HSN, but does not select `i.currency` and does not constrain it to INR.
- `internal/service/gstr1_gov.go`, SHA `845a609e5b64ba99187d7a317ad5be9e29f65716`: `rupees(paise)` is hardcoded to `float64(paise) / 100.0`.
- The GSTR-1 model carries no currency field. The GSTR-3B database/build path similarly consumes amounts without an explicit currency assertion at this boundary.
- `internal/core/domain/invoice.go` contains `Currency`, `ExchangeRate`, `BaseCurrencyTotal` and `BaseCurrency`, but a repository-wide code search for `BaseCurrencyTotal` / `base_currency_total` found only the domain declaration and migration; the current invoice-generation and posting paths inspected do not populate or consume a translated amount.
- `docs/decisions/ADR-010-multi-currency-general-ledger.md` explicitly says foreign-currency documents are supported.

**Test-coverage note:** the PostgreSQL GSTR-1 integration test `internal/adapter/db/gstr1_export_pg_test.go` seeds invoice and credit-note rows with currency fixed to `INR` and does not include a foreign-currency negative fixture. It skips when `TEST_DATABASE_URL` is not set. The existing fixture therefore does not prove that non-INR rows are excluded or converted.

**Risk**  
A non-INR invoice included in an India GST period can be converted by the mapper as if its minor units were INR paise. The exported GSTN amounts may therefore be incorrectly represented.

**Required gate**  
Choose and enforce one of:
1. reject/hold any non-INR invoice from GSTR-1/GSTR-3B unless a documented statutory conversion basis, rate/date and converted INR amount are present; or
2. calculate and persist the required INR values with auditable exchange-rate provenance and use those values in the return builder.

Add tests containing INR, JPY and KWD invoices so a non-INR document can never silently enter an INR return.

### P1 — CDNUR (unregistered credit/debit notes) is explicitly omitted

**Evidence**
- `internal/core/domain/gstr1.go`, SHA `a85331629ff60c2e28c54455ced0f7556b6c0989`, models CDNR (registered recipients) only.
- `internal/service/gstr1.go`, SHA `4981ce76f172544d5426c5c42ba718fc2b49a6c7`, skips credit notes for unregistered buyers; the code comment identifies this as CDNUR and says it is not handled in v1.
- `internal/service/gstr1_test.go`, SHA `466e3502a367b3634e0d8ca4595296b85f852d75`, explicitly tests that an unregistered-buyer note is skipped.
- `internal/service/gstr1_gov.go` has no `cdnur` field or mapper.
- The current GST Portal GSTR-1 user guide documents Table 9B for credit/debit notes and refund vouchers issued to unregistered persons and exports.

**Risk**  
The return-ready label would be misleading for a business that issues unregistered-recipient credit/debit notes. The missing records can cause GSTR-1 and other return calculations to diverge.

**Test-coverage note:** `internal/service/gstr1_test.go` explicitly asserts that an unregistered-recipient credit note is skipped; the SQL export integration test only seeds a registered-recipient refund note. This is a known, tested exclusion, not an untested accidental omission.

**Required gate**  
Implement CDNUR categories (including the correct B2CL/export note types), source them from the credit-note repository, add fixture tests and reconcile GSTR-1 with GSTR-3B.

### P1 — GSTR-3B ITC is a placeholder, not computed input credit

**Evidence**
- `internal/service/gstr3b_gov.go`, SHA `ad57fd790bed5eef8bbe880583b778830d911fb0`, emits zero-valued `itc_elg.itc_net` fields.
- `internal/service/gstr3b.go`, SHA `69e671aca4b03c9f9100ef84f7e1f1165867c5c2`, builds outward-supply and refund/credit-note values but no purchase-side ITC source model was found in the inspected path.
- `internal/service/gstr3b_test.go`, SHA `3441f01687f4f373d62b3a5c24255e05cfb3e421`, expects the ITC schema to serialize as zero values.

**Risk**  
A GSTR-3B export cannot be considered a complete return computation when eligible/ineligible input-credit data is not modelled. Zero is not a substitute for absent purchase-register data.

**Required gate**  
Add purchase-side bill/ITC ingestion, reconciliation and eligibility classification; keep the ITC section explicitly marked incomplete until source records and CA review exist.

### P1 — NIC CancelIRN is a no-op, but the service records cancellation success

**Evidence**
- `internal/adapter/gsp/nic.go`, SHA `4816526d2bc765e1d3da26954441be0f54b934d5`: `NICAdapter.CancelIRN` logs the IRN/reason and returns `nil`; it does not call the NIC/IRP Cancel API.
- `internal/service/einvoice.go`, SHA `fbcb9c92d7bbfd6e9fe9db5d4b139626c2afad7f`: `CancelEInvoice` calls `gspAdapter.CancelIRN`; if it returns nil, it changes the local invoice `EInvoiceStatus` to `CANCELLED` and persists it.
- `internal/service/einvoice_test.go`, SHA `f90c91fe063f1c696144b20da4a206e416f05a07`, tests service success through its mock GSP adapter; it does not prove the real NIC adapter cancels remotely.
- GSTN's published FAQ says cancellation must be submitted through the Cancel API within 24 hours of reporting to IRP and is not permitted while a linked e-way bill is active or verified.

**Test-coverage note:** `internal/service/einvoice_test.go` tests the service against a mock GSP that returns nil for cancellation. Its within-window fixture sets `CreatedAt` and `AckDate` to approximately the same time, so it does not expose the incorrect time base. There is no inspected integration test asserting a real NIC Cancel API response.

**Risk**  
The local application can state that an e-invoice was cancelled while the IRP still has an active IRN. That can create a direct mismatch between local accounting records and the government system.

**Required gate**  
Implement the tenant-bound authenticated NIC Cancel API; verify any connected e-way bill state; propagate remote errors; verify the IRP response/status before marking the local record cancelled. Until then, disable cancellation or report it as unsupported — never return success.

### P1 — Functional-currency boundary is documented but not enforced in posting

**Evidence**
- `docs/decisions/ADR-010-multi-currency-general-ledger.md`, SHA `44b78583404f41d1b37c58fdca965e69e36c24f8`, explicitly states ledger accounts are keyed by tenant/entity and account code, not currency; the ledger can mix USD and JPY minor units into a single account balance. The ADR acknowledges that such a balance is semantically meaningless and says an enforcement guard is a follow-up, not implemented.
- `internal/service/ledger.go`, SHA `e86b408fee1ba20596a1627a584972c31509ca1e`: `RecordInvoice` posts `invoice.Total` directly and has no visible validation that `invoice.Currency` matches the functional currency of the tenant/entity books.
- `internal/core/domain/ledger.go`, SHA `5912b4306693e5dac90f74cbb4501e3c6c3b316b`: ledger transactions do not carry a currency; account currency is metadata while account identity is code/entity based.
- The randomized ledger test includes a JPY wallet posting alongside USD operations and asserts arithmetic double-entry equality, not functional-currency isolation.

**Risk**  
The debit/credit sums can balance while the account balance and trial balance mix incomparable minor units. This is not a reconciliation imbalance; it is a reporting/unit-of-measure integrity issue that contradicts the accepted single-functional-currency boundary.

**Required gate**  
Enforce one functional currency per tenant/entity ledger at every posting boundary, or translate foreign documents to functional-currency minor units before posting with stored rate/date/provenance. Add a negative test proving a foreign-currency posting cannot enter a different-currency book unconverted.

### P2 — Inbound webhook deduplication is check-then-mark, not an atomic claim

**Evidence**
- `internal/adapter/handler/webhook.go`: `alreadyProcessed` performs `WasProcessed`; handlers execute; `markProcessed` is called after processing.
- `internal/adapter/db/inbound_webhook_repository.go`, SHA `99adcaa1285865b46ff6b1ee20425f33eb28ac7b`: the repository performs SELECT EXISTS followed later by INSERT ... ON CONFLICT DO NOTHING.
- `internal/adapter/handler/webhook_dedup_test.go`, SHA `2479ab1d998b308b7dff68b9aa859711ca88f822`, tests sequential duplicate delivery, not simultaneous concurrent deliveries.
- Stripe's `invoice.payment_failed` handler can update invoice status, record dunning failure, trigger a dunning campaign and send a payment-failed notification before the event is marked processed.
- Razorpay's `X-Razorpay-Event-Id` is outside the HMAC-signed body; body-hash fallback is used only when the header is absent.

**Risk**  
Two concurrent copies of the same event can both observe “not processed” and execute side effects before one insert wins. A replay with the same signed body but a modified, non-HMAC-bound Razorpay event-ID header can also change the dedup key.

**Required gate**  
Use an atomic inbox claim/lease with a unique key before side effects, persist both provider event ID and signed-body digest, support retryable processing states, and add concurrency/replay/header-mutation tests. Keep payment and fulfilment state transitions independently idempotent.

### P2 — E-invoice cancellation window uses invoice creation time, not IRP acknowledgement time

**Evidence**
- `internal/service/einvoice.go` has an `AckDate` field available, but the cancellation-window check calculates `time.Since(invoice.CreatedAt)`.
- The GSTN FAQ defines the 24-hour cancellation window from the time the invoice is reported to IRP, not the local invoice creation timestamp.

**Risk**  
If IRN generation is delayed by retries or an operator queues an invoice before reporting, the application can reject a valid cancellation too early. The remote CancelIRN no-op remains the more severe blocker above.

**Required gate**  
Parse and validate IRP acknowledgement/generation timestamp with timezone handling, enforce the official 24-hour boundary, and reconcile e-way-bill status before enabling the operation.

### P2 — Official GSTN schema/offline-tool validation and CA sign-off are not evidenced

The GSTR mapper contains an explicit code comment that validation against the GSTN schema / Returns Offline Tool is the objective format gate. Unit tests compare a locally authored JSON shape; they do not establish acceptance by the official schema/offline tool. Independent CA sign-off is not evidenced.

**Required gate**  
Validate representative files against the current GSTN published request schema and Returns Offline Tool, including empty/zero, B2B, B2CS, registered/unregistered credit notes, exports, HSN/UQC and multi-entity cases. Obtain a Chartered Accountant's review before filing.

### P2 — Self-hosted residency controls have unit evidence, but no network-level proof

The self-hosted mode code/documentation disables selected telemetry, accounting SaaS sync and external tax-provider paths; a focused egress-guard unit test exists. A network-level allow-list/deny-list test in the actual deployment network was not performed in this audit. Only the configured GSP/IRP endpoint should be allowed where required.

## 3. Positive evidence

- MIT source license declared.
- Current currency helpers handle zero-, two- and three-decimal currency exponents.
- CI workflow configures PostgreSQL and Redis, migration up/down/up, `go test -race`, coverage and a non-skipped randomized ledger invariant test.
- Tenant-aware route scoping and BYO webhook tenant-binding checks exist.
- Stripe webhook signature verification and Razorpay HMAC verification use constant-time comparison.
- Razorpay has event ID plus body-hash fallback, although its event claiming remains non-atomic.
- Self-hosted residency mode has explicit code guards and focused unit tests.

## 4. CI / test boundary

The CI configuration at `.github/workflows/ci.yml` declares PostgreSQL 15 and Redis 7, migration round-trip checks, race-enabled tests, an explicit non-skipped randomized ledger test, OpenAPI route drift and a coverage floor. This audit did **not** execute the candidate test suite and did not verify a fresh CI run at the inspected source revision. A configured workflow is not evidence that the latest source has passed it.

## 5. Source evidence index

| Area | Path | SHA |
|---|---|---|
| Currency | `internal/core/domain/currency.go` | `2f4c85adbd86749bc13eff99a86b7f64b1c87a45` |
| Invoice domain | `internal/core/domain/invoice.go` | `22a1d85236deffa733421152018849d7b7464d5d` |
| Ledger domain | `internal/core/domain/ledger.go` | `5912b4306693e5dac90f74cbb4501e3c6c3b316b` |
| Ledger service | `internal/service/ledger.go` | `e86b408fee1ba20596a1627a584972c31509ca1e` |
| Multi-currency ADR | `docs/decisions/ADR-010-multi-currency-general-ledger.md` | `44b78583404f41d1b37c58fdca965e69e36c24f8` |
| GSTR-1 service | `internal/service/gstr1.go` | `4981ce76f172544d5426c5c42ba718fc2b49a6c7` |
| GSTR-1 mapper | `internal/service/gstr1_gov.go` | `845a609e5b64ba99187d7a317ad5be9e29f65716` |
| GSTR-1 tests | `internal/service/gstr1_test.go` | `466e3502a367b3634e0d8ca4595296b85f852d75` |
| GSTR-3B service | `internal/service/gstr3b.go` | `69e671aca4b03c9f9100ef84f7e1f1165867c5c2` |
| GSTR-3B mapper | `internal/service/gstr3b_gov.go` | `ad57fd790bed5eef8bbe880583b778830d911fb0` |
| GSTR-3B tests | `internal/service/gstr3b_test.go` | `3441f01687f4f373d62b3a5c24255e05cfb3e421` |
| GST database export | `internal/adapter/db/invoice_repository.go` | `3bdefca264f48f9d47956b75cad7a340cf748a21` |
| GST HTTP handler | `internal/adapter/handler/gst.go` | `4d83cb14c53808dab98aeda4ad9c71389bc9c238` |
| GSP NIC adapter | `internal/adapter/gsp/nic.go` | `4816526d2bc765e1d3da26954441be0f54b934d5` |
| E-invoice service | `internal/service/einvoice.go` | `fbcb9c92d7bbfd6e9fe9db5d4b139626c2afad7f` |
| E-invoice tests | `internal/service/einvoice_test.go` | `f90c91fe063f1c696144b20da4a206e416f05a07` |
| Webhook handler | `internal/adapter/handler/webhook.go` | current source inspected |
| Stripe webhook | `internal/adapter/handler/webhook_stripe.go` | `45bca2bac9ceaee53e98ccfd5d2f793f2f904656` |
| Razorpay webhook | `internal/adapter/handler/webhook_razorpay.go` | `ef423eaba473f71e7ff3a877bc108c2d50072692` |
| Webhook dedup repository | `internal/adapter/db/inbound_webhook_repository.go` | `99adcaa1285865b46ff6b1ee20425f33eb28ac7b` |
| Webhook dedup tests | `internal/adapter/handler/webhook_dedup_test.go` | `2479ab1d998b308b7dff68b9aa859711ca88f822` |
| Residency documentation | `docs/india-data-residency.md` | `be6021a18649f2910c5a2cd485a8e2ecd6b009ad` |
| CI workflow | `.github/workflows/ci.yml` | `3144913281b0c8791611c3f6389c2344755b4533` |

## 6. Decision and next gates

Recurso remains the strongest candidate in the curated set for India-first billing and subscription implementation because its domain fit and breadth are materially better than Paymenter's hosting-only billing scope. It is **not production-approved** and cannot be used to file GST returns or operate live billing until the P1 issues below are closed with evidence.

1. Enforce INR-safe GST return input or convert non-INR documents to INR with auditable FX provenance; implement CDNUR and complete purchase-side ITC.
2. Replace the NIC CancelIRN no-op with a real tenant-configured Cancel API and verify active e-way bill state; use IRP acknowledgement time, not invoice creation time.
3. Enforce single functional currency on every ledger posting or translate before posting, with cross-currency negative tests.
4. Make inbound webhook acceptance atomic and event processing idempotent under concurrent delivery/replay.
5. Validate both GST output schemas against current official schema/offline tool and obtain CA sign-off.
6. Run deployment-level network egress tests for self-hosted residency; complete SBOM, advisory, security and reproducibility review.
7. Only after static/license/dependency/security gates, run candidate tests in a disposable environment with synthetic data and no production credentials.

**Current evidence state:** static audit expanded; candidate runtime tests = 0; production-ready Recurso integration = 0; independently verified revenue/net profit = 0/0.
