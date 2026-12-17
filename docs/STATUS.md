# Current Project Status

**As of:** 2026-12-17  
**Checkpoint:** `GRRI-PHASE-1-005`  
**Overall:** RUN #24 SUCCESSFUL; CATALOGUE PUBLISHED; CLASSIFICATION PRECISION / VERSIONED REFRESH IMPLEMENTED IN NEXT CODE REVISION

| Area | Current state | Evidence |
|---|---|---|
| Mission / no-drift rules | COMPLETE | `docs/PROJECT_RULES.md` |
| Discovery taxonomy | LIVE — 33 families / 132 passes | `config/search_queries.json` |
| Latest successful scan | RUN #24 | [Run 49965253506](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/49965253506) |
| Run #24 artifact | `revenue-repository-catalog-24`, ID `17075903642` | GitHub Actions artifact |
| Latest generated-data commit | `15dfafb244a9ed755e51bf8f5af1d46d6a096777` | `main` |
| Catalogue | 11,136 immutable repository IDs | Run #24 artifact |
| README verified / hash pending / unavailable | 7,313 / 3,658 / 165 | Exact partition = 11,136 |
| Search requests / results / unique this run | 132 / 8,806 / 4,646 | Run #24 summary |
| Targeted leads | Aimeos, Paymenter, Dokan all found by immutable ID | README hashes remain pending |
| Unknown repository types | 28 | Excluded from candidate ranking |
| Excluded reference/resource/security/opportunity directories | 943 | Run #24 summary |
| Historical keyword candidate count | 6,844 | Includes 53 `REVIEW_REQUIRED` records; not a validated shortlist |
| Score-100 saturation | 863 | Artifact recount |
| Verified actual revenue / net profit | 0 / 0 | All flags remain false |

## Run #24: artifact audit

The README integrity partition is exact:

- Full raw-byte SHA-256 verified: 7,313
- Hash pending / not attempted: 3,658
- README unavailable / not found: 165
- Total: 11,136

The three targeted repository IDs are present:

- `aimeos/aimeos-laravel`, ID `31541210`: MIT in LICENSE; README pending in the catalogue.
- `Paymenter/Paymenter`, ID `547094968`: MIT in LICENSE; requires PHP 8.3+ and Laravel 13 per composer manifest; README pending in the catalogue.
- `getdokan/dokan`, ID `80500715`: GPLv2-or-later in the plugin header and WordPress readme; GitHub license metadata is null; README pending in the catalogue.

## Quality defects discovered

Run #24's 6,844 keyword-qualified leads were not a sound commercial shortlist:

- 53 records had `REVIEW_REQUIRED` but passed the old score-only candidate gate.
- 863 records saturated at score 100.
- Full README tables caused unrelated mentions to inflate relevance. Examples include `aws/aws-sdk-ruby` and `cursor/plugins`.
- Job-list datasets such as `vanshb03/New-Grad-2027`, `maurobonfietti/remote-jobs` and `jobright-ai/2026-Software-Engineer-New-Grad` were misclassified as software products.
- The earlier internship and interview-list false positives are now correctly excluded in run #24.

## Phase 1-005 corrections now committed for acceptance

1. Only metadata plus a concise README overview/features extract can increase the relevance score; full README content remains available for tags and directory filtering.
2. `REVIEW_REQUIRED` is a hard exclusion from the candidate shortlist even when a legacy score exceeds threshold.
3. Official plugin catalogues and collections of jobs/new-grad/remote-job opportunities are excluded as directories, not sold as software products.
4. Classification version `2.0-overview-scoped` triggers reanalysis of already-hashed records. The README hash backlog remains separate from the classification-refresh backlog.
5. The README queue prioritizes unknown repository types first, then positively classified candidate records for refresh.

## Current queue baseline before the next scan

- Raw-byte README hash backlog: 3,658
- Hashed README classification-refresh backlog: 7,313
- Hashed README type-review backlog: 0
- Unavailable README files: 165
- Combined analysis queue: 10,971

The 7,313 classification-refresh records are already hashed. Refreshing them does not mean the README hash is missing; it means their old relevance score must be recomputed using the stricter classifier.

## Next actions

1. Run the new regression suite and 33-family scan.
2. Verify the README hash / classification-refresh partition.
3. Check that plugin/job directories and REVIEW_REQUIRED records are excluded.
4. Confirm refreshed scores for AWS SDK Ruby, Cursor plugins and new-grad/remote-job datasets.
5. Confirm Aimeos, Paymenter and Dokan receive full-byte README hashes.
6. Continue source, license, dependencies, maintenance, deployment-cost, buyer-path and unit-economics audits only after candidate precision improves.

## Evidence boundary

Stars, forks, downloads, README claims, GMV, payment volume and trading volume do not prove realized revenue or net profit. The registry never auto-promotes either financial verification flag.
