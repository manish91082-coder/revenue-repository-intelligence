# Project Continuity — Canonical State

**Project:** GitHub Revenue Repository Intelligence (GRRI)  
**Repository:** `manish91082-coder/revenue-repository-intelligence`  
**Checkpoint:** `GRRI-PHASE-1-006`  
**Version:** `1.4.0-current-readme-candidate-gate`  
**Last updated:** 2026-12-17  
**Execution:** GitHub Actions; public GitHub repositories only  
**Paid dependencies:** None in the default scanner path  
**TinyFish:** Excluded.

## Mission lock

Discover and classify public GitHub repositories with documented capabilities that could directly generate revenue or materially enable revenue generation. Maintain a searchable evidence registry and a separate defensible candidate shortlist for downstream Mission AI / Nexus diligence.

GRRI is research and decision support only. It never executes discovered code, sends outreach, publishes content, trades, operates stores or moves money.

## Latest successful scan — run #28

- Run: [49989234488](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/49989234488), SUCCESS.
- Artifact: `revenue-repository-catalog-28`, ID `17085704677`.
- Generated-data commit: `6d5885b03f638917f01fa0a78056aa342278428b`.
- Source/test commit: `d3fc3a68f8557bdb6c491a803a9497e316920fdd`.
- 43 regression tests passed; all 132 search requests completed without errors.
- Search results 8,806; unique repositories seen in run 4,735.
- Catalogue: 12,635 immutable repository IDs.
- README partition: 6,668 raw-byte SHA-256 verified + 5,801 pending + 166 unavailable = 12,635.
- Classifier v2.0 current: 1,496 hashed READMEs; 5,172 hashed older-version classifications still need refresh.
- Historical score-only candidate pool: 6,134. This is not an accepted shortlist.
- Actual revenue / net profit independently verified: 0 / 0.

## Target leads

All entered through normal query discovery:
- [aimeos/aimeos-laravel](https://github.com/aimeos/aimeos-laravel), ID `31541210`: MIT LICENSE; README hash pending.
- [Paymenter/Paymenter](https://github.com/Paymenter/Paymenter), ID `547094968`: MIT LICENSE; PHP 8.3+ / Laravel 13; README hash pending.
- [getdokan/dokan](https://github.com/getdokan/dokan), ID `80500715`: GPLv2-or-later in plugin header/readme; GitHub license field null; README hash pending.

## v2.0 audit findings

- Official Cursor plugin catalogue, job-list collections and other reference directories are excluded.
- AWS SDK Ruby is classified `REVIEW_REQUIRED`, score 2.
- Sponsor badge images still made `ruby-oauth/oauth2` appear to signal open-source funding.
- Metadata-only or stale-classification records could still enter the old score-based shortlist.

## v2.1 hard candidate contract

A record may enter the public candidate shortlist only when:
1. Repository type is `SOFTWARE_OR_INFRASTRUCTURE_PROJECT`.
2. Lifecycle is not `SUPERSEDED_NAME_REUSE`.
3. Relevance is neither `REFERENCE_OR_RESOURCE_DIRECTORY` nor `REVIEW_REQUIRED`.
4. Score meets the configured threshold.
5. README status is `FETCHED_AND_ANALYZED`.
6. Full raw-byte SHA-256 digest is valid.
7. `classification_version` is `2.1-badge-and-readme-integrity-gated`.
8. If `pushed_at` exists, it matches `analyzed_pushed_at`.

Metadata-qualified leads that fail README/hash/version checks remain in the registry and are counted separately. They are not deleted or described as verified candidates.

## v2.1 classifier / category changes

- Strip linked Markdown image badges, HTML image badges and shields.io URLs from concise README signal extraction.
- Preserve substantive funding prose such as a real GitHub Sponsors/grants section.
- Backlog scheduling uses metadata eligibility so higher-potential records awaiting README verification are not starved.
- Category pages and candidate summaries use `revenue_signal_categories`, not incidental deep-README tags.
- Classifier version bump requeues all hashed v2.0 READMEs for reclassification.
- Summary/report counters distinguish current classifier rows and metadata-eligible leads pending README verification.

## Queue baseline before v2.1

| Queue | Count |
|---|---:|
| Raw README hash pending | 5,801 |
| Hashed README classification refresh | 5,172 |
| Current v2.0 classification | 1,496 |
| README unavailable | 166 |
| Catalogue total | 12,635 |

## Exact next execution point

**Run #29: test v2.1, then run 33-family discovery.**

1. Confirm Sponsor-only Markdown and HTML badges do not create funding signals.
2. Confirm substantive funding prose remains a valid signal.
3. Confirm high-score metadata-only leads cannot enter the shortlist.
4. Confirm stale classification versions remain pending and current verified rows can rank.
5. Confirm category pages use overview-scoped signal categories only.
6. Confirm target repositories proceed through README hash/current classification before ranking.
7. Inspect run #29 artifact and generated-data publication before marking v2.1 accepted.

## Security and financial evidence

- Actual revenue and net-profit flags remain false until independent primary evidence is human-reviewed.
- README claims, badges, stars, forks, downloads, GMV, payment volume and trading volume do not prove realized revenue or net profit.
- Never execute/install target code, Dockerfiles, package scripts, Actions, notebooks, containers or binaries.
- Assess licences, transitive dependencies, maintenance, security, hosting/API costs, buyer demand, settlement, refunds, taxes and net unit economics before commercial recommendations.
- GitHub Search is query-driven and capped; never claim exhaustive coverage.

## Recurring operation

- Daily schedule: `20 2 * * *` UTC = 07:50 Asia/Kolkata.
- Manual controls: 1/2/3/5/10 pages per query; README limit 100/300/500/1000/1500.
- Serialized concurrency, latest-main checkout, tests-before-scan, artifact upload and rebase-safe publication remain mandatory.


## Run #29 regression result and v2.1 fixture correction

- Run #29: [49995154840](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/49995154840), FAILED before discovery; 46 tests ran with two failures.
- Failure 1: the name-reuse test treated the new repository identity as rankable without a valid SHA-256 and current classifier version. Its fixture is updated to represent a truly verified README.
- Failure 2: the run #28 baseline summary reported the v2.0 refresh backlog (5,172). Under v2.1, all 6,668 hashed READMEs target the new classifier version, so the baseline summary/report/state now use 6,668 and combined analysis queue 12,469.
- Both failures occurred before the scanner step. Run #28 remains the latest successful catalogue scan; no generated catalogue data was changed by run #29.
- The old run #28 category index is marked as historical v2.0 until the next successful v2.1 run regenerates it.

## Exact next execution point

**Run #30: validate two corrected fixtures, then execute the v2.1 scan.**

1. Confirm 46 regression tests pass.
2. Confirm sponsor badge images do not count as open-source funding, while a substantive funding section still does.
3. Confirm metadata-only leads cannot enter the verified candidate shortlist.
4. Confirm classification refresh count is 6,668 and raw README backlog remains 5,801.
5. Confirm category index uses overview-scoped revenue signal categories.
6. Inspect the artifact and generated-data publication before accepting v2.1.
