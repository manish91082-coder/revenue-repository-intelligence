# Current Project Status

**As of:** 2026-12-17  
**Checkpoint:** `GRRI-PHASE-1-006`  
**Overall:** RUN #28 SUCCESSFUL; CLASSIFIER v2.0 VALIDATED; STRICT README-INTEGRITY CANDIDATE GATE v2.1 AWAITING ACCEPTANCE

| Area | Current state | Evidence |
|---|---|---|
| Discovery taxonomy | LIVE — 33 families / 132 passes | `config/search_queries.json` |
| Latest successful scan | RUN #28 | [Run 49989234488](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/49989234488) |
| Artifact | SUCCESS | ID `17085704677` |
| Generated-data commit | `6d5885b03f638917f01fa0a78056aa342278428b` | Published after rebase |
| Catalogue | 12,635 immutable IDs | Run #28 JSONL |
| Search results / unique in run | 8,806 / 4,735 | No search errors |
| README verified / pending / unavailable | 6,668 / 5,801 / 166 | Reconciles to 12,635 |
| Classifier v2.0 current | 1,496 | 5,172 hashes await refresh |
| Historical score-only candidate count | 6,134 | Not a verified shortlist |
| Target leads discovered | Aimeos, Paymenter, Dokan | IDs 31541210 / 547094968 / 80500715 |
| Actual revenue / net profit verified | 0 / 0 | Financial flags remain false |

## Run #28 quality findings

- Overview-scoped classifier reduced score saturation, and AWS SDK Ruby is now `REVIEW_REQUIRED`.
- Official plugin catalogues and job/opportunity directories are excluded.
- Sponsor badge images could still create an open-source funding signal for an otherwise unrelated repository.
- Some high-score rows had unavailable or unprocessed READMEs and must remain discovery leads, not candidate shortlist entries.

## v2.1 candidate admission contract

The published shortlist now requires all of the following: explicit software type; non-superseded repository identity; relevance other than `REVIEW_REQUIRED` or reference; minimum score; `FETCHED_AND_ANALYZED` README; valid 64-character raw-byte SHA-256; current classifier version `2.1-badge-and-readme-integrity-gated`; and matching `pushed_at` / `analyzed_pushed_at` when both exist.

Metadata-qualified leads that fail README/hash/version checks remain in a separate verification queue.

Additional changes: sponsor-only Markdown/HTML badges are removed from the overview signal; substantive funding prose remains; candidate category pages use `revenue_signal_categories` rather than all deep-README tags.

## Run #28 queue baseline

- README hash pending: 5,801
- Hashed v2.0 classification refresh: 5,172
- Current v2.0 classification: 1,496
- README unavailable: 166
- Catalogue: 12,635

## Immediate next actions

1. Run #29 regression tests and the 33-family / 132-pass scan.
2. Verify metadata-only and stale-classifier rows cannot rank.
3. Verify Sponsor-only badges do not trigger funding signals, while a substantive Funding section does.
4. Verify category pages use overview revenue signals only.
5. Confirm Aimeos, Paymenter and Dokan progress through README hashing and current classification.

## Evidence boundary

A relevance score is a discovery signal, not an earnings prediction. Stars, forks, downloads, README claims, GMV, payment volume and trading volume do not prove revenue or profit. Discovered code is never executed.
