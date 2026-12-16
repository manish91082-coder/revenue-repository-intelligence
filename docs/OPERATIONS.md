# Operations and Runbook

## Scheduled operation

- Daily schedule: `02:20 UTC` (`07:50 Asia/Kolkata`). GitHub may delay scheduled Actions under service load.
- Trigger: `.github/workflows/revenue-repository-scan.yml`.
- Default search: one page (maximum 100 results) per configured query and sort.
- Default README cap: 500 per run.
- Runtime: bounded by 40-minute workflow timeout; API throttling/backoff is expected.

## Manual run

Actions → Revenue Repository Intelligence Scan → Run workflow.

- `pages_per_query`: begin with 1; use 2–3 to broaden discovery; 10 is the configured ceiling.
- `readme_limit`: begin with 500; raise gradually after observing runner time and output size.

## Local validation

```bash
python -m unittest discover -s tests -v
python src/scanner.py --dry-run
```

For a real local scan, set `GITHUB_TOKEN` in the shell. Do not paste it into chat, source files, commit history or logs.

## Where to inspect results

- Canonical database: `data/catalog/repositories.jsonl`
- Spreadsheet: `data/catalog/repositories.csv`
- Category view: `data/catalog/CATALOG_BY_CATEGORY.md`
- Latest metrics: `data/reports/latest_summary.json`
- Dated report: `data/reports/YYYY-MM-DD-summary.md`
- Checkpoint: `data/state/scan_state.json`
- GitHub Actions logs and uploaded artifact: Actions run page

## Interpreting the results

1. Filter to `revenue_relevance_score >= 35` for a first review queue, not a final decision.
2. Inspect category match terms and README evidence excerpts.
3. Check `archived`, `pushed_at`, `license_review`, dependencies and external API costs.
4. Read source code only after selecting a candidate for separate security review. This scanner itself never does so.
5. Do not treat `actual_revenue_verified=false` as proof the project earns nothing. It means this public research pipeline has not verified realised revenue.

## Common issues

### GitHub Search rate limit

The search API has its own rate limit, lower than core REST API. The scanner sleeps between query requests and respects `Retry-After` / rate-reset headers. If it stops on 403/429, reduce page/query breadth or wait for reset. Do not remove the throttle.

### README unavailable

Some repositories have no conventional README filename, private submodules, unusual branch/path casing, or raw endpoint restrictions. The scanner records `NOT_FOUND_OR_UNAVAILABLE`; it does not infer the repo has no capabilities.

### Action cannot push catalog changes

Ensure workflow permissions allow `contents: write` under repository settings. The job's `permissions` block is already set to the minimum scope used.

### Scheduled scan did not run

Check Actions enablement, default-branch workflow presence, GitHub service schedule delays and repository activity. Run manually to recover.

### Merge/deduplication errors

Stop further widening; preserve the last good JSONL file from Git history, run tests, inspect duplicate IDs and restore from a known good commit if necessary.

## Incident handling

For malformed records, keep the prior catalog, isolate the invalid JSONL line and record the repair in a dated report. Never wipe the catalog to make a scan pass. For accidental secret exposure, revoke the credential immediately and follow `SECURITY.md`.
