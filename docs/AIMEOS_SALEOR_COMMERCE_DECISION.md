# Aimeos 2026.10 LTS vs Saleor 3.23.51 — Commerce Architecture Decision

**Date:** 17 December 2026  
**Checkpoint:** GRRI-PHASE-2-004 / Run #36  
**Decision:** AIMEOS 2026.10 LTS = CONDITIONAL PRIMARY FOR LARAVEL-CENTRIC COMMERCE; SALEOR 3.23.51 = HEADLESS/API-FIRST COMPARATOR  
**Cohort:** unchanged at 15 active audit candidates; Dokan remains alternative/watch-only  
**Evidence boundary:** current tagged source manifests, repository files, official docs/advisories and CI definitions reviewed. No candidate code/dependencies installed or executed. No root lockfile, SBOM, live PSP, payments or merchant credentials used.

## Executive decision

Use the official Aimeos `2026.10` release family, not its mutable `master` branch, as the candidate for a Laravel-native commerce proof-of-fit. The root package `aimeos/aimeos-laravel 2026.10.2` requires its internal components through `2026.10.*`; all ten direct components and the transitive `aimeos/aimeos-base` have a corresponding 2026.10 release tag/source commit verified in this review. This removes the earlier assumption that the 11 `dev-master` development requirements must be pinned inline for a stable deployment.

Aimeos remains conditional because the actual consuming-Laravel dependency graph has not been resolved; its 2026.10 root manifest sets `minimum-stability=dev` with `prefer-stable=true`; three components have Composer SPDX-vs-LICENSE text mismatches; and an India-ready Cashfree/Razorpay integration, refund idempotency, statutory accounting and settlement ledger remain unproven.

Saleor 3.23.51 is the latest stable release verified in this comparison; its release is signed/verified and the tag carries a committed `uv.lock`. Saleor offers a stronger explicit payment-app transaction contract: transaction initialization carries an idempotency key; payment operations are delegated through permissioned apps; refund mutations are first-class. But its headless design requires operating PostgreSQL, Valkey/Redis, Celery and a separate Dashboard/storefront. Deferred subscription-webhook payloads may represent current state at worker generation time, not an immutable trigger-time event. That means an accounting ledger must consume a separate durable event/reconciliation design rather than treating Saleor webhooks as the ledger.

**Architecture direction:** Aimeos is the more economical first proof-of-fit where the wider product remains Laravel/PHP. Keep Saleor as a serious comparator if API-first/polyglot/headless architecture is explicitly required. Select one commerce/order master only; keep PSP adapter, double-entry/settlement ledger, ERP/fulfilment and GST compliance as separate bounded components.

## 1. Release and package evidence

### Aimeos 2026.10 stable release family

The root package release is `aimeos/aimeos-laravel 2026.10.2` (tag commit `b64ffddd87b0dc534b335f6fc615640a5f961d60`). It supports Laravel `^10 || ^11 || ^12 || ^13` and requires the internal Aimeos modules on the `2026.10.*` release family. Package tag commits and manifest blobs are recorded in `data/ecosystem/aimeos_dependency_pins.json`.

| Package | Stable version | Tag commit (shortened) | Composer license |
|---|---:|---|---|
| `aimeos/aimeos-laravel` | 2026.10.2 | `b64ffddd87b0` | MIT |
| `aimeos/aimeos-core` | 2026.10.6 | `1d42d32ac5f2` | LGPL-3.0-or-later |
| `aimeos/ai-laravel` | 2026.10.1 | `a1b1db0169a7` | LGPL-3.0-or-later |
| `aimeos/ai-admin-graphql` | 2026.10.4 | `adf4924d415f` | LGPL-3.0 |
| `aimeos/ai-admin-jqadm` | 2026.10.3 | `18d95fb2adf2` | LGPL-3.0-or-later |
| `aimeos/ai-admin-mcp` | 2026.10.2 | `e44730b09837` | LGPL-3.0-or-later |
| `aimeos/ai-client-html` | 2026.10.3 | `3e0e67384613` | LGPL-3.0-or-later |
| `aimeos/ai-client-jsonapi` | 2026.10.2 | `2a7b90b5ade3` | LGPL-3.0-or-later |
| `aimeos/ai-cms-grapesjs` | 2026.10.3 | `41c540f888f7` | LGPL-3.0 |
| `aimeos/ai-controller-jobs` | 2026.10.3 | `3f25f3099015` | LGPL-3.0-or-later |
| `aimeos/ai-controller-frontend` | 2026.10.2 | `323c614ebadd` | LGPL-3.0-or-later |
| `aimeos/aimeos-base` (transitive via core) | 2026.10.2 | `cda94bc21565` | LGPL-3.0-or-later |

All version tags above were resolved to source commits and their `composer.json` manifests were inspected. Cryptographic tag-signature verification has **not** been performed. The five other internal packages `sanitizer`, `upscheme`, `macro`, `map`, and `prisma` are constrained by semantic version ranges; their exact versions must be captured in the consuming app's lockfile.

### Composer stability and lockfile interpretation

- The upstream root manifest uses `minimum-stability=dev` and `prefer-stable=true`, but its internal Aimeos requirements are expressed as stable `2026.10.*` constraints.
- The old `dev-master` inventory describes the development branch, not the selected release family.
- Aimeos is a Composer library. Its own absent lockfile does not lock or unlock its consumers. The deployed Laravel composition root must own the authoritative `composer.lock`.
- The actual application graph has not been resolved. Root constraints, PHP extensions, Laravel version, Symfony versions, transitive packages, and all `aimeos/*` packages must be solved together in a disposable consuming-app environment.
- `aimeos/ai-laravel 2026.10.1` accepts Symfony Mailer `^6 || ^7`; Laravel 13 accepts Mailer `^7.4 || ^8`, so a version intersection exists at `^7.4`. The precise Laravel 13 application graph still needs an actual locked solve and platform checks.

## 2. Aimeos security and licence gates

### Version-aware advisory check

Packagist reports advisories for Aimeos packages, so the raw count must not be confused with the risk of a specific locked release. The reviewed Aimeos Core records include affected ranges with upper bounds before or at `2026.10.6`; the selected Core release `2026.10.6` is outside the reviewed vulnerable ranges. The reviewed HTML-client advisory ranges likewise concern earlier release lines and exclude `2026.10.3`. This is a favorable version-specific signal, not a clean security certificate: `composer audit` must run against the complete consuming-app lockfile, because transitive dependencies and other components can have separate advisories.

### Licence reconciliation (P1)

The root `aimeos-laravel` package declares MIT, while the actual commerce component graph includes LGPL components. Three component pairs need legal/maintainer reconciliation:

| Component | Composer SPDX | LICENSE header observed | Finding |
|---|---|---|---|
| `ai-admin-graphql 2026.10.4` | LGPL-3.0 | LGPL 2.1 | Inconsistent metadata/text |
| `ai-cms-grapesjs 2026.10.3` | LGPL-3.0 | LGPL 2.1 | Inconsistent metadata/text |
| `ai-admin-mcp 2026.10.2` | LGPL-3.0-or-later | LGPL 2.1 | Inconsistent metadata/text |

Other reviewed component LICENSE files begin with LGPLv3. Do not market the complete distribution as simply MIT because the wrapper is MIT. Before distributing modified/combined binaries or SaaS appliances, document whether the application merely uses the libraries or distributes modified/combined LGPL components; obtain appropriate legal review, preserve notices, and ensure the chosen packaging complies with applicable LGPL obligations. This report does not make a legal determination.

## 3. Saleor stable 3.23.51 comparison

### Release and stack

- Stable version reviewed: Saleor `3.23.51`; the GitHub release is marked immutable and signed/verified. Current `main` is a `3.24.0-a.0` development line and must not be mistaken for the production release.
- Licence: BSD-3-Clause.
- Python `>=3.12,<3.13`; Django 5.2 line; GraphQL API; PostgreSQL; Valkey/Redis; Celery workers and scheduler; Uvicorn.
- Stable release commits a large `uv.lock`; the Dockerfile uses `uv sync --locked`.
- Its CI test workflow provisions PostgreSQL 15 and Valkey 8.1, performs `uv sync --locked`, executes pytest, then checks the Uvicorn and Celery/Beat services in a no-dev environment.
- Saleor is headless/API-only; dashboard and storefront are distinct projects. This gives frontend/stack freedom but expands deployment, observability, queue, cache, backup, upgrade and incident-response surface.

### Payment transaction and refund model

Saleor's payment app contract is explicit and useful:
1. `transactionInitialize` carries an `idempotencyKey`; the payment app should forward a stable key to the PSP.
2. `transactionProcess` and transaction state transitions use app-managed payment operations and permission gates such as `HANDLE_PAYMENTS`.
3. The data model has uniqueness constraints for transaction/action idempotency keys.
4. Refund flows use granted-refund and transaction-request-refund mutations.
5. Customer payment history is deliberately exposed as a restricted projection rather than the entire internal transaction object; the latter contains sensitive internal event/identity fields and the transaction token is capability-like.

These are good primitives, but they do not provide an India-specific acquiring integration, bank settlement, merchant payout orchestration, TDS/GST accounting or an independently verified double-entry book. Those are separate integrations and acceptance gates.

### Webhook semantics are not a financial ledger

Saleor ADR-0011 states that some subscription webhooks are deferred: the worker re-reads the entity when generating the payload. Two quick changes can therefore produce deliveries that both represent the later state; the original trigger-time values are not an immutable event snapshot. Some webhooks support `IMMEDIATE`, but the system-wide consumer cannot assume that webhook payloads are a durable change log. The GRRI/ERP ledger design must capture unique provider event IDs, append-only event payloads, event timestamps, signature verification, idempotent command state, reconciliation and replay independent of the storefront webhook.

### Saleor fit

Saleor is the better candidate if a polyglot team explicitly wants a fully headless GraphQL commerce engine, separate frontend deployments, API composition, and a payment-app ecosystem with rigorous transaction semantics. It is a larger operational choice than a Laravel-native core. It remains the comparator rather than the first implementation target.

## 4. India payment and settlement design

Neither candidate is approved as a complete Indian payments/finance system. Current Aimeos payment extension material lists providers including Stripe and other international gateways, but a first-party Cashfree/Razorpay connector was not verified in the reviewed list. A generic Omnipay extension path exists; an old Cashfree Omnipay package located during research advertises PHP 5.6/7 support and should not be used unchanged in a modern PHP 8.1+ stack.

Recommended boundary for either platform:

`Commerce order -> Payment Adapter -> PSP -> signed webhook inbox -> Payment state machine -> Append-only ledger -> Settlement reconciliation -> ERP/fulfilment`

Minimum acceptance controls:
- Verify raw webhook body using provider signature scheme before parsing/processing.
- Persist provider event ID and payload digest before side effects; atomic unique inbox claim and duplicate/replay rejection.
- Validate merchant/account, order/payment identity, currency, captured/refunded amount and monotonic state transitions.
- Use idempotency keys for capture/authorize/refund; support partial and multiple refunds.
- Keep PSP settlement, bank payout, fees, GST, chargebacks and vendor commission in separate auditable ledger entries. Do not equate successful checkout with cash settlement.
- Reconcile provider settlement reports against bank credits and the double-entry ledger.
- Add failure-injection, duplicate webhook, out-of-order event, delayed settlement, partial refund and currency-mismatch integration tests.

Cashfree's current official SDK exposes webhook signature verification and refund idempotency support; Razorpay's current official SDK has webhook verification. These are candidate building blocks, not proof that the Aimeos/Saleor adapters are implemented or accepted.

## 5. Decision matrix

| Dimension | Aimeos 2026.10 | Saleor 3.23.51 |
|---|---|---|
| Language/platform | PHP + Laravel | Python + Django + GraphQL |
| Fit to Laravel-centred systems | **High** | Indirect/API integration |
| Stable version family | 2026.10 root + matching internal tags verified | 3.23.51 stable and signed/verified |
| Lock strategy | Consuming Laravel root lock still required | Stable `uv.lock` committed; CI uses locked install |
| Operational footprint | Smaller Laravel app + DB/cache/queue as selected | PostgreSQL + Valkey/Redis + Celery + Uvicorn + separate Dashboard/storefront |
| Storefront model | Includes Laravel-facing HTML client and APIs | Headless API only |
| PSP abstraction | Multiple adapters and generic extension path | Permissioned payment-app transaction contract |
| PSP idempotency model | Must confirm and harden per provider | Explicit transaction/action idempotency primitives |
| India PSP readiness | Cashfree/Razorpay custom adapter needed | Cashfree/Razorpay payment app needed |
| Financial ledger / GST / settlement | Separate system required | Separate system required |
| Licence | MIT wrapper + LGPL components; 3 metadata/text mismatches | BSD-3-Clause core; transitive/app inventory still required |
| Primary blocker | Consuming-app lock, licence reconciliation, India PSP integration | Higher operation burden and India app integration |
| Decision | **Conditional primary** | **Comparator / alternate** |

## 6. Next execution gates

1. **Aimeos lock and security:** create a disposable Laravel composition root; require root `aimeos-laravel:^2026.10`; solve the complete stable package graph; commit root lock; `composer validate --strict`, `composer audit`, platform checks, PHP/Laravel matrix and SBOM.
2. **Licence:** obtain maintainer/legal resolution for the three SPDX-vs-LICENSE mismatches and review bundled JS/CMS/editor assets plus all transitive dependencies.
3. **India PSP:** specify and build a modern Cashfree/Razorpay adapter with signed inbox, provider idempotency, refunds and settlement reconciliation. Do not reuse the obsolete PHP 5/7 Cashfree Omnipay package unchanged.
4. **Aimeos runtime proof:** only after the above isolated test environment is ready, test merchant/vendor onboarding, catalogue, tax, inventory, cart/checkout, refunds, commissions, settlement and ERP hand-off.
5. **Saleor comparison closure:** keep the 3.23.51 release as comparator and revisit only if headless/API-first architecture justifies the additional services and operational burden.

## Final status

- Active audit cohort: 15 (unchanged); Aimeos candidate #15; Dokan watch-only; Saleor comparator.
- Aimeos 2026.10 internal release-tag graph: 11 package refs verified at manifest/tag level; full dependency resolution still not run.
- Saleor 3.23.51 stable lock, transaction/payment app contract and webhook ADR inspected.
- Candidate code/dependencies executed or installed: **0**.
- Production-approved integrations: **0**.
- Independently verified actual revenue / net profit: **0 / 0**.
