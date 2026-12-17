# India-Compatible Paymenter Gateway Adapter — Security and Contract Specification

**Checkpoint:** GRRI-PHASE-2-004  
**Date:** 17 December 2026  
**Status:** DESIGN SPECIFICATION; NOT IMPLEMENTED OR PRODUCTION APPROVED  
**Target:** Paymenter v1.x / current inspected Paymenter master  
**Candidate providers:** Cashfree PG and Razorpay  
**Official SDKs already registered for diligence:** `cashfree/cashfree-pg-sdk-php`, `razorpay/razorpay-php`.

## 1. Decision and scope

Paymenter may remain the specialist hosting plan, invoice and provisioning layer. Its inspected first-party Stripe, PayPal and Mollie adapters do not establish an India-domestic payment path. Two Paymenter-specific community adapters were found, but both are stale, small, explicitly marked for Paymenter v1.x and fail multiple production gates.

**Decision: rebuild the India gateway adapter against the current Paymenter extension contract. Do not deploy either community adapter unchanged.**

The first implementation should choose one provider for one live merchant account after KYC and sandbox validation. Cashfree and Razorpay may both be implemented as separate adapters, but should share the same internal payment-event and refund abstractions.

Out of scope: autonomous fund movement, payouts, lending, wallet custody, or treating a provider callback as proof of bank settlement.

## 2. Evidence on the two community adapters

### Cashfree Paymenter

- Repository: [sarthakjainxyz/Cashfree-Paymenter](https://github.com/sarthakjainxyz/Cashfree-Paymenter)
- GitHub repository ID: `775812704`.
- Last push: 11 April 2025; 4 stars; 2 forks; 8 tracked files; no CI workflow or test directory observed.
- README claims Paymenter v1.x compatibility.
- MIT LICENSE inspected.
- README SHA/blob: `1005982a1646209cb0c6349f34df67a995367857`; source `Cashfree.php`: `02cc0b4ce27f518d061646e403be5ef0f6fc1bba`; route: `281d981cca69f5eb1d0b9fec5f21788c684ab787`.
- Uses raw request body plus Cashfree webhook timestamp and HMAC-SHA256/Base64 verification. However, compares with ordinary `!==`, has no durable event-ID inbox or freshness policy, and does not use the provider payment ID as its stored transaction ID.
- It records `order_amount` using `order_id` as transaction ID. It does not explicitly reconcile the paid payment entity's amount/currency with the local invoice before calling `addPayment`.
- Secret fields do not set Paymenter's `encrypted => true`; the current Paymenter settings writer defaults missing encryption metadata to false.
- Route does not mirror the explicit `PreventRequestForgery` middleware removal seen in Paymenter's built-in Stripe/Mollie webhook routes. Must verify route middleware and delivery in an isolated test.
- No refund implementation, provider refund state or test coverage.

### Razorpay Paymenter

- Repository: [sarthakjainxyz/Razorpay-Paymenter](https://github.com/sarthakjainxyz/Razorpay-Paymenter)
- GitHub repository ID: `776042083`.
- Last push: 10 April 2025; 2 stars; 1 fork; 8 tracked files; no CI workflow or test directory observed.
- README claims Paymenter v1.x compatibility.
- MIT LICENSE inspected.
- README SHA/blob: `313ecbcf02e0a482a816f0f30aa1345ae45c6037`; source `Razorpay.php`: `074689882ac91b5172f95f523a3029aa9bbce38a`; route: `d0f8758f4ab2ec265a69a158b728c35a0d924168`.
- Uses HMAC-SHA256 over raw webhook bytes but ordinary `!==` comparison; no durable `x-razorpay-event-id` deduplication.
- Webhook reads payment entity ID but records order amount from the order entity. It does not explicitly verify the local invoice amount/currency or compare captured amount with the expected balance.
- Secret fields do not set Paymenter's `encrypted => true`; current Paymenter settings writer defaults missing encryption metadata to false.
- Route does not mirror the explicit `PreventRequestForgery` removal seen in Paymenter's built-in Stripe/Mollie webhook routes. Must verify route middleware and delivery in an isolated test.
- No refund implementation, provider refund state or test coverage.

### Shared base-class constraint

Paymenter's current gateway base class defaults `supportsRefunds()` to false and `refund()` to an exception. Neither community adapter overrides these methods. They must not be treated as refund-capable implementations.

## 3. Required target architecture

```text
Customer checkout
      |
      v
Paymenter invoice + server-calculated amount/currency
      |
      v
PaymentAttempt (local immutable ID, invoice, provider, env, amount)
      |
      +--> Cashfree order / Razorpay order
      |
      v
Provider checkout (browser is not the payment authority)
      |
      v
Signed webhook endpoint (raw body preserved; CSRF explicitly handled)
      |
      v
Signature + timestamp + provider-account verification
      |
      v
Durable Webhook Inbox (unique provider/env/event ID)
      |
      v
Async idempotent event processor
      |
      +--> Fetch provider entity when required
      +--> Match provider order/payment to local attempt
      +--> Check state, currency, exact amount, invoice and merchant
      |
      v
Payment transaction ledger (provider payment ID, not only order ID)
      |
      v
Invoice settlement state machine
      |
      v
Provisioning outbox --> service create/renew --> completion reconciliation

Refund request --> immutable RefundAttempt --> provider API
             --> provider refund ID/status --> webhook/poll reconciliation
             --> local refunded_amount only on confirmed provider state

Provider settlement report --> fees/refunds/payout ledger --> bank reconciliation
```

## 4. Non-negotiable implementation requirements

### A. Secrets and configuration

- Every API secret, webhook secret and test secret must be declared with `encrypted => true` in Paymenter gateway configuration.
- Test and production credentials, event inboxes and payment attempts must be isolated by environment.
- Never expose secret material to checkout JavaScript or logs. Redact request/response headers and rotate webhook secrets safely.
- Configuration save/readback tests must prove encrypted storage behavior, not merely the UI masking.

### B. Checkout and payment identity

- Calculate amount due on the server in integer minor units. Never trust browser amounts or redirect query values.
- Persist an immutable local `payment_attempt_id` before the provider request.
- Persist provider order ID and provider payment/capture ID separately. Order IDs are correlation identifiers, not substitutes for a payment entity ID.
- Refuse checkout for cancelled/paid invoices or zero/negative amount due; define partial-payment rules explicitly.
- Confirm the provider's captured/paid state, amount and currency before invoice mutation or fulfilment.

### C. Webhook security and idempotency

- Preserve exact raw request bytes for signature verification.
- Use provider-specific signature construction and constant-time equality (`hash_equals`); never verify a re-encoded JSON object.
- Validate timestamp freshness where the provider contract supplies a timestamp. Apply an explicit clock-skew window and secret-rotation policy.
- Explicitly remove CSRF middleware only on the provider webhook route; do not disable CSRF globally.
- Persist verified event ID with a database unique constraint scoped by provider account and environment. Razorpay's `x-razorpay-event-id` must be recorded.
- Acknowledge only after the event is durably accepted. Queue processing separately; retry safely after worker failure.
- Event-level deduplication is not enough: enforce one-time business effects, and make payment-state transitions monotonic. A stale `authorized` event must not regress a captured payment.
- If event contents are insufficient, fetch the provider's authoritative payment/order state before committing.

### D. Refunds

- Model each refund as an immutable operation with a locally generated operation ID, requested amount, provider reference, provider refund ID, state and timestamps.
- Never hold a database transaction/row lock open during a network request to a payment provider.
- Commit the refund intent first, call the provider outside the transaction, then persist provider response and reconcile asynchronously.
- Reuse the provider's documented idempotency key for the same refund operation where supported. Persist the key and exact request body before sending.
- For providers without a documented retry-safe key, an ambiguous timeout must enter `UNKNOWN_REQUIRES_PROVIDER_LOOKUP`; do not blindly submit another refund.
- Do not increment local `refunded_amount` merely because a request was accepted. Reconcile provider refund status and amount first.
- Enforce cumulative refunds <= captured amount minus already confirmed refunds. Test concurrent requests and partial refunds.

### E. Settlement and revenue ledger

- Paymenter invoice revenue is not cash settlement. Store provider fee, refund, chargeback/dispute, payout/settlement ID, currency and net amount separately.
- Reconcile provider payout/settlement reports to bank credits before marking collected proceeds as independently verified revenue.
- Do not treat a redirect, order-created event, authorized payment or refund-request acknowledgement as final cash movement.

### F. Service provisioning

- Separate `PAYMENT_CONFIRMED`, `PROVISIONING`, `ACTIVE`, `PROVISIONING_FAILED`, `SUSPENDED` and `TERMINATED`.
- Do not set service active merely because a provisioning job was dispatched. Mark active only after a successful provider/server adapter result.
- Add a durable outbox, retry/backoff, dead-letter queue, idempotent provisioning operation key and operator reconciliation screen.
- Duplicate payment events must not create duplicate hosting resources or extend a service twice.

## 5. Minimum contract-test matrix

| Test | Required result |
|---|---|
| Correct signature + raw body | Accepted once |
| Modified body, wrong secret, malformed signature | Rejected; no ledger mutation |
| Missing/invalid/stale timestamp where applicable | Rejected or quarantined |
| Duplicate event, sequential and concurrent | One event receipt and one business effect |
| Same payment represented by different event types | Monotonic state; no duplicate transaction/fulfilment |
| Payment ID/order ID mismatch | Quarantined |
| Invoice ID missing, stale or belongs to another account | Rejected |
| Amount/currency mismatch | Rejected; invoice remains unpaid |
| Partial payment | Correct outstanding balance |
| Overpayment | Explicit credit policy; never silently mark exact settlement |
| Provider timeout after create/refund | Unknown state reconciled by lookup; no blind second operation |
| Partial and full refunds | Cumulative confirmed refunds stay within captured amount |
| Duplicate refund request | Same provider operation/key; no second refund |
| Refund pending/failed | Local ledger reflects provider status, not optimistic success |
| CSRF route test | Provider webhook works without disabling browser-session CSRF globally |
| Secret storage | API/webhook secrets encrypted at rest and redacted from logs |
| Provisioning failure/retry | Invoice remains paid; service remains provisioning/failed until success |
| Fee/payout reconciliation | Net provider settlement matches provider report and bank credit |

## 6. Acceptance gates

1. Pin the exact Paymenter release/commit and prove compatibility with its extension API.
2. Complete full license/SBOM and security review of the official PHP SDK and transitive dependencies.
3. Complete adapter code review and all unit/contract tests with synthetic data.
4. Use sandbox credentials only for provider integration tests; verify signatures, event retries, idempotency, refunds and settlement reports.
5. Obtain merchant KYC and written provider approval for the intended business model, currencies and payment methods.
6. Reconcile at least one sandbox-to-production controlled transaction with provider settlement and bank statement before production approval.
7. Keep production approval at zero until every gate has evidence and a named operator/rollback owner.

## 7. Official provider engineering references

- Cashfree webhook verification: https://www.cashfree.com/devstudio/preview/pg/tools/webhookVerification
- Cashfree PHP payment/webhook integration guidance: https://www.cashfree.com/blog/payment-gateway-integration-in-php/
- Razorpay webhook signature, retry, event ID and refund-idempotency guidance: https://razorpay.com/blog/payment-gateway-webhooks-india/
- Razorpay security checklist: https://security.razorpay.com/security/checklist/

## 8. Execution boundary

This document is a design and acceptance specification only. The two community repositories have been statically inspected; neither was installed or executed. No Paymenter source was changed, no dependencies were installed, no merchant credentials were used, and no payment/refund was attempted.

**Current recommendation:** use the community adapter repositories as review references only. Build a hardened adapter to this specification after the provider/source/dependency gates and catalogue-scale work are scheduled. Do not promote either community implementation to production.
