# Decision Log

| Date | Decision | Reason | Status |
|---|---|---|---|
| 2026-12-16 | Create standalone public repo `revenue-repository-intelligence` | Keep repository intelligence independent and reusable by Mission AI/Nexus | Target selected; remote creation blocked |
| 2026-12-16 | Use GitHub Actions for scheduled scanning | GitHub-native, no local laptop dependency | Workflow prepared |
| 2026-12-16 | Use 29 search families with metadata and `in:readme` searches | Improve recall beyond repository names/descriptions | Configured |
| 2026-12-16 | Store canonical data in JSONL, export CSV/Markdown/JSON | Versioned, auditable, spreadsheet-friendly and Git-native | Implemented |
| 2026-12-16 | Bounded README analysis backlog | Keep daily runtime and external requests bounded | Implemented |
| 2026-12-16 | Deterministic classification first | No paid API or hidden model scoring; explainable rules | Implemented |
| 2026-12-16 | No automated verified-revenue flag | README claims are not independent financial proof | Implemented |
| 2026-12-16 | Never execute discovered repository code | Prevent supply-chain and prompt-injection risks | Implemented and documented |

## 2026-12-16 — No TinyFish; GitHub-native bootstrap fallback

- Owner explicitly instructed that TinyFish must not be used.
- The connected zero-cost GitHub connector was inspected; it has no create-repository operation.
- Existing public repositories with other project scopes will not be repurposed.
- Added a GitHub CLI bootstrap helper for an authenticated GitHub Codespace. It checks the user identity and fails closed if the target repo already exists.

## 2026-12-16 — Zero-cost GitHub connector fallback and live discovery snapshot

- TinyFish excluded as requested; no TinyFish calls are required by GRRI.
- Existing owner repositories must not be repurposed to imitate creation of a new standalone repository.
- The connected GitHub integration supports repository search and writes to existing repositories but exposes no create-repository action; local runtime also has no GitHub CLI/auth/network route.
- Ran a connector-assisted discovery sample in two batches: 38 total broad/category-gap queries; fetched REST metadata and default-branch README/README.rst for 31 selected repositories. All 31 are ingested into the preliminary canonical catalogue; this is separate from the first hosted automated scan.
- Kept actual revenue and net-profit verification false for every candidate; trading volume and README claims are not profit proof.
- Expanded maximum GitHub Actions job timeout from 40 to 120 minutes so a high-page manual run does not conflict with the configured 2.2-second pacing.


## 2026-12-16 — Discovery sample expanded and local package checkpointed

- Expanded the discovery sample from 20 to 31 distinct public repositories after 18 targeted category-gap searches.
- Added bounty/freelance, course platform, scheduling, self-hosted PaaS, data extraction, event ticketing and open-source funding examples.
- Kept revenue-capability evidence separate from independently verified settlement and net-profit evidence. All 31 records remain unverified for actual revenue and net profit.
- Updated the README, research snapshot, canonical continuity and machine-readable next-action queue to checkpoint `GRRI-RESEARCH-004`.
- The initial research READMEs were inspected through the connected GitHub integration; the hosted scanner must refetch and SHA-256 the full bodies before treating them as hashed README analysis.
- Local dry-run status remains `DRY_RUN`; no network search or hosted execution is claimed.


## 2026-12-16 — README integrity accounting tightened

- A connector-reviewed README excerpt is not counted as a scanner-verified README body.
- The scanner now accepts only a full 64-character lowercase SHA-256 digest as evidence that the exact README bytes were fetched and hashed.
- Reports distinguish connector research reviews, SHA-256 verified README bodies and pending README backlog.
- Added regression coverage; 12/12 local tests pass. Latest local dry-run `20261216T123256Z` remains `DRY_RUN` with zero network queries and 31 catalog records.
- Advanced continuity checkpoint to `GRRI-RESEARCH-005`.


## 2026-12-16 — GRRI-RESEARCH-006 — third category-gap expansion

- Executed 20 additional category-gap searches, taking the connector-assisted research total to 58 queries.
- Added ten public repositories with individually checked metadata and README evidence: ERPNext, Invoice Ninja, Akaunting, Chatwoot, Twenty, Plausible, Umami, Formbricks, Bagisto and OpenPromoter. The canonical catalogue now contains 41 unique records.
- Expanded category signals to include accounting/bookkeeping, customer support/helpdesk, web/product analytics, revenue attribution and customer-feedback surveys.
- Tightened short-token matching so the acronym `defi` cannot match the ordinary word `define`; added regression coverage.
- Expanded unit tests to 17; all pass. Local dry-run `20261216T134511Z` rebuilt all exports with zero network queries.
- All 41 actual revenue and net-profit flags remain false. All 41 connector-reviewed README records remain in the first-hosted-run SHA-256 backlog.
- The owner created the dedicated public target repository. It is public on main with admin/push access; the initial remote commit contains only README.md. Continue by publishing a fast-forward child commit; do not touch other repositories.


## 2026-12-16 — GRRI-RESEARCH-007 — raw README integrity correction

- A code audit found the earlier scanner computed SHA-256 over decoded README text, which was not a byte-for-byte digest of the downloaded response.
- Updated README fetching to stream the complete raw HTTP response through SHA-256 while retaining only a bounded decoded prefix for text classification. The catalogue now records `readme_size_bytes` as the full response size.
- Added a regression test with UTF-8 content and a deliberately truncated analysis prefix; the expected digest is computed over the full raw response.
- Added a catalogue invariant test: 41 unique leads, no automatic revenue/net-profit verification and all connector-imported README records pending raw-byte hashing.
- Added a follow-up persistence regression ensuring the full raw digest and byte count are stored with the analysed revision. 20/20 local tests pass. The remote target remains uncreated and the hosted workflow remains unexecuted.


## 2026-12-16 — Public repository created

- Confirmed `manish91082-coder/revenue-repository-intelligence` exists, is public, and uses `main` as its default branch.
- Verified repository ID `1499401743`, admin/push permissions, and initial commit `05b5eb3063ac0b3395f266d5d1b87d7fd906dc1a`.
- The initial commit contains only a placeholder `README.md`; no Actions runs exist yet.
- Next publication must preserve this initial commit and add the complete source tree as a fast-forward child.


## 2026-12-17 — GRRI-PHASE-1-002 — ranking integrity and shortlist eligibility

- Audited the first hosted run (#13) and downloaded its generated catalogue artifact.
- Found a score-reinflation defect: same-revision metadata merges preserved explicit non-product repository-type exclusions but subsequently restored high relevance scores using the maximum old/new score.
- The run-13 catalogue contained 98 reference/resource directories and 4 security-research collections with scores still above the candidate threshold.
- Added a hard exclusion precedence and score clamp; introduced one eligibility predicate for the summary, top-candidate shortlist and category index.
- Added two regression tests. The new GitHub Actions run is the acceptance gate; do not mark the fix complete until tests and generated outputs are inspected.
- Run #13 remains the latest verified successful hosted scan: 6,244 records; 3,186 valid README hashes; 2,952 pending; 106 unavailable; zero independently verified revenue/profit.


## 2026-12-17 — GRRI-PHASE-1-003 — fail-closed unknown repository types

- Run #15 completed successfully: 7,879 records; 4,261 full-byte README SHA-256 verified; 3,498 pending; 120 unavailable; 0 independently verified revenue and 0 net profit.
- Audited artifact `revenue-repository-catalog-15` (artifact ID `17071122302`).
- Found 1,008 records with missing repository type; 555 also passed the keyword-score threshold. These were legacy/untagged records and must not be presented as vetted commercial candidates.
- Independent artifact count: 3,318 records are typed as software/infrastructure and pass the configured threshold. The next hosted report is the authoritative count after applying the new gate.
- Require `SOFTWARE_OR_INFRASTRUCTURE_PROJECT` explicitly for shortlist/category eligibility. Keep unclassified records in the registry but out of candidate counts/top candidates/category index.
- Re-queue successfully hashed records whose type remains unknown; prioritize unknown types ahead of ordinary README backlog. Do not repeatedly retry unavailable README records solely due to unknown type.
- Added regression coverage for fail-closed ranking, README requeue after hashing, and unknown-type queue priority. Run #16 is the acceptance gate.


## 2026-12-17 — GRRI-PHASE-1-003 — immutable repository identity and test recovery

- Run #16 and #17 reached the test gate but failed on test assumptions; neither executed the discovery scan.
- Run #18 passed the regression tests after separating the README SHA-256 backlog from the broader repository-type review queue.
- A legitimate GitHub owner/name reuse was found: `InteliFactu/ventanilla-unica` exists in historical data under two different repository IDs. The immutable repository ID, not owner/name, is the primary identity key.
- Added `repository_lifecycle_state`, name-reuse reconciliation and a test ensuring the older identity is marked `SUPERSEDED_NAME_REUSE` and omitted from active candidate ranking.
- Run #18 is scanning. Its generated artifact/report is the acceptance gate for the reconciliation logic.

## 2026-12-17 — GRRI-PHASE-1-003 — targeted discovery expansion

- Added four query families to address discovery gaps found while inspecting current candidates: Laravel multivendor e-commerce, hosting billing/provisioning, WooCommerce marketplace plugins and India UPI/Razorpay/GST payments.
- Search taxonomy expanded from 29 families / 116 requests to 33 families / 132 requests at one page per pass.
- Added corresponding test assertion and updated README, architecture, execution plan and status. Run #19 is queued to execute this expanded plan.
- Targeted GitHub metadata and README review identified three leads not present in the run-15 catalogue: `aimeos/aimeos-laravel` (MIT, 8,716 stars), `Paymenter/Paymenter` (MIT, 2,893 stars) and `getdokan/dokan` (license undeclared in GitHub metadata; review required). These remain leads until the expanded scan records them with raw README evidence.


## 2026-12-17 — GRRI-PHASE-1-003 — queued scan checkout consistency

- Run #18 passed regression tests and remains in the bounded public scan phase.
- Run #19 was superseded while queued by a newer pending run in the workflow concurrency group. No job started and no scan output was lost.
- Updated the workflow so each serialized scan checks out `main` only after acquiring its concurrency slot, not its potentially stale push-event SHA.
- Workflow commit: `6b4023de70cfd05f91d19a09c37b2a7f8bc6c6fc`.
- Run #20 is queued and will execute the 33-family / 132-pass taxonomy from current main. Its publication rebase still protects against concurrent documentation/data changes.


## 2026-12-17 — GRRI-PHASE-1-004 — candidate precision, README accounting and search recall

- Runs #18 and #20 completed successfully. Run #20 used 33 query families / 132 passes, saw 4,101 unique repositories and published 9,553 immutable repository IDs.
- Audited run #20's artifact and found two opportunity-directory false positives in the software candidate pool: `vanshb03/Summer2027-Internships` and `perixtar/Tech-OA-Interview-Questions`. Added contextual filters and exact regression cases.
- Found that generic `profit`, `earnings`, `GMV` and `trading volume` tokens could mislabel unrelated READMEs as self-reported revenue claims. Replaced them with explicit revenue/monetary-context phrases; claims remain separate from independently verified revenue.
- The README integrity partition reconciled from records: 6,160 hashed + 3,236 pending + 157 unavailable = 9,553. Added an explicit unavailable metric and report equation to prevent silently omitted records.
- Fixed misleading next-action semantics: unknown types whose README was unavailable cannot be classified via the hashed README review queue.
- Broadened supplemental discovery phrases for Laravel ecommerce, hosting billing, WooCommerce marketplace and UPI/payment integration without changing the 33-family / 132-pass architecture.
- Three leads were checked directly against GitHub metadata and README: `aimeos/aimeos-laravel` (ID 31541210), `Paymenter/Paymenter` (ID 547094968), and `getdokan/dokan` (ID 80500715). They are not inserted manually; run #21 must surface the IDs through normal discovery to be accepted.
- Relevance scores are documented as keyword triage signals only. No actual revenue or net profit is independently verified.
- Acceptance criterion: run #21's regression tests and resulting artifact must prove the new rules work before marking this checkpoint complete.


## 2026-12-17 — GRRI-PHASE-1-004.1 — acceptance-test fixture reconciliation

- Runs #21–#23 failed closed before network discovery, exposing three test issues in sequence: using `len()` on a generator, asserting before the local unavailable list was assigned, and a stale baseline report missing `readme_unavailable_records`.
- Corrected the expression and assertion ordering. Recounted run #20's canonical JSONL: 9,553 records = 6,160 `FETCHED_AND_ANALYZED` + 3,236 `NOT_ATTEMPTED` + 157 `NOT_FOUND_OR_UNAVAILABLE`.
- Reconciled run #20's checked-in summary, daily report and scan state with the verified unavailable count of 157.
- Added a regression test for the broad supplemental queries; query taxonomy remains 33 families / 132 passes.
- Run #24 is the acceptance gate. No run #21–#23 discovery scan completed; run #20 remains the latest successful catalogue snapshot.


## 2026-12-17 — GRRI-PHASE-1-005 — overview-scoped scoring and versioned classification refresh

- Run #24 completed SUCCESS: 132 search requests; 8,806 results; 4,646 unique repositories discovered; 11,136 immutable catalogue records; artifact ID `17075903642`; generated data commit `15dfafb244a9ed755e51bf8f5af1d46d6a096777`.
- Recounted the exact README partition: 7,313 full raw-byte SHA-256 verified + 3,658 pending + 165 unavailable = 11,136.
- Confirmed target repository IDs entered through normal scan: Aimeos `31541210`, Paymenter `547094968`, Dokan `80500715`. Actual license files show MIT, MIT and GPLv2-or-later, respectively; README hashing remains pending.
- Audited run #24 catalogue and found 53 `REVIEW_REQUIRED` records admitted by score-only candidate eligibility; 863 rows saturated at score 100. Full README tables caused false direct-monetization signals for SDKs and job/plugin catalogue repositories.
- New classifier scores only metadata plus a concise README overview/features extract. Full README remains available for repository-type exclusions and enrichment tags but cannot inflate commercial relevance merely through deep table references.
- Candidate eligibility now explicitly excludes `REVIEW_REQUIRED`.
- Added regression rules for official plugin catalogues, new-grad/remote-job collections, full-README table noise and candidate-only queue priority.
- Added classification version `2.0-overview-scoped`; all previously hashed and classified README records are queued for recalculation. This is distinct from raw README hash backlog.
- Run #25 is the acceptance gate. Do not claim the score-quality fix complete until the refreshed artifact is audited.


## 2026-12-17 — GRRI-PHASE-1-005.1 — source completeness failure and repair

- Run #25 failed before network discovery. Tests found that the committed scanner still contained the previous `is_rankable_candidate` and `classify_text`, while README analysis and queue functions already referenced the intended overview extractor and classifier version.
- Root missing symbols: `extract_readme_signal_text` and the `CLASSIFICATION_VERSION` assignment. The plugin-catalogue filter was also not present, and the old ranking gate still admitted REVIEW_REQUIRED.
- The failure was fail-closed: no discovery or generated catalogue refresh occurred. Run #24 remains latest successful published data.
- Reconstruct the scanner source in smaller pieces, then inspect the committed source by SHA/branch before accepting a rerun. Add an explicit regression check for the presence and behaviour of the new implementation.
- Run #26 is the next acceptance gate.


## 2026-12-17 — GRRI-PHASE-1-005.2 — classifier source confirmed; align regression expectations

- Verified committed scanner blob `525436fd03fd20d40fd571df29ee6dcfac6fb45e` on main includes `CLASSIFICATION_VERSION`, `extract_readme_signal_text`, overview-scoped classifier, REVIEW_REQUIRED hard gate, and plugin/job directory filters.
- Run #26 failed at two assertions before discovery: the table-noise test expected a payment category found only in a table (which the new overview extractor deliberately excludes); the type-requeue test failed to set the new classification version when simulating a completed refresh.
- Updated both test expectations. No discovery scan or catalogue publication occurred in runs #25 or #26.
- Run #27 is the next acceptance gate.


## 2026-12-17 — GRRI-PHASE-1-005.3 — exact final test correction and run #28

- Run #27 [49989076785] failed before discovery. An earlier broad text replacement had altered a similarly worded assertion elsewhere, but left the AWS SDK overview/table-noise test assertion at line 52 unchanged.
- Replaced the exact assertion block. The test now confirms the overview retains the SaaS category while table-only payment terms do not create a payment category.
- Run #28 [49989234488] checked out current main commit `d3fc3a68f8557bdb6c491a803a9497e316920fdd` and passed all 43 regression tests.
- At the current checkpoint, run #28 discovery is in progress. No artifact or generated-data commit has been observed yet; do not mark the new classifier accepted until the artifact is audited.


## 2026-12-17 — GRRI-PHASE-1-006 — README-integrity admission and badge precision

- Run #28 completed successfully: 43 tests passed; 132 search requests; 8,806 results; 4,735 unique repositories seen; 12,635 catalogue records.
- README partition: 6,668 verified + 5,801 pending + 166 unavailable = 12,635. 5,172 hashed rows still require v2.0 refresh.
- The 6,134 historical score-qualified rows are not a vetted shortlist; metadata-only and stale-classification entries must be held out.
- v2.1 candidate admission requires software type, non-superseded identity, positive non-review relevance, threshold score, raw-byte README hash, current classifier version and matching repository revision.
- Sponsor-only Markdown/HTML badges are removed from README signal extraction; substantive funding prose remains eligible.
- Candidate category pages use overview-scoped revenue signal categories only.
- Metadata-eligible leads remain in the registry and a separately counted README-verification queue.
- Actual revenue/net profit independently verified remains 0 / 0. Run #29 is the v2.1 acceptance gate.


## 2026-12-17 — GRRI-PHASE-1-006.1 — v2.1 acceptance baseline correction

- Run #29 failed closed before discovery with two test failures: a name-reuse fixture lacked README hash/current-version evidence, and the checked-in v2.0 refresh baseline was stale for the v2.1 target.
- Updated the name-reuse fixture to include a complete raw SHA-256 and current classification version.
- Recomputed queue semantics for classifier v2.1: all 6,668 hashed README rows require refresh; raw hash backlog remains 5,801; unavailable README count remains 166; combined queue is 12,469.
- The old run #28 category index is marked as a historical v2.0 snapshot until run #30 regenerates v2.1 category pages.
- Run #30 is the acceptance gate; run #28 remains the latest successful scan.


## 2026-12-17 — GRRI-PHASE-1-007.2 — Run #30 candidate integrity accepted with residual profile gap

- Run #30 [49995513180] completed successfully. All 46 regression tests passed; all 132 discovery passes completed without search errors. It received 8,806 search results and saw 4,370 unique repositories during this scan.
- Artifact `revenue-repository-catalog-30` (ID `17088623554`) and generated-data commit `94d63c05a53c49326324711e172c4654a0f1d0e8` were published.
- Catalogue total is 13,513 immutable repository IDs.
- Artifact-level README partition: 6,494 full-byte SHA-256 verified + 6,850 pending + 169 unavailable = 13,513.
- Current classifier `2.1-badge-and-readme-integrity-gated`: 1,497 current-version hashed README records; 4,997 hashed old-version records remain for refresh.
- Verified candidate shortlist: 1,327; metadata-qualified records awaiting README verification: 4,575. Independently recounted all 1,327 shortlisted rows and confirmed fetched README, valid 64-character SHA-256, current classifier version, current pushed revision (when present), software type, non-superseded identity, score threshold and non-review relevance.
- Category counts in the verified shortlist are led by payments (720), e-commerce (606), SaaS billing (558), AI automation (423) and affiliate/referral (352).
- Aimeos ID 31541210, Paymenter ID 547094968 and Dokan ID 80500715 are present in the catalogue but remain `NOT_ATTEMPTED` for README hashing; they are not in the verified shortlist.
- Residual known false positive: `api-evangelist/octane` (ID 1268470776) remains a current candidate even though its README explicitly discloses it is an independent third-party profile of another company's API, not the API operator. Add provenance/profile exclusion and audit related profiles.
- Actual revenue / net profit independently verified remains 0 / 0.
- Candidate integrity gate is operational; full commercial diligence and revenue verification have not begun.
