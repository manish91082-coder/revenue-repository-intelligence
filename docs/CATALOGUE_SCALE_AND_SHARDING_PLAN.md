# Catalogue Scale and Sharding Plan

**Checkpoint:** GRRI-PHASE-2-004  
**Observed:** 2026-12-17, Run #34  
**Status:** DESIGN REQUIRED BEFORE THE NEXT MATERIAL CATALOGUE EXPANSION  
**Source of truth:** `data/reports/latest_summary.json`, `data/state/scan_state.json`, GitHub Actions Run #34 logs.

## 1. Why this is now a priority

Run #34 succeeded and published the catalogue, but the GitHub Actions push log emitted a large-file warning:

- `data/catalog/repositories.jsonl`: **50.92 MB**.
- GitHub explicitly warned that this exceeds its recommended 50.00 MB file size.
- The warning did not fail Run #34. The catalogue commit was published successfully.
- Catalogue size: **16,913 records**. README SHA-256 verified: 5,783; pending: 10,951; unavailable: 179.

The current single-file design rewrites the entire JSONL catalogue on each scan. Even when only a small subset of repository records changes, a monolithic file produces a large Git blob and expensive history/checkout operations. This is now a scale-risk, not a Run #34 failure.

## 2. Target architecture

Make the catalogue a logical collection backed by deterministic JSONL shards.

```text
data/catalog/
  CATALOG_MANIFEST.json
  shards/
    000.jsonl
    001.jsonl
    ...
    127.jsonl
  repositories.csv                 # human review export
  CATALOG_BY_CATEGORY.md            # browsable index
```

Recommended initial layout: **128 deterministic shards**.

- Primary partition key: immutable GitHub `repository_id`.
- Bucket: `int(SHA256(repository_id)[:8], 16) % 128`.
- Fallback only for malformed legacy records: normalized `full_name`, recorded as a data-quality exception.
- Each shard is newline-delimited UTF-8 JSON, records sorted by immutable repository ID, keys serialized deterministically.
- A repository ID always maps to the same bucket, so a rename or owner/name reuse does not move the historical identity.
- Keep the five known superseded name-reuse identities separately represented; never collapse them by `owner/name`.

The manifest must contain:

- schema version and partition algorithm version;
- scan ID, classifier version and creation timestamp;
- total unique record count and bucket count;
- for each non-empty shard: path, record count, byte count and SHA-256;
- aggregate identity counts and a checksum over the ordered shard checksums.

## 3. Read/write contract

1. **Read:** if a valid manifest exists, load only the listed shards and verify byte count, SHA-256, record count and global unique repository-ID count. Fail closed on mismatch; never silently skip a corrupt shard.
2. **Migration fallback:** if no manifest exists, read the current `repositories.jsonl` as the one-time legacy source. Do not mix partial shards with the legacy file.
3. **Write:** partition the merged record set deterministically, serialize each shard to a temporary file, fsync where supported, then atomically replace the target shard.
4. **Publish:** write the new manifest only after every shard passes verification. The manifest is the atomic pointer to the complete catalogue generation.
5. **Export:** keep CSV and category Markdown as derived review artifacts. The full monolithic JSONL may remain in the Actions artifact for portability, but should not remain the canonical Git-tracked data object once the sharded migration is proven.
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

**Decision:** the Run #34 catalogue remains the current canonical dataset. Sharding is a required next engineering phase; it has not yet been implemented.
