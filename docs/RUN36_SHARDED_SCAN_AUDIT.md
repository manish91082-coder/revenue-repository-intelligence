# Run #36 — Second Hosted Sharded Catalogue Audit

**Project:** GitHub Revenue Repository Intelligence  
**Date:** 17 December 2026  
**Workflow:** [Run #36 — 50074550088](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/50074550088)  
**Conclusion:** SUCCESS  
**Outcome:** SECOND CONSECUTIVE HOSTED SHARDED SUCCESS; STORAGE STABILITY GATE SATISFIED

## Executive result

Run #36 executed from main commit `7c648b0d8db81b79997db2eebfb7bc0530aef938`, published generated-data commit `cfe819083aa9e2e9e7a650cdf972a7f1b515e57a`, and completed successfully. It produced 18,844 catalogue records in 128 manifest-backed JSONL shards with zero fallback identities. Run #35's generation remained available as the previous generation.

The Actions artifact was downloaded independently and its ZIP SHA-256 exactly matched GitHub's artifact digest. All 128 shard files, per-shard hashes, byte counts, record counts, aggregate digest, compressed export, record equivalence and previous-generation retention were verified. The legacy monolithic JSONL was absent.

## Execution and CI evidence

| Evidence | Result |
|---|---|
| Main scan | [Run #36 / 50074550088](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/50074550088), SUCCESS |
| Scan source head | `7c648b0d8db81b79997db2eebfb7bc0530aef938` |
| Generated data commit | `cfe819083aa9e2e9e7a650cdf972a7f1b515e57a` |
| Regression PR | [PR #9](https://github.com/manish91082-coder/revenue-repository-intelligence/pull/9), merged |
| PR CI | Run #6 / 50074289983, SUCCESS, 65 tests |
| Main CI | Run #7 / 50074556589, SUCCESS, 65 tests |
| Run regression test step | SUCCESS; 65 tests in 1.025 seconds |
| Storage-specific tests | 14 |
| Artifact | `revenue-repository-catalog-36`, ID 17126848271 |
| Artifact size | 38,379,478 bytes |
| Artifact SHA-256 | `767691d93a9b8a09ae6841bf9f54dfd01a6f6481fa2ec8c8190a96853d4796a7` |

Three added regression cases validate deterministic shard/aggregate hashes across input order; fail-closed writer behavior when the active manifest is corrupt; and retention of current and previous generations after a third scan.

## Catalogue and storage metrics

| Metric | Verified result |
|---|---:|
| Catalogue records | 18,844 |
| Unique repository identities | 18,844 |
| Unique immutable repository IDs | 18,844 |
| Fallback identity records | 0 |
| Buckets / shard files | 128 / 128 |
| Current generation | `gen-20261217T142156Z` |
| Previous generation | `gen-20261217T125604Z` |
| Previous generation files retained | 129 (128 JSONL shards + gzip export) |
| Compressed JSONL export | 8,000,265 bytes |
| ZIP artifact entries | 268 |
| Legacy monolithic JSONL | Absent |

### Integrity digests

| Check | SHA-256 |
|---|---|
| Artifact ZIP | `767691d93a9b8a09ae6841bf9f54dfd01a6f6481fa2ec8c8190a96853d4796a7` |
| Aggregate of 128 shard digests | `88c4dfb71e44559fbb8c54cce324c28ea004e15bef80a39e4b0e2e9b92078654` |
| Compressed export | `fc8a677463e969bc3c272841eca4314f526ede3afa4fcb6f2dc2ac43fecdc9d1` |

The manifest, Actions artifact and main branch agree on generation `gen-20261217T142156Z`, 18,844 records, 128 shards, zero fallback identities and the checksums above.

## Discovery and README progress

| Metric | Run #36 |
|---|---:|
| Query families | 33 |
| Search passes | 132 |
| Results received | 8,808 |
| Unique repositories seen | 4,692 |
| README analyses in this run | 1,500 |
| Cumulative README hash-verified | 6,285 |
| README hash backlog | 12,283 |
| README unavailable | 276 |
| Classification refresh backlog | 2,009 |
| Metadata leads pending README verification | 1,038 |
| Broad revenue-relevant classifier records | 3,958 |
| Actual revenue verified | 0 |
| Net profit verified | 0 |

The broad classifier figure is not a verified paying-customer list or exact shortlist-predicate result. Revenue and net profit remain unverified.

## Stability determination

Runs #35 and #36 are two consecutive successful hosted generations. Current/previous retention, atomic manifest-based publication, record equivalence and absence of the monolithic catalogue were exercised successfully. The one-time migration/stability gate is therefore **SATISFIED**.

This does not remove ongoing operational controls. Future scans must continue to verify manifest and shard checksums, preserve current/previous generations, fail closed on corruption and retain Actions artifacts.

## Next work

1. Compare Aimeos and Saleor against the commerce system requirements, extensibility, security, deployment and operating burden.
2. Verify Aimeos stable-tag provenance and resolve the full dependency graph in a disposable consuming Laravel composition root; commit that application's lockfile and generate an SBOM.
3. Keep the 15-candidate audit cohort and production approval count unchanged until source/runtime, licence, payment, ledger, operational and commercial acceptance gates are independently passed.
4. Continue README/hash refresh and classification backlog reduction in normal scheduled scans.

**Boundary:** no third-party candidate code or dependencies were executed or installed in Run #36. Discovery success is not revenue proof. Production approvals remain 0; independently verified revenue/net profit remain 0/0.
