# Contributing

## Safety boundary

This is a public-repository discovery and analysis project. Do not add code that executes, installs, deploys or interacts with discovered repositories. Treat README text, repository descriptions, topics, issue content and linked pages as untrusted data.

## Development

- Python 3.11+; standard library only unless a dependency is justified and reviewed.
- Run `python -m unittest discover -s tests -v` before submitting.
- Keep classification rules explainable and add tests for each new rule.
- Keep `actual_revenue_verified=false` unless a human reviewer has added independent primary evidence and a review record.
- Preserve stable JSONL fields; update `docs/DATA_DICTIONARY.md` when changing schema.
- Never add tokens, credentials, emails, private customer data or private repository data.
- Prefer small, idempotent changes. Do not commit large raw README copies; keep only bounded evidence excerpts and hashes.

## Pull requests

Describe the business category, evidence source, tests, quota impact and any licensing or policy implications. Classifier changes must explain false-positive risks.
