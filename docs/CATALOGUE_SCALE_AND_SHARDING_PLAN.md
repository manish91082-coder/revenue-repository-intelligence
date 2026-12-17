# Catalogue Scale and Sharding Plan

**Checkpoint:** GRRI-PHASE-2-004  
**Observed:** 2026-12-17, Run #34  
**Status:** IMPLEMENTATION STAGED ON `grri/phase-2-catalogue-sharding`; HOSTED WORKFLOW GATE PENDING  
**Source of truth:** `data/reports/latest_summary.json`, `data/state/scan_state.json`, GitHub Actions Run #34 logs.

## 1. Why this is now a priority

Run #34 succeeded and published the catalogue, but the GitHub Actions push log emitted a large-file warning:

- `data/catalog/repositories.jsonl`: **50.92 MB**.
- GitHub explicitly warned that this exceeds its recommended 50.00 MB file size.
- The warning did not fail Run #34. The catalogue commit was published successfully.
- Catalogue size: **16,913 records**. README SHA-256 verified: 5,783; pending: 10,951; unavailable: 179.

The current single-file design rewrites the entire JSONL catalogue on each scan. Even when only a small subset of repository records changes, a monolithic file produces a large Git blob and expensive history/checkout operations. This is now a scale-risk, not a Run #34 failure.

## 2. Target architecture

The implementation target is a logical collection backed by deterministic JSONL shards. The first implementation is staged on `grri/phase-2-catalogue-sharding`.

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

**Branch:** [`grri/phase-2-catalogue-sharding`](https://github.com/manish91082-coder/revenue-repository-intelligence/tree/grri/phase-2-catalogue-sharding)  
**Status:** implementation and local migration tests staged; not yet merged into `main`. Run #34 remains the canonical live catalogue until the hosted workflow succeeds.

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

**Not yet claimed:** the existing GRRI scanner suite has not yet run against this branch in GitHub Actions; the implementation is not merged; the new manifest is not yet live on `main`. The first hosted sharded scan must pass both the existing GRRI suite and the new storage suite, publish all 128 shards plus manifest, and reconcile exact Run #34 counters before the migration is marked production-complete.

### Final rollout decision

Run #34 remains the canonical recoverable baseline. Merge this branch only after reviewing the complete diff. The first successful hosted sharded run is migration generation one. Keep that generation plus the previous/legacy source in Git history and Actions artifacts. A second consecutive hosted sharded success is required before treating the sharded format as fully established.


## 10. Branch validation and isolated pull-request CI

The staged branch now includes `.github/workflows/catalogue-storage-ci.yml`, which runs Python compile checks and all GRRI/storage unit tests on pull requests and on relevant pushes to main. It is intentionally separate from the discovery workflow: PR validation does **not** run a GitHub repository scan or write catalogue data.

The local 11-test storage suite passed, and the complete Run #34 baseline migration preserved all 16,913 records and the exact 1,484-candidate shortlist, README accounting and repository-type distribution. The 128-shard implementation is staged; GitHub Actions PR validation is still pending. Main remains on the legacy format until the PR is merged and a hosted sharded scan succeeds.


## 11. Merge and first hosted execution

- Pull request [#8](https://github.com/manish91082-coder/revenue-repository-intelligence/pull/8) merged to main at `9054324f42f58bb202ce0dfffe1a5387edcf2980`.
- Isolated PR CI Run #3: **62/62 passed**. Main CI Run #4: **62/62 passed**. Compile checks passed.
- First hosted scan: Run #35, [workflow](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/50057862732). Its regression-test gate is green; discovery is still in progress.
- Run #34 is still the last verified data catalogue. The first hosted migration will be accepted only after the artifact/manifest/shards and all prior counts/shortlist fields are checked. A second consecutive hosted sharded scan is required before the sharded format is fully established.
