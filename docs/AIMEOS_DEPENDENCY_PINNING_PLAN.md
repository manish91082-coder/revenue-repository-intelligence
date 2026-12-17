# Aimeos Dependency Reproducibility Plan

**Audit date:** 17 December 2026  
**Upstream:** `aimeos/aimeos-laravel@883e939684f099f646484ce5c79053aac7519e11`  
**Status:** 10 direct and 1 transitive mutable package refs inventoried; consuming-app lock, SBOM and locked CI pending.

## Composer lockfile semantics

Aimeos is a Composer **library**. A lockfile in a library stabilises its maintainer's own development/CI but does not constrain downstream projects. The consuming Laravel application/composition root must own the authoritative deployment `composer.lock`. Therefore absence of a library lockfile alone is not a downstream production defect. The risks are mutable `dev-master` constraints and upstream CI using `composer update`.

Official Composer guidance: [Libraries and lock files](https://getcomposer.org/doc/02-libraries.md), [explicit commit references](https://getcomposer.org/doc/04-schema.md#package-links), [locked installs](https://getcomposer.org/doc/01-basic-usage.md#installing-dependencies).

## Mutable Aimeos packages

| Package | Source | Current master commit | Commit date UTC |
|---|---|---|---|
| `aimeos/aimeos-core` | Direct dev-master | `6a8429c05258208a41f1190e5e7b32ef325a6647` | 2026-12-15 12:44:56 |
| `aimeos/ai-laravel` | Direct dev-master | `9870e95ef6e8a29013dfca12c773cc7dad633926` | 2026-12-15 14:57:47 |
| `aimeos/ai-admin-graphql` | Direct dev-master | `b2cafb26b8045b0f51cfff6335507930d05e0f16` | 2026-12-15 11:21:43 |
| `aimeos/ai-admin-jqadm` | Direct dev-master | `a035c22507b5ae08bafda151bd90dba5c2c42c60` | 2026-12-15 12:45:09 |
| `aimeos/ai-client-html` | Direct dev-master | `4464f95bf759cbcc004c4c87d980b174576a0bc7` | 2026-12-15 12:45:03 |
| `aimeos/ai-client-jsonapi` | Direct dev-master | `2c335a822ce0f63f5646a0932194c8b95c78ac0d` | 2026-11-23 11:17:57 |
| `aimeos/ai-cms-grapesjs` | Direct dev-master | `21c5adc66279b8504f11e4307d007fd32fcd0241` | 2026-12-15 12:45:03 |
| `aimeos/ai-controller-jobs` | Direct dev-master | `97817238c0ed76032b83f804aed80b93935e314c` | 2026-12-15 12:45:03 |
| `aimeos/ai-controller-frontend` | Direct dev-master | `011eff283fec974e938c8e227970fd312222d067` | 2026-12-01 08:01:40 |
| `aimeos/ai-admin-mcp` | Direct dev-master | `ef0f3bfd4b9bf0dcdbd2ff1cea202d58922ad9ab` | 2026-12-15 11:21:44 |
| `aimeos/aimeos-base` | Transitive via core | `9633e00473caa4cbc6744d4bbedb94d75d31b4d5` | 2026-12-02 10:39:50 |

Other internal packages use semantic ranges: sanitizer ~0.4, upscheme ~1.0, macro ~1.0, map ~4.0 and prisma ~0.7. The root lockfile must resolve them to exact versions. Release-tag provenance has not yet been verified.

## Release plan

1. Verify upstream stable tags and provenance for the ten direct packages and transitive aimeos-base.
2. Prefer upstream stable tags. Otherwise use controlled immutable forks/mirrors with reviewed commits and protected release tags.
3. Create a consuming Laravel composition root and resolve the whole dependency graph in isolated CI.
4. Commit that root's authoritative composer.lock.
5. Use composer install for releases/deployments; restrict composer update to reviewed dependency-refresh PRs.
6. Generate SBOM; audit transitive licences/vulnerabilities; run Composer validation, audit and platform checks, full tests and PHP8.2–8.5/MySQL8 CI; repeat a clean install.

Composer's `dev-branch#SHA` syntax is root-only and has solver metadata/source-dist limitations. Temporary audit use only; not a production-grade pin.

**Current gate:** release-tag audit pending; consuming Laravel root not created; root lock not generated; SBOM not generated; locked CI not run. Candidate dependencies executed: **0**. Production approval: **0**.

Machine snapshot: [`aimeos_dependency_pins.json`](../data/ecosystem/aimeos_dependency_pins.json).
