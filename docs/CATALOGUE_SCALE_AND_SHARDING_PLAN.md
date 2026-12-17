# Catalogue Scale and Sharding Plan

**Checkpoint:** GRRI-PHASE-2-004  
**Observed:** 2026-12-17, Run #34  
**Status:** MERGED TO MAIN; FIRST HOSTED SHARDED GENERATION VERIFIED IN RUN #35; SECOND CONSECUTIVE SCAN PENDING
**Source of truth:** data/catalog/CATALOG_MANIFEST.json, latest_summary.json, scan_state.json, Run #35 and [migration audit](RUN35_SHARDED_MIGRATION_AUDIT.md).

## 1. Why this is now a priority

Run #34 succeeded and published the catalogue, but the GitHub Actions push log emitted a large-file warning:

- `data/catalog/repositories.jsonl`: **50.92 MB**.
- GitHub explicitly warned that this exceeds its recommended 50.00 MB file size.
- The warning did not fail Run #34. The catalogue commit was published successfully.
- Catalogue size: **16,913 records**. README SHA-256 verified: 5,783; pending: 10,951; unavailable: 179.

The current single-file design rewrites the entire JSONL catalogue on each scan. Even when only a small subset of repository records changes, a monolithic file produces a large Git blob and expensive history/checkout operations. This is now a scale-risk, not a Run #34 failure.

## 2. Target architecture

The implemented architecture is a logical collection backed by deterministic JSONL shards. It was merged to main through PR #8 and published in the first hosted sharded generation by Run #35.

```text
data/catalog/
  CATALOG_MANIFEST.json
  shards/
    generations/
      gen-<scan-id>/
        000.jsonl
        001.jsonl
        ...
        127.jsonl
        repositories.jsonl.gz      # deterministic portable export
  repositories.csv                  # human review export
  CATALOG_BY_CATEGORY.md             # browsable index
```

Initial layout: **128 deterministic shards**.

- Primary partition key: immutable GitHub `repository_id`.
- Bucket: `int(SHA256(repository_id)[:8], 16) % 128`.
- Fallback only for malformed legacy records: normalized `full_name`, recorded as a data-quality exception.
- Each shard is newline-delimited UTF-8 JSON, records sorted by immutable repository ID, keys serialized deterministically.
- A repository ID always maps to the same bucket, so a rename or owner/name reuse does not move the historical identity.
- Keep the five known superseded name-reuse identities separately represented; never collapse them by `owner/name`.

The manifest contains:

- schema version and partition algorithm version;
- scan ID, classifier version and creation timestamp;
- total unique record count and bucket count;
- for each non-empty shard: path, record count, byte count and SHA-256;
- aggregate identity counts and a checksum over the ordered shard checksums.

## 3. Read/write contract

1. **Read:** if a valid manifest exists, load only the listed shards and verify byte count, SHA-256, record count and global unique repository-ID count. Fail closed on mismatch; never silently skip a corrupt shard.
2. **Migration fallback:** if no manifest exists, read the current `repositories.jsonl` as the one-time legacy source. Do not mix partial shards with the legacy file.
3. **Write:** partition the merged record set deterministically into a new temporary generation directory, serialize each non-empty shard and its deterministic gzip export, fsync, verify all outputs, then atomically rename the generation directory.
4. **Publish:** write the new manifest only after every shard passes verification. The manifest is the atomic pointer to the complete catalogue generation.
5. **Export:** keep CSV and category Markdown as derived review artifacts. Each immutable generation includes `repositories.jsonl.gz`; the manifest records its byte count and SHA-256. The monolithic JSONL is only a one-time migration fallback and is removed after the first successful sharded publication.
6. **Rollback:** preserve a manifest-backed prior generation or a recoverable Run #34 artifact until at least two consecutive sharded scans pass. Never delete the only recoverable legacy source during the first migration.

## 4. Required regression and migration tests

- Legacy JSONL -> shards -> reload is lossless (record-for-record equality).
- Every unique repository ID appears exactly once across all shards.
- The same ID always maps to the same bucket across runs and Python versions.
- Owner/name reuse preserves distinct historical repository IDs and lifecycle state.
- Empty and missing shards are handled only as permitted by the manifest.
- A corrupt checksum, wrong count, duplicate ID or malformed line fails closed.
- Manifest publication is last; an interrupted write cannot expose a partially updated catalogue.
- Re-running the serializer without data changes produces byte-identical shard content.
- README hash accounting remains `verified + pending + unavailable = catalogue total`.
- Candidate shortlist counts and classifier version are identical before and after migration.

## 5. Safe rollout gates

**Gate A — implementation:** add sharding behind a storage abstraction; keep the current legacy reader. No candidate repositories are executed.

**Gate B — local/CI validation:** run all GRRI tests plus migration/property tests against a copy of the Run #34 catalogue. Assert exact record count, unique IDs, identity states, SHA checksums and summary metrics.

**Gate C — dry-run comparison:** generate shards without publishing them; compare every logical record and every derived aggregate to the Run #34 baseline.

**Gate D — first hosted sharded run:** publish a new generation and artifact. Keep rollback data intact; do not claim completion until GitHub confirms the manifest and every shard were committed.

**Gate E — second consecutive success:** only then stop committing the monolithic JSONL to `main`. Keep a downloadable compressed catalogue artifact for human use.

## 6. Non-goals and constraints

- Do not add a paid database or paid storage service to solve this.
- Do not adopt Git LFS as the default. It makes ordinary diffs and data review less transparent and does not solve the need for deterministic incremental updates.
- Do not reduce discovery coverage merely to shrink the file.
- Do not drop historical identities or candidate records.
- Do not change revenue relevance/classifier logic as part of the storage migration.
- Do not mark candidate repositories as tested, reusable or production-approved because the catalogue storage tests pass.

## 7. Next execution

1. Reconcile Run #34 catalogue and freeze its artifact/checksum as the migration baseline.
2. Implement deterministic 128-shard storage on a separate branch.
3. Add migration, integrity, idempotence and shortlist-equivalence tests.
4. Run CI before merge.
5. Run the hosted scan only after the sharded read/write path passes.
6. Update README, continuity, status, run-state and manifest references from the actual published run.

## 9. Implementation checkpoint — 17 December 2026

**Historical branch:** [`grri/phase-2-catalogue-sharding`](https://github.com/manish91082-coder/revenue-repository-intelligence/tree/grri/phase-2-catalogue-sharding)  
**Status:** this was the pre-merge staging checkpoint; PR #8 has since merged and Run #35 has published the first verified hosted sharded generation.

Implemented in the branch:

- `src/catalogue_storage.py`: deterministic 128-bucket writer/reader, identity handling by immutable repository ID (normalized owner/name fallback recorded), checksummed manifest, deterministic generation-specific gzip export, staged validation, atomic manifest publication, rollback to previous manifest on post-publish validation failure, legacy JSONL fallback only if no manifest exists, and retention of current + immediately previous generations.
- `src/scanner.py`: reads manifest-backed shards and writes new shard generations; removes the legacy `repositories.jsonl` only after successful publication/verification.
- `tests/test_catalogue_storage.py`: 11 dedicated regression tests covering lossless round-trip, ID-stable bucketing across owner/name rename, historical owner/name reuse, duplicate identity rejection, shard and gzip checksum failure, fail-closed corrupt manifest, legacy migration fallback, previous-generation retention, interrupted manifest publish rollback and deterministic gzip output.
- README and data dictionary updated to describe the manifest/shard layout.

### Full Run #34 baseline migration result

The downloaded Run #34 artifact (`revenue-repository-catalog-34`) was migrated locally as a full data exercise:

| Check | Observed result |
|---|---:|
| Baseline records | 16,913 |
| Records after shard reload | 16,913 |
| Record-for-record equality | PASS |
| Unique immutable repository IDs | 16,913 |
| Missing-ID fallback identities | 0 |
| Non-empty shards | 128 |
| Total shard bytes | 51,268,806 |
| Deterministic gzip export | 7,487,400 bytes |
| Manifest bytes | 31,313 |
| README SHA-256 field equality | PASS |
| README status equality | PASS |
| Classifier-version equality | PASS |
| Repository lifecycle identity equality | PASS |
| Revenue/profit verification flags equality | PASS |

Local dedicated storage suite: **11/11 passed**.

**Historical caveat at the staging checkpoint:** CI and hosted publication were pending then. The gates subsequently passed: PR CI Run #3 and main CI Run #4 each passed 62/62 tests; Run #35 published a manifest and all 128 shards, independently verified against the Actions artifact and main Git tree.

### Final rollout decision

Run #34 remains the recoverable pre-sharding baseline in its Actions artifact. Run #35 is migration generation one and passed independent integrity checks. Keep the Run #34 artifact and Run #35 sharded generation recoverable. A second consecutive hosted sharded success is required before treating the format as fully established.


## 10. Branch validation and isolated pull-request CI

The merged implementation includes `.github/workflows/catalogue-storage-ci.yml`, which runs Python compile checks and all GRRI/storage unit tests on pull requests and relevant pushes to main. It is intentionally separate from the discovery workflow: PR validation does **not** run a GitHub repository scan or write catalogue data.

The local 11-test storage suite passed. PR CI Run #3 and main CI Run #4 each passed 62/62 tests and compile checks. The Run #34 baseline migration preserved all 16,913 records. Main no longer uses the legacy monolithic format: Run #35 published the verified sharded generation.


## 11. Merge and first hosted execution — verified

- Pull request #8 merged to main as 9054324f42f58bb202ce0dfffe1a5387edcf2980.
- PR CI Run #3 and main CI Run #4 each passed 62/62 tests; compile checks passed.
- First hosted sharded scan: [Run #35](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/50057862732), SUCCESS. Manifest, all shards, gzip export, identity preservation and main-tree publication passed independent reconciliation.
- Run #35 catalogue: 17,804 records, 2,754 rankable candidates; 5,819 hashes verified, 11,792 pending and 193 unavailable. All 16,913 Run #34 IDs were preserved and 891 new IDs added.
- Manifest and all 128 shard files are on main; legacy monolith is absent. Run #36 passed the second consecutive-success stability gate; subsequent scans remain subject to integrity monitoring.


## 12. Second hosted generation and stability acceptance — Run #36

- [Run #36](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/50074550088) completed SUCCESS; PR #9 merged with three added storage regressions.
- PR CI #6 and main CI #7 each passed 65/65 total tests; storage suite contains 14 test cases.
- Artifact 17126848271 SHA-256 `767691d93a9b8a09ae6841bf9f54dfd01a6f6481fa2ec8c8190a96853d4796a7` independently verified.
- 18,844 records; all 128 shard digests, bytes and row counts verified; aggregate SHA-256 `88c4dfb71e44559fbb8c54cce324c28ea004e15bef80a39e4b0e2e9b92078654`; gzip SHA-256 `fc8a677463e969bc3c272841eca4314f526ede3afa4fcb6f2dc2ac43fecdc9d1`; full 18,844-record equivalence passed.
- Run #35 prior generation retained (129 files); monolithic JSONL absent. Two-consecutive-hosted-success gate accepted. Continue integrity monitoring on later scans.
- Full evidence: [RUN36_SHARDED_SCAN_AUDIT.md](RUN36_SHARDED_SCAN_AUDIT.md).
