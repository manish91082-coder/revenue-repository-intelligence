# Execution Plan

## Phase 0 — Bootstrap (current)

- [x] Define mission, scope and no-drift boundary.
- [x] Define revenue capability and verification taxonomy.
- [x] Design JSONL canonical storage plus CSV/Markdown/JSON outputs.
- [x] Implement Python scanner and GitHub Actions workflow scaffold.
- [x] Add tests and operating documentation.
- [ ] Create public GitHub repository `manish91082-coder/revenue-repository-intelligence`.
- [ ] Publish bootstrap files to default branch.
- [ ] Verify the first GitHub Actions execution.

## Phase 1 — First live scan

- [ ] Run default scan: 33 query families × 4 bounded search passes, one page per metadata/README/fork search pass.
- [ ] Inspect query failures, API throttling and workflow duration.
- [ ] Check deduplication and search provenance.
- [ ] Check README coverage and backlog.
- [ ] Review category distributions and false positives.
- [ ] Freeze initial JSONL schema as v1.0 after first successful run.

## Phase 2 — Expand discovery coverage

- [ ] Use 2–3 pages per query where result diversity warrants it.
- [ ] Add more search phrases from false-negative review.
- [ ] Add a rotating strategy for queries with different `sort` and date windows.
- [ ] Evaluate repository search and code search separately; code search requires a different quota and auth model.
- [ ] Track query-to-repo yield, unique yield, duplicate rate and category coverage.

## Phase 3 — Deep verification and scoring

- [ ] Add source-path inspection for high-priority projects (README only is insufficient for technical due diligence).
- [ ] Add release, commit cadence, CI status, issue/PR health and dependency/security metadata.
- [ ] Add human review queue for license, deployment, security and business model.
- [ ] Add independent revenue-evidence records with explicit reviewer controls.
- [ ] Build a reuse score distinct from revenue relevance and actual revenue evidence.

## Phase 4 — Integration intelligence

- [ ] Map candidate repositories to Mission AI / Nexus capabilities.
- [ ] Identify overlap, dependency chains and incompatible licenses.
- [ ] Generate reuse/fork/reject decisions with testable rationale.
- [ ] Produce integration plans only; no automatic deployment or transaction.

## Phase 5 — Scale architecture (only when necessary)

- [ ] If Git repository storage/clone size is no longer practical, migrate the canonical data store to PostgreSQL/object storage while retaining JSON exports.
- [ ] Add a searchable UI only after catalog quality and volume justify it.
- [ ] Add optional LLM-assisted classification only as a secondary layer, with deterministic baseline, source excerpts, spend cap and human override.

## Acceptance criteria

- Successful scheduled/manual workflow execution.
- Repositories deduplicated and stored with source provenance.
- Category index, JSONL, CSV, summary and state files all updated.
- `actual_revenue_verified` never auto-promoted.
- Scanner never executes discovered code.
- Tests pass.
- Workflow and data history are publicly accessible.
