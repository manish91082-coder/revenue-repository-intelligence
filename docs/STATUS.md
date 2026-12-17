# Current Project Status

**As of:** 2026-12-17  
**Checkpoint:** `GRRI-PHASE-1-004`  
**Overall:** LIVE; RUN #20 SUCCESSFUL; RUNS #21–#23 FAILED CLOSED AT TESTS; RUN #24 ACCEPTANCE PENDING

| Area | Current state | Evidence |
|---|---|---|
| Mission / no-drift rules | COMPLETE | `docs/PROJECT_RULES.md` |
| Search taxonomy | LIVE — 33 query families / 132 passes | `config/search_queries.json` |
| Revenue taxonomy | LIVE — 26 categories | `src/scanner.py`, `docs/CLASSIFICATION_TAXONOMY.md` |
| Scanner + raw-byte README SHA-256 | LIVE | `src/scanner.py` |
| GitHub Actions | ACTIVE; serialized, daily + manual | `.github/workflows/revenue-repository-scan.yml` |
| Checkout latest main after concurrency lock | VERIFIED | Run #20 job log |
| Generated-data rebase/push | VERIFIED | Runs #18 and #20 successful publication |
| Latest completed successful scan | RUN #20 | [Run 49960847131](https://github.com/manish91082-coder/revenue-repository-intelligence/actions/runs/49960847131) |
| Latest catalogue | 9,553 immutable repository IDs | `data/reports/latest_summary.json` |
| README: verified / hash pending / unavailable | 6,160 / 3,236 / 157 | Run #20 artifact; exact partition totals 9,553 |
| Hashed README type-review backlog | 0 | Run #20 report |
| Unknown repository types | 28, with 3 above the legacy score threshold | Held out of shortlist |
| Superseded owner/name identities | 2 | Run #20 report |
| Explicit reference/resource/security exclusions | 849 | Run #20 report |
| Rankable typed software leads | 5,301 | Keyword-based triage pool, not vetted recommendations |
| Actual revenue / net profit independently verified | 0 / 0 | All financial flags remain false |
| Latest fixes | Run #24 pending | Directory false-positive rules, revenue-claim precision, unavailable README accounting, broad query recall and corrected test fixture |

## Findings from run #20

- The scan completed 132 search requests, received 8,002 results and saw 4,101 unique repositories during that run.
- Its catalogue contains 9,553 unique GitHub repository IDs.
- The README partition reconciles: 6,160 verified + 3,236 pending + 157 unavailable = 9,553.
- Two known opportunity directories (`vanshb03/Summer2027-Internships` and `perixtar/Tech-OA-Interview-Questions`) were incorrectly classed as software candidates and are being addressed in run #24.
- Generic words such as “profit”, “earnings”, “GMV” and “trading volume” were too permissive as revenue-claim markers. Run #24 tightens those markers to contextual revenue/monetary phrases.
- Three commercial leads (Aimeos, Paymenter, Dokan) were independently checked against GitHub metadata and README, but are not yet confirmed as records in the run #20 catalogue. Search recall is being corrected, not silently patched into the registry.

## Acceptance history

- Run #21 failed before discovery due to a generator-length assertion in the newly added test.
- Run #22 failed before discovery because the unavailable-README assertion ran before its local list was assigned.
- Run #23 failed before discovery because the checked-in run #20 report did not yet contain the new unavailable metric. The baseline summary, report and state are now reconciled.

## Immediate next actions

1. Validate run #24 regression tests and the fresh 33-family scan.
2. Reconcile README verified + pending + unavailable against catalogue total.
3. Confirm the two directory false positives are filtered and recheck the Aimeos, Paymenter and Dokan repo IDs.
4. Continue bounded README hashing; keep unknown-type and unavailable records out of candidate ranking.
5. Begin evidence-led source, license, maintenance, deployment-cost, buyer and unit-economics audits only after the shortlist quality checks.

## Hard evidence boundary

Stars, forks, downloads, README language, payment volume, trading volume, GMV and testimonial claims do not establish realized revenue or net profit. Candidate scores are deterministic keyword signals for review, not rankings of guaranteed earning potential.
