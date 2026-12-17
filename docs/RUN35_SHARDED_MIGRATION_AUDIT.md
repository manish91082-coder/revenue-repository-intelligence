# Run #35 — Hosted Sharded Catalogue Migration Audit

**Disposition:** FIRST HOSTED SHARDED GENERATION VERIFIED; SECOND CONSECUTIVE SCAN PENDING  
**Date:** 17 December 2026 · **Project:** GRRI · **Checkpoint:** GRRI-PHASE-2-004

## Execution provenance

| Item | Verified value |
|---|---|
| Workflow | [Run #35 — 50057862732](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/50057862732) |
| Conclusion / completion | SUCCESS · 2026-12-17T13:09:43Z |
| Generated-data commit | 316a02c1daccd8d1247bc2a0b48763f5fa471882 |
| Artifact | revenue-repository-catalog-35 · ID 17121015037 |
| Artifact size / SHA-256 | 21,381,381 bytes / c6f17f114936db3018c92b4844c984781d5eeaca66c9f8901175f11db77d831d |
| Classifier | 2.3-workflow-template-collection-gated |
| Regression CI | Run #35 regression step succeeded; PR CI #3 and main CI #4 each passed 62/62 tests; compile passed |

The downloaded Actions artifact SHA-256 was independently recomputed and matches the GitHub artifact digest.

## Manifest and shard verification

| Check | Result |
|---|---:|
| Manifest | Present and parsed |
| Generation | gen-20261217T125604Z |
| Algorithm | sha256-repository-id-prefix32-mod-bucket-count-v1 |
| Buckets / manifest entries / physical files | 128 / 128 / 128 |
| Total records / unique repository IDs | **17,804 / 17,804** |
| Duplicate identities / misbucketed rows | 0 / 0 |
| Fallback identities / missing shards | 0 / 0 |
| Byte count / record count / per-shard SHA-256 | 128/128 each passed |
| Aggregate shard SHA-256 | eac220427d434da2017469355060a7c41099bdceae23bf63b35826d69ece7bfa (pass) |

The aggregate was recomputed using the production method in src/catalogue_storage.py: SHA-256 over the newline-joined ordered bucket:digest values.

## Deterministic gzip export

- Manifest path: shards/generations/gen-20261217T125604Z/repositories.jsonl.gz.
- Size: **7,565,716 bytes**; SHA-256: c46ac02c160e08572a7c639f0dc413a21cc053ead40dc989b4c59498bed8a926; both match the manifest.
- Decompressed JSONL has **17,804** rows; independent deterministic serialization is byte-for-byte equal.

## Run #34 to Run #35 repository identity reconciliation

| Check | Result |
|---|---:|
| Run #34 total IDs | 16,913 |
| Run #35 total IDs | 17,804 |
| Run #34 IDs preserved | **16,913 / 16,913** |
| New IDs | **891** |
| Prior IDs lost | **0** |

Attribute refresh among preserved IDs: 439 README hashes, 357 README statuses, 1,473 classifier versions, 15 repository types and 116 lifecycle states changed. These are refreshed fields, not identity loss.

## Candidate predicate and queue reconciliation

The exact is_rankable_candidate predicate from src/scanner.py was reapplied to all 17,804 rows: software/infrastructure type; not superseded; relevance not reference/resource or review-required; score at least 18; README fetched and analyzed; valid 64-hex raw-byte SHA-256; current v2.3 classifier; analysed pushed revision matches pushed revision where present.

| Metric | Run #35 |
|---|---:|
| Exact README/hash/current-classifier shortlist | **2,754** |
| Run #34 shortlist | 1,484 |
| Increase | +1,270 |
| Metadata-qualified leads awaiting README | 2,381 |
| README hashes verified | 5,819 |
| README hash backlog | 11,792 |
| README unavailable | 193 |
| Current-v2.3 hashed README classifications | 2,942 |
| Classifier refresh backlog | 2,877 |
| Combined queue | 14,669 |

README accounting: **5,819 + 11,792 + 193 = 17,804**.

### Tracked leads

| Repository | ID | Score | README SHA-256 | Decision |
|---|---:|---:|---|---|
| Aimeos | 31541210 | 57 | eabb4e8e57523c7f85edd722b6a33a5f7984c121ddfbe23c527b995b88e5363f | Newly qualified; audit selection pending |
| Paymenter | 547094968 | 67 | 0c3f4c016f24dec7c4fae50fd37bcf12b01e7fd68a8bc8f2cf542c275d4554c2 | Member of frozen 14-row cohort |
| Dokan | 80500715 | 48 | 06758170c3b8ec70185cf6a1cab47c136e8781114a0672fb975fe9dda77f7e9d | Newly qualified; audit selection pending |

The curated 14-repository cohort remains frozen from Run #34 until the expanded Run #35 delta is prioritised. The additional candidates are not automatically promoted.

## Main-tree publication

The recursive Git tree at 316a02c1daccd8d1247bc2a0b48763f5fa471882 contains data/catalog/CATALOG_MANIFEST.json and all 128 shard blobs under gen-20261217T125604Z. The legacy data/catalog/repositories.jsonl monolith is absent. The CSV and category index exports remain published. Run #34 remains recoverable as Actions artifact ID 17113375543.

## Revenue and execution boundaries

- Independently verified actual revenue: **0**; net profit: **0**.
- Candidate repository runtime tests: **0**; production-approved integrations: **0**.
- No candidate code/dependencies were executed or installed; no production credentials, real outreach or payments were used.

## Gate decision

**Accepted:** first hosted sharded generation; archive and manifest integrity; 128 shard files and their checksums; aggregate digest; deterministic gzip export; main-tree publication; preservation of every prior repository ID.

**Pending:** Run #36 must pass a second consecutive hosted sharded scan and the same independent validation before the format is declared stable. Separately prioritise the 1,270-candidate delta; continue Recurso and Paymenter source diligence. Candidate execution remains gated by licence, dependency, security and isolated-test prerequisites.
