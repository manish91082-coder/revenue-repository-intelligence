# Aimeos Dependency Reproducibility and Release Plan

**Audit date:** 17 December 2026  
**Selected release family:** `aimeos/aimeos-laravel 2026.10.2` (2026.10 LTS)  
**Decision:** STABLE COMPONENT TAG GRAPH VERIFIED; CONSUMING-APP LOCK, SECURITY AND LICENCE GATES OPEN

## Corrected finding

The earlier 10-direct + 1-transitive `dev-master` inventory described the development branch, not the deployment release family. The official Aimeos root release `2026.10.2` requires its ten direct components at `2026.10.*`; `aimeos-core 2026.10.6` requires `aimeos-base 2026.10.*`. All 11 internal package requirements have now been resolved to stable 2026.10 tags and source commit SHAs in this audit.

The root package declares MIT, while the component graph includes LGPL components. Three Composer SPDX declarations are inconsistent with the actual LICENSE header and require maintainer/legal clarification; details below.

## Stable package/tag inventory

| Package | Version | Source commit (short) | Composer licence |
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

All tag names were resolved to Git source commits and matching component `composer.json` manifests. Commit SHAs and manifest blob SHAs are in [`aimeos_dependency_pins.json`](../data/ecosystem/aimeos_dependency_pins.json). Cryptographic tag-signature validation was not performed.

Other internal packages remain constrained by semantic ranges: `sanitizer ~0.4`, `upscheme ~1.0`, `macro ~1.0`, `map ~4.0`, `prisma ~0.7`. The root consuming-app lock must resolve exact versions.

## Composer lockfile semantics and root policy

Aimeos is a Composer library. Its own missing lockfile does not constrain downstream projects. The deployed Laravel app/composition root must own the authoritative `composer.lock`.

The 2026.10 root package sets `minimum-stability=dev` and `prefer-stable=true`, but its Aimeos component constraints use stable `2026.10.*` ranges. In the consuming application:
1. Require `aimeos/aimeos-laravel:^2026.10` (or a narrower approved `2026.10.*` range).
2. Keep the application root's minimum-stability at `stable` unless another essential application dependency demonstrably needs lower stability.
3. Run the Composer solver with the chosen Laravel/PHP version; commit the resulting root `composer.lock`.
4. Deploy using `composer install --no-interaction --prefer-dist --no-progress`, never `composer update` in the release job.
5. Run `composer validate --strict`, `composer audit`, `composer check-platform-reqs`, SBOM generation and PHP/Laravel/MySQL integration matrix.

For Laravel 13, `ai-laravel 2026.10.1` accepts Symfony Mailer `^6||^7`; Laravel 13 accepts `^7.4||^8`, so `^7.4` is a valid intersection. The actual application graph still needs a clean locked solve.

## Security advisory interpretation

Packagist lists security advisories for Aimeos components. Do not judge risk by the raw advisory count. The reviewed Aimeos Core affected ranges with upper bounds before or at `2026.10.6` exclude the selected Core release; the reviewed HTML-client advisory ranges exclude `2026.10.3`. This is a version-specific source review, **not** a clean security certificate. Run `composer audit` against the full consuming-app lock, since transitive dependencies and other components have independent advisories.

## Licence discrepancies (P1)

| Package | Composer SPDX | Actual LICENSE header | Status |
|---|---|---|---|
| `ai-admin-graphql 2026.10.4` | LGPL-3.0 | LGPL 2.1 | Mismatch |
| `ai-cms-grapesjs 2026.10.3` | LGPL-3.0 | LGPL 2.1 | Mismatch |
| `ai-admin-mcp 2026.10.2` | LGPL-3.0-or-later | LGPL 2.1 | Mismatch |

The root `aimeos-laravel` is MIT, but the entire package family is not simply MIT. Obtain a maintainer/legal clarification on the three mismatches and assess LGPL notices, modifications, combined distribution and any bundled frontend/editor assets before production distribution. No legal determination is made here.

## Release gates

| Gate | State |
|---|---|
| Stable root tag | Verified: 2026.10.2 |
| Ten direct component tags | Verified in 2026.10 family |
| Transitive aimeos-base tag | Verified: 2026.10.2 |
| Component source commit SHAs | Recorded |
| Cryptographic tag signatures | Not verified |
| Consuming Laravel composition root | Not created |
| Root `composer.lock` | Not generated |
| `composer validate` / `composer audit` | Not run |
| SBOM / transitive licence inventory | Not generated |
| Runtime/install tests | Not run |
| Candidate code/dependencies executed | **0** |
| Production approval | **0** |

**Next gate:** create an isolated consuming Laravel application; solve the exact 2026.10 graph; reconcile the 3 licence mismatches; run locked CI, Composer audit and SBOM review. Do not run or install candidate packages in the GRRI scanner itself.
