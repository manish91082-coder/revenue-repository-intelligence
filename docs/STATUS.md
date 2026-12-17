# Current Project Status

**As of:** 2026-12-17  
**Checkpoint:** `GRRI-PHASE-2-001`  
**Overall:** RUN #30 IS LATEST VERIFIED SCAN; CLASSIFIER v2.2 PATCH AND ECOSYSTEM BLUEPRINT STAGED ON FEATURE BRANCH; NEXT SCAN PENDING MERGE

## Latest verified execution

| Item | Result |
|---|---|
| Latest successful scan | [Run #30 — 49995513180](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/49995513180) |
| Workflow conclusion | SUCCESS |
| Regression suite | 46 / 46 passed |
| Discovery plan | 33 query families / 132 search passes |
| Search results received | 8,806 |
| Unique repositories observed in this run | 4,370 |
| README analyses in this run | 1,500 |
| Search errors | 0 |
| Artifact | `revenue-repository-catalog-30`, ID `17088623554` |
| Generated-data commit | `94d63c05a53c49326324711e172c4654a0f1d0e8` |
| Current main commit | `94d63c05a53c49326324711e172c4654a0f1d0e8` |

## Current catalogue

| Metric | Count |
|---|---:|
| Unique immutable repository IDs | 13,513 |
| Software / infrastructure project types | 12,259 |
| Reference / resource directories | 1,142 |
| Opportunity directories | 66 |
| Security research collections | 18 |
| Unknown repository types | 28 |
| Superseded name-reuse identities | 5 |
| Explicit reference/resource exclusions in summary | 1,226 |
| Current-version README-verified candidate leads | **1,327** |
| Metadata-qualified leads awaiting README verification | 4,575 |
| Independently verified actual revenue | **0** |
| Independently verified net profit | **0** |

## README and classifier integrity

README partition, independently recounted from run #30 JSONL:

- Full raw-byte SHA-256 verified: 6,494
- README hashing pending: 6,850
- README unavailable / not found: 169
- Total: **6,494 + 6,850 + 169 = 13,513**

Classification status:

- Current classifier: `2.1-badge-and-readme-integrity-gated`
- Current-version hashed README records: 1,497
- Hashed READMEs pending v2.1 refresh: 4,997
- Hashed unknown-type review queue: 0
- Combined README/hash/type/classification queue: 11,847

The run #30 artifact was independently recounted. All 1,327 candidate records satisfy the current classifier version, fetched README status, valid full-byte SHA-256, current repository revision (where `pushed_at` exists), software type, non-superseded identity, non-review relevance and configured score threshold. No score-100 records appear in the current candidate pool.

## Main current categories

| Category | Current verified candidate records |
|---|---:|
| Payments, checkout and invoicing | 720 |
| E-commerce and marketplaces | 606 |
| SaaS and subscription billing | 558 |
| AI agents and workflow automation | 423 |
| Affiliate and referral systems | 352 |

These are capability classifications, not evidence that these projects or their users actually earn money.

## Targeted commercial leads

All three are present in the catalogue through normal search discovery, but all remain outside the verified shortlist because their README has not yet been fetched and hashed:

| Repository | ID | Licence finding | README state |
|---|---:|---|---|
| [aimeos/aimeos-laravel](https://github.com/aimeos/aimeos-laravel) | 31,541,210 | MIT in LICENSE | NOT_ATTEMPTED |
| [Paymenter/Paymenter](https://github.com/Paymenter/Paymenter) | 547,094,968 | MIT in LICENSE | NOT_ATTEMPTED |
| [getdokan/dokan](https://github.com/getdokan/dokan) | 80,500,715 | GPLv2-or-later in plugin header/readme; GitHub repo license field null | NOT_ATTEMPTED |

## Known residual classification issue

- `api-evangelist/octane` (repository ID `1268470776`) is currently in the v2.1 candidate list with a high relevance score.
- Its README explicitly describes an independent third-party profile of another company's public API surface and states that it is not the API operator.
- This is a confirmed false positive for direct-monetization classification. The next classifier correction must filter third-party API profiles and inspect related API Evangelist profile repositories.
- Do not treat the current 1,327 as commercially approved or fully audited; it is an integrity-verified capability shortlist awaiting precision and commercial diligence.

## Earlier workflow failures

Run #29 failed closed at tests before discovery. It exposed two stale fixtures. Run #30 corrected them and passed all 46 regression tests. No catalogue data from run #29 was published; run #30 is the latest successful scan.

## Immediate next actions

1. Add a repository-type / evidence filter for third-party API profiles such as `api-evangelist/octane`; audit related API Evangelist records.
2. Add regression tests proving a third-party profile cannot be ranked as the profiled API product.
3. Continue raw README hashing (6,850 pending) and v2.1 classification refresh (4,997 pending) as independent queues.
4. Prioritize Aimeos, Paymenter and Dokan for README fetch/hash and current-version scoring.
5. Audit current verified leads for licence obligations, dependency health, source architecture, maintenance, deployment cost, buyer demand, settlement, refunds, taxes and net unit economics.

## Hard evidence and security boundaries

- Stars, forks, downloads, README claims, testimonials, GMV, payment volume and trading volume are not proof of realized revenue or net profit.
- `actual_revenue_verified` and `net_profit_verified` remain false unless independently corroborated primary evidence is human-reviewed.
- Discovered repositories are never executed or installed.
- GitHub Search is query-driven and capped; this is not an exhaustive public-repository crawl.


## Parallel revenue ecosystem workstream — GRRI-PHASE-2-001

- Blueprint: [docs/ECOSYSTEM_BLUEPRINT.md](ECOSYSTEM_BLUEPRINT.md)
- Machine-readable register: [data/ecosystem/repository_integration_registry.json](../data/ecosystem/repository_integration_registry.json)
- Feature branch: [grri/phase-2-ecosystem-blueprint](https://github.com/manish91082-coder/revenue-repository-intelligence/tree/grri/phase-2-ecosystem-blueprint)
- Initial records: 8 (Aimeos, Paymenter, Dokan, Twenty, n8n, and three API Evangelist profile exclusions).
- Integration states: Aimeos conditional primary commerce candidate; Paymenter hosting-billing candidate; Dokan alternative to Aimeos; Twenty CRM candidate with AGPL/file-level review; n8n held for commercial licensing; API Evangelist profile repositories excluded as products.
- Candidate source execution, installation, builds and runtime tests: **not performed**. Only public README, license and selected manifest/config files were statically inspected.
- Production-ready integrations: **0**. All components still require the promotion gates defined in the blueprint.
- First preferred revenue validation path: sell a narrowly scoped B2B automation/implementation service, then connect CRM → offer/quote → invoice/payment adapter → delivery → settlement ledger. Do not build a full marketplace before validating a paying buyer and fulfilment model.
- Aimeos is a candidate, not selected for deployment: multiple `dev-master` dependencies and no root composer.lock found at the inspected path; reproducibility/test inventory is open.
- The next catalogue scan is pending merge of the classifier v2.2/test patch; Run #30 remains the latest verified scan.
