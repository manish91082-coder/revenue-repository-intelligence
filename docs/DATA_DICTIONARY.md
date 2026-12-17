# Data Dictionary

Canonical record store: `data/catalog/CATALOG_MANIFEST.json` plus the immutable generation of deterministic JSONL shards under `data/catalog/shards/generations/`. The manifest records per-shard byte counts and SHA-256 digests, total/unique identity counts, partition algorithm and a deterministic gzip export. `data/catalog/repositories.csv` mirrors the principal fields. The old `repositories.jsonl` is read only as a one-time migration fallback when no manifest exists; a corrupt manifest fails closed.

| Field | Type | Meaning |
|---|---|---|
| `schema_version` | string | Record schema version |
| `repository_id` | string | Stable GitHub repository ID |
| `full_name` | string | Canonical `owner/name` |
| `url` | URL | Public repository URL |
| `description` | string | GitHub repository description |
| `primary_language` | string/null | GitHub language metadata |
| `license_spdx`, `license_name` | string/null | GitHub license metadata |
| `license_review` | string | Heuristic license-review flag; not legal advice |
| `stars`, `forks`, `open_issues` | integer | Public GitHub counters; not revenue evidence |
| `created_at`, `updated_at`, `pushed_at` | timestamp | GitHub repository timestamps |
| `default_branch` | string | Default branch name |
| `archived`, `disabled`, `is_fork` | boolean | Repository state and fork marker |
| `parent_full_name` | string/null | Parent repository when supplied in search metadata |
| `visibility` | string | Only public repositories should be accepted |
| `topics` | string[] | GitHub topics |
| `categories` | string[] | Matched category keys |
| `category_labels` | string[] | Human-readable category names |
| `category_match_terms` | object | Matched terms by category |
| `revenue_relevance` | enum | Type of revenue path |
| `revenue_relevance_score` | integer 0–100 | Heuristic prioritization score; not a probability |
| `classification_confidence` | enum | Rule-signal strength only |
| `automation_level` | enum | Documentation-based automation indicator |
| `revenue_capabilities` | string[] | Revenue/automation terms discovered in docs |
| `business_model_candidates` | string[] | Plausible business models; not confirmed business models |
| `evidence_status` | enum | What evidence class was seen in public repository docs |
| `actual_revenue_verified` | boolean | Must stay false unless human-reviewed independent evidence is entered |
| `revenue_claims_detected` | string[] | Project-authored claim keywords, not validation |
| `readme_status` | enum | README fetch/analysis result |
| `readme_url` | URL/null | README source URL |
| `readme_sha256` | string/null | Full 64-character SHA-256 digest of the complete raw README response bytes streamed by the scanner; imported research records without a valid digest stay in README backlog until hosted scanner re-fetches and hashes them |
| `readme_size_bytes` | integer/null | Total raw README response size in bytes, including bytes beyond the bounded text-analysis prefix |
| `readme_analyzed_at` | timestamp/null | Analysis timestamp; report counts it as scanner-verified only when paired with a valid SHA-256 digest |
| `analyzed_pushed_at` | timestamp/null | Repository revision associated with README analysis |
| `evidence_excerpts` | object[] | Bounded matched text excerpts with trigger term |
| `search_discovery_queries` | string[] | Search provenance |
| `first_discovered_at` | timestamp | First catalog observation |
| `last_seen_at` | timestamp | Most recent catalog rediscovery |
| `last_scan_at` | timestamp | Last metadata observation |
| `verification_gaps` | string[] | Known unanswered validation questions |
| `human_verification_record` | object/null | Reserved for human evidence and review metadata |

## Evidence status enum

- `CAPABILITY_DOCUMENTED_METADATA_ONLY`
- `CAPABILITY_DOCUMENTED`
- `CAPABILITY_SIGNAL_IN_README`
- `SELF_REPORTED_REVENUE_CLAIM`
- `NOT_FOUND_OR_UNAVAILABLE`
- `FETCH_ERROR`
- `INDEPENDENT_REVENUE_EVIDENCE` (manual-only; scanner never assigns this automatically)

## Human verification record (reserved shape)

```json
{
  "reviewed_by": "reviewer identifier",
  "reviewed_at": "2026-12-16T00:00:00Z",
  "evidence_type": "independent_primary_source",
  "source_url": "https://example.org/verified-financial-disclosure",
  "claim_verified": "Specific realised revenue claim and period",
  "gross_revenue": null,
  "refunds": null,
  "direct_costs": null,
  "net_profit": null,
  "currency": "INR",
  "limitations": "What the evidence does not establish"
}
```

The schema above is an illustrative review contract. Do not populate it with fabricated sources, figures or reviewer identities. A repository may have actual revenue without public disclosure; mark unknown rather than infer zero or positive.

The report separates `readme_research_reviewed_records` (connector-assisted excerpt review) from `readme_hash_verified_records` / `readme_analyzed_records` (full raw body bytes fetched and hashed by the scanner). The former is not completed automated README processing.
