# Execution Plan

## Phase 0 — Bootstrap — COMPLETE

- [x] Define mission, scope and no-drift boundary.
- [x] Define revenue capability and evidence taxonomy.
- [x] Build JSONL canonical store and CSV/Markdown/JSON exports.
- [x] Implement scanner, regression suite and GitHub Actions.
- [x] Publish operating documentation and continuity records.
- [x] Establish latest-main checkout, serialized concurrency, artifact upload and rebase-safe publication.

## Phase 1 — Discovery engine — OPERATIONAL

- [x] 33 query families × 4 bounded search passes = 132 search requests.
- [x] Search public GitHub metadata and README content without executing source.
- [x] Deduplicate by immutable GitHub repository ID.
- [x] Track owner/name reuse and superseded historical identities.
- [x] Track full raw-byte README SHA-256 coverage.
- [x] Separate unknown, directory, opportunity and software repository types.
- [x] Run #30 completed with 13,513 repository IDs and no search errors.

## Phase 1.5 — Candidate integrity — OPERATIONAL, PRECISION REVIEW CONTINUES

- [x] Use overview-scoped relevance signals instead of incidental full README tables.
- [x] Exclude Sponsor image badges as substantive open-source funding evidence.
- [x] Hold REVIEW_REQUIRED, excluded repository types and superseded identities out of candidate ranking.
- [x] Require current classifier version, fetched README and valid full raw-byte SHA-256.
- [x] Require analysed repository revision to match current pushed revision when available.
- [x] Independently recount run #30 artifact: all 1,327 candidate rows pass the current admission contract.
- [ ] Filter third-party API profiles such as `api-evangelist/octane` without excluding genuine API products and SDKs.

## Phase 2 — Evidence-led catalogue quality — LIVE

- [ ] Complete raw README hashing: 6,850 remain pending; 169 are unavailable.
- [ ] Complete classifier v2.1 refresh: 4,997 hashed records remain on older versions.
- [ ] Process the 4,575 metadata-qualified leads awaiting README verification.
- [ ] Prioritize README processing for Aimeos, Paymenter and Dokan.
- [ ] Review unknown repository types and newly discovered reference/profile patterns.
- [ ] Track release cadence, CI, issues/PR health, security disclosures and dependency risk without executing candidate code.
- [ ] Keep human-review provenance for license, security and business-model checks.

## Phase 3 — Commercial reuse diligence — NOT STARTED

- [ ] Separate reuse/implementation fit from revenue relevance and actual revenue evidence.
- [ ] Audit full license text and transitive dependency obligations.
- [ ] Assess source architecture, build process, security posture, maintenance and support burden.
- [ ] Estimate hosting, model/API, payment, support, refunds, tax and operating costs.
- [ ] Validate buyer demand, distribution, payment settlement and net unit economics.
- [ ] Produce reuse / fork / integrate / reject decisions with evidence and testable rationale.
- [ ] Independently verify realized revenue only when primary corroboration is available.

## Phase 4 — Mission AI / Nexus integration intelligence — NOT STARTED

- [ ] Map vetted candidates to orchestration, billing, commerce, customer acquisition and operations capabilities.
- [ ] Identify overlaps, dependency chains, license conflicts and integration effort.
- [ ] Prepare integration plans only; GRRI does not automatically deploy or transact.

## Phase 5 — Scale — GATED BY QUALITY

- [ ] Increase pages per query only after false-positive, recall, deduplication and rate-limit reviews.
- [ ] Add query rotation/date windows when measurable recall gains justify it.
- [ ] Migrate storage or add a searchable UI only when repository scale warrants it.

## Acceptance criteria

- Tests pass before any discovery scan.
- Search provenance and errors are recorded.
- JSONL, CSV, category indexes, reports and state update together.
- README verified + pending + unavailable reconciles exactly to catalogue total.
- Raw README hash backlog and classifier-refresh backlog remain separate.
- Only current-version, full-byte-verified records enter the candidate shortlist.
- Actual revenue and net-profit verification are never auto-promoted.
- No discovered repository code is executed.
