# Aimeos vs Dokan — Run #35 Commerce Candidate Delta Audit

**Date:** 17 December 2026 · **Checkpoint:** GRRI-PHASE-2-004  
**Decision:** AIMEOS ACTIVE P1 CANDIDATE #15; DOKAN ALTERNATIVE/WATCH ONLY  
**Boundary:** static source and upstream CI/artifact inspection; no candidate code or dependencies executed locally.

## Executive conclusion

Aimeos is the preferred Laravel-native commerce candidate. It declares MIT, supports Laravel 10–13, and four CircleCI PHP/MySQL matrix contexts passed on its current master revision. But ten internal packages use mutable `dev-master`, no `composer.lock` is committed and CI uses `composer update`. It remains conditional, not production-cleared.

Dokan is a separate WordPress/WooCommerce alternative, not co-selected with Aimeos. It declares GPL-2.0-or-later; Dokan Pro is separate commercial scope not fully present in the audited public repo. Current E2E run 50053020271 was cancelled (10 successful jobs, 5 failed shards, 4 cancelled). Some failures are stale assertions or test-fixture issues; Stripe Payment Element mount timeouts remain a P1 checkout validation gate.

Saleor remains the cross-stack comparator. No commerce platform is production approved.

## Aimeos

- Revision `883e939684f099f646484ce5c79053aac7519e11`, 15 Dec 2026; 8,716 stars, 1,107 forks; MIT.
- Supports Laravel 10–13. No `composer.lock` in inspected tree. Composer `minimum-stability=dev`; ten internal Aimeos packages use mutable `dev-master`; CI uses `composer update -n --prefer-dist`.
- Four CircleCI contexts succeeded: PHP8.2/MySQL8, PHP8.3/MySQL8, PHP8.4/MySQL8, PHP8.5/MySQL8. Scrutinizer's separate context errored.
- **Decision:** active P1 audit candidate #15, conditional Laravel commerce core. Pin ten internal packages to tags/immutable SHAs, commit lockfile, generate SBOM, audit transitive licences, rerun locked CI. India payment/refund/payout/settlement not audited.

Evidence: [repo](https://github.com/aimeos/aimeos-laravel), [composer.json](https://github.com/aimeos/aimeos-laravel/blob/master/composer.json), [CircleCI](https://github.com/aimeos/aimeos-laravel/blob/master/.circleci/config.yml), [MIT licence](https://github.com/aimeos/aimeos-laravel/blob/master/LICENSE).

## Dokan

- Revision `e9451f1955e98431f9ba370cea410fdbc654a07b`, 17 Dec 2026; 285 stars, 213 forks.
- WordPress plugin stable tag 5.3.9; compatibility claims WP7.0+, WooCommerce8.5+, PHP7.4+. Licence GPL-2.0-or-later; Composer declares GPL2; root LICENSE not found. Composer/npm lockfiles committed. Dokan Pro is separate commercial scope.
- E2E [run 50053020271](https://github.com/getdokan/dokan/actions/runs/50053020271): cancelled, 10 success, 5 failed shards, 4 cancelled.

| Failure | Correct attribution |
|---|---|
| Stripe Express block checkout: timeout waiting for `#dokan-stripe-express-payment-element` | P1 validation gate; occurs before element mount and does not prove a live transaction defect. Test helpers intercept selected Stripe/Link/hCaptcha requests; reproduce in clean controlled sandbox. |
| Product-form `requireds`: test expected undefined, REST returned `{"simple":true}` | Stale negative assertion/comment. |
| Vendor verification resubmit shows “Documents IDs are not valid” | Fixture seeds previous attachment with `payloads.adminAuth`; page-object contract says vendor media is vendor-owned. This is consistent with an **admin-owned media fixture error**, not a demonstrated product bug. |
| Admin settings permission test gets WordPress 404 “The requested page does not exist” | Route/permission test mismatch; no settings exposure shown. |

Separate PR [PHPUnit run 50052849378](https://github.com/getdokan/dokan/actions/runs/50052849378) failed environment provisioning before PHPUnit began: WordPress7.0.3 paired with WooCommerce10.8.2 requiring WordPress7.1. This is CI config, not PHPUnit test result.

### Refund balance correction

Latest develop commit `e9451f1` changes vendor balance so `dokan_refund` debit re-credit counts regardless of withdraw-order-status selection. It adds three tests: counts when Completed is not selected; counts exactly once when selected; unselected earnings remain excluded. No green PHPUnit result for this exact revision was verified. Add partial/multiple refunds, duplicate-event/idempotency and balance-reader parity tests.

Evidence: [Dokan](https://github.com/getdokan/dokan), [plugin readme](https://github.com/getdokan/dokan/blob/develop/readme.txt), [E2E workflow](https://github.com/getdokan/dokan/blob/develop/.github/workflows/e2e_api_tests.yml), [PHPUnit workflow](https://github.com/getdokan/dokan/blob/develop/.github/workflows/phpunit.yml), [refund tests](https://github.com/getdokan/dokan/blob/develop/tests/php/src/Vendor/BalanceRefundRecreditTest.php).

## Architecture decision

Aimeos enters the active audit cohort as candidate #15; Saleor remains comparator. Dokan remains alternative/watch-only. Do not co-deploy two marketplace cores. This is audit prioritisation, not production approval.

## Next gates

1. Aimeos: pin ten dependencies, lockfile, SBOM/licence review, locked CI.
2. Dokan: clean Stripe block-checkout sandbox validation.
3. Dokan: fix WP/Woo matrix, vendor-owned media fixture, stale requireds assertion, permission test.
4. Dokan: run refund tests and add partial-refund/idempotency/balance parity.
5. Compare Aimeos/Saleor domain contracts, operations and deployment costs before architecture lock.

No candidate code/dependencies executed or installed; no production credentials, real payments, outreach or money movement used. Independently verified revenue/net profit remain **0 / 0**.


## Dependency reproducibility correction

Aimeos is a Composer library. Its own lockfile does not constrain consuming applications; each deployed Laravel composition root must own the authoritative `composer.lock`. The real risks are ten direct plus one transitive mutable `dev-master` dependencies and upstream CI using `composer update`. Package refs and release plan are in [AIMEOS_DEPENDENCY_PINNING_PLAN.md](AIMEOS_DEPENDENCY_PINNING_PLAN.md) and [aimeos_dependency_pins.json](../data/ecosystem/aimeos_dependency_pins.json). Composer root-only `dev-branch#SHA` refs are temporary due solver metadata limitations. No dependency was installed or executed.


## Superseding Aimeos stable-release finding — 17 December 2026

The earlier ten-direct-plus-one-transitive `dev-master` inventory was a snapshot of the development branch, not the selected deployment family. The official Aimeos root `2026.10.2` uses ten direct internal `2026.10.*` requirements; core `2026.10.6` pulls `aimeos-base 2026.10.*`. All 11 internal package tags have now been resolved to Git commit SHAs. See [AIMEOS_DEPENDENCY_PINNING_PLAN.md](AIMEOS_DEPENDENCY_PINNING_PLAN.md) and [aimeos_dependency_pins.json](../data/ecosystem/aimeos_dependency_pins.json).

Three component licence metadata/header mismatches are newly explicit: ai-admin-graphql LGPL-3.0 vs LGPL-2.1 text; ai-cms-grapesjs LGPL-3.0 vs LGPL-2.1 text; ai-admin-mcp LGPL-3.0-or-later vs LGPL-2.1 text. These require maintainer/legal clarification before distribution.

The missing lockfile in the library remains non-blocking by itself; the deployed Laravel application must own the authoritative lock. The consuming-app Composer solve, `composer audit`, SBOM, licence review and locked CI have not been run. India Cashfree/Razorpay adapters and the independent financial ledger also remain open. Full Aimeos/Saleor architecture assessment: [AIMEOS_SALEOR_COMMERCE_DECISION.md](AIMEOS_SALEOR_COMMERCE_DECISION.md).
