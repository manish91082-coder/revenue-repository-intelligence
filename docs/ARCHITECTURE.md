# Architecture

## Design goals

1. GitHub-only execution after bootstrap; no laptop required for scheduled scans.
2. No paid runtime APIs or model provider in the default path.
3. High-throughput discovery within documented API rate limits.
4. Explainable, deterministic classification.
5. Immutable discovery evidence through Git history and timestamped reports.
6. Strict separation between repository capability and verified business performance.
7. Safe handling of adversarial repository metadata and README text.

## Components

| Component | Implementation | Responsibility |
|---|---|---|
| Scheduler | GitHub Actions | Daily run and manual dispatch |
| Discovery | GitHub REST `GET /search/repositories` | Query public repository name, description, topics and related indexed fields |
| Normalizer | `repository_record()` | Stable metadata schema; visibility filter |
| Deduplicator | repository ID, fallback full_name | One canonical row per repo |
| README reader | raw.githubusercontent.com | Plain-text README only; no code execution |
| Classifier | `classify_text()` and category rules | Categories, business models, automation signal, score and confidence |
| Evidence recorder | README digest + bounded snippets | Auditable documentation signals |
| Persistence | JSONL | Canonical deduplicated store |
| Exporter | CSV + Markdown | Spreadsheet and human browsing |
| Checkpoint | JSON | Run state and remaining README backlog |
| Versioning | Git commits | Diffs, history and rollback |

## Execution stages

### Stage A: Search

For each of the 33 configured query families, run two metadata sorts (`updated`, `stars`), one README-content search and one fork-inclusive README-content search. Default one page (up to 100 results) per pass, for 132 bounded search requests. The workflow keeps requests paced because GitHub Search has a separate rate limit. Search results are not a complete enumeration of all GitHub public repositories.

### Stage B: Normalize and deduplicate

Normalize repository ID, canonical owner/name, URL, description, language, SPDX license, topics, stars, forks, creation/update/push timestamps, default branch and archived/disabled status. Merge duplicate sightings and retain first-discovered timestamp and discovery query history.

### Stage C: README backlog

The scanner selects candidates without an analysis for their current `pushed_at` revision. It fetches README text from the known GitHub raw host and tries a short list of conventional filenames. Fetching is bounded by `readme_limit` and uses a small thread pool. README contents are never run, rendered as executable HTML, passed to shell, or followed through arbitrary outbound links.

### Stage D: Classification

Metadata-only signals create an initial score. README signals add categories and evidence. The score is a prioritization heuristic, not a probability and not a quality or earnings estimate. Categories are multi-label.

### Stage E: Persistence and reporting

JSONL is the canonical state. CSV, category directory, latest JSON summary, dated Markdown report and state file are rebuilt from the canonical rows. The workflow commits changes to the default branch if the generated files differ.

## Why JSONL + CSV + Markdown

- JSONL is canonical and mergeable without a database server.
- CSV is the fast path for human filtering, sorting and pivot analysis.
- Markdown is a no-tool browseable catalog for GitHub visitors.
- JSON summaries enable future dashboard ingestion without schema scraping.
- Git version history provides a lightweight audit log.

## Scale-up options (only when needed)

If the canonical registry becomes too large for practical Git diffs or clone time, migrate to a database such as PostgreSQL/Neon and keep the stable JSON schema. A future design may use an incremental cursor, per-category shards, a search index, and object storage for immutable run snapshots. These are not prerequisites for the initial zero-cost phase.
