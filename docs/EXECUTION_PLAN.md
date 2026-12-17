# Execution Plan

## Phase 0 — Bootstrap — COMPLETE

- [x] Define mission, scope and no-drift boundary.
- [x] Define revenue capability and evidence-verification taxonomy.
- [x] Build JSONL canonical store plus CSV/Markdown/JSON exports.
- [x] Implement scanner and GitHub Actions workflow.
- [x] Publish source, tests, configuration and operating documentation.
- [x] Create public repository and preserve initial commit.
- [x] Verify hosted scans and rebase-safe data publication.

## Phase 1 — Discovery engine — LIVE

- [x] Run 33 query families × 4 bounded search passes, one page per pass.
- [x] Run tests before discovery.
- [x] Deduplicate by immutable GitHub repository ID.
- [x] Maintain complete raw-byte README SHA-256.
- [x] Fail closed for unknown/excluded repository types.
- [x] Reconcile owner/name reuse while preserving historical IDs.
- [x] Publish run #24 successfully with 11,136 records.
- [ ] Validate overview-scoped relevance classifier and hard REVIEW_REQUIRED exclusion in run #26.
- [ ] Confirm versioned refresh reduces false positive/saturated scores in run #26.
- [ ] Verify targeted repository README SHA-256 completion.

## Phase 2 — Evidence-led catalogue quality

- [ ] Continue raw-byte README hashing; retain unavailable files separately.
- [ ] Complete classification-version refresh for existing 7,313 hashed records.
- [ ] Review unknown-type records with accessible metadata or newly available README evidence.
- [ ] Add source-path and dependency metadata for high-priority leads without executing target code.
- [ ] Track release/commit cadence, CI status, issue/PR health and known vulnerabilities.
- [ ] Maintain human review queue for license, deployment, security and business-model assumptions.
- [ ] Add independent revenue-evidence records with reviewer provenance; never auto-promote flags.

## Phase 3 — Commercial reuse diligence

- [ ] Build a reuse score distinct from revenue relevance and actual revenue evidence.
- [ ] Audit full licence and transitive dependency obligations.
- [ ] Estimate deployment, hosting, model/API, payment, support and maintenance costs.
- [ ] Validate buyer demand, distribution path, settlement, refunds, tax and net unit economics.
- [ ] Produce reuse / fork / integrate / reject decisions with testable rationale.

## Phase 4 — Mission AI / Nexus integration intelligence

- [ ] Map vetted candidates to orchestration, billing, commerce, acquisition and operations capabilities.
- [ ] Identify overlap, dependency chains and licence conflicts.
- [ ] Prepare integration plans only. No automatic deployment, outreach or transaction from GRRI.

## Phase 5 — Scale only when justified

- [ ] Increase pages per query only after deduplication, precision and rate-limit checks.
- [ ] Introduce query rotation/date windows where evidence shows additional recall.
- [ ] Migrate from Git-managed files only when repository size or access patterns justify it.
- [ ] Add a searchable UI only after data quality and volume justify it.

## Acceptance criteria

- All tests pass before network discovery.
- Search provenance, caps and failures are recorded.
- JSONL, CSV, category index, reports and state update together.
- README verified + hash pending + unavailable reconciles exactly to catalogue total.
- Classification refresh backlog is separately reported from hash backlog.
- Only explicitly typed software with a non-REVIEW_REQUIRED relevance enters the candidate ranking.
- `actual_revenue_verified` and `net_profit_verified` never auto-promote.
- No discovered code is executed.


## Phase 1 quality gate — v2.1

- [ ] Require a full raw-byte README SHA-256 and current classifier version before candidate ranking.
- [ ] Keep metadata-qualified but unverified leads in a separate queue.
- [ ] Strip Sponsor/image badges from overview signals but retain substantive funding descriptions.
- [ ] Use overview-scoped revenue-signal categories in category pages.
- [ ] Validate all changes in run #29 before accepting the new candidate shortlist.


## v2.1 acceptance correction

- [ ] Validate the current README/hash/version fixture in repository-name-reuse regression.
- [ ] Validate baseline refresh count of 6,668 and combined queue of 12,469.
- [ ] Run #30: tests first, then 33-family discovery, artifact inspection and generated-data publication.
