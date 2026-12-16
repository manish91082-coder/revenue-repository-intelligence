# Project Memory — Design Decisions and Context

This file preserves project-level context between sessions. Read it before changing architecture or scope.

## Why this project exists

The owner wants to identify public GitHub repositories capable of generating revenue directly or enabling a revenue-generating workflow. The eventual purpose is to reuse proven capabilities inside a separate autonomous revenue ecosystem (Mission AI / Nexus Autonomous Cloud Work Engine), while reducing wasted time on attractive but unverified "make money" claims.

## Locked decisions

1. **Public GitHub ecosystem only.** Private repositories are out of scope.
2. **Standalone public repository.** Intended target: `manish91082-coder/revenue-repository-intelligence`.
3. **GitHub Actions is the execution host.** No local laptop is required for scheduled scans after publication.
4. **No paid LLM is required.** Deterministic rules are the initial baseline. Optional LLM enrichment may be considered only later, with explicit spend cap and provenance.
5. **Search plus README analysis.** Search repository metadata and README content (`in:readme`), then fetch selected README text to preserve context and evidence excerpts.
6. **Multi-category records.** One repository may belong to many commercial categories.
7. **Canonical storage in JSONL.** CSV and Markdown are derived exports, not competing sources of truth.
8. **Daily scans, manual deep scans.** The regular scan is bounded; operators can expand pages and README batch size.
9. **Revenue evidence is not capability.** Automated output never declares actual revenue or profit verified.
10. **No code execution.** The scanner never clones, installs, imports, builds, runs, deploys or tests discovered repositories.
11. **No business actions.** This project does not send emails, post on social platforms, process money, trade, buy services or contact prospects.
12. **Human verification stays explicit.** License, security, legal, privacy and independent revenue evidence are separate review gates.

## Owner intent / operating preference

- Prefer zero-cost and open-source-first infrastructure.
- Prefer GitHub-native scheduled automation and continuity files.
- Execute rather than only recommend, but never claim an action was completed without remote verification.
- Maintain strict project scope, state and next execution point.
- Prioritize real commercial capability and verified financial outcomes over demos, popularity or README marketing.

## Initial revenue landscape categories

AI agents and automation; SaaS/subscriptions; usage billing; payment infrastructure; affiliate/referral; B2B lead generation/sales; CRM/marketing; content production; content monetization; paid memberships; e-commerce/marketplaces; print-on-demand/dropshipping; digital products; developer/API monetization; data services; trading/quant; DeFi; donations/fundraising; booking/service marketplaces; education/training; hosting/cloud; business operations/ERP; games/in-app purchases.

## First integration candidates discovered in preliminary research

The separately stored `seed/initial_candidates.json` contains starting research leads such as OpenOutreach, MoneyPrinterV2, MoneyPrinterTurbo, Ghost, WooCommerce, Medusa, Saleor, OpenShip, n8n, Mautic, listmonk, Polar, Meteroid, Recurso, TakeSlice, Freqtrade and Hummingbot. These are not a verified revenue list. The automated scan must rediscover them and attach current metadata before they enter the canonical catalog.

## Architecture invariants

- `repository_id` is the preferred deduplication key.
- `full_name` is the fallback identity.
- Search provenance is recorded in every row.
- `first_discovered_at` must not be overwritten.
- README analysis is revision-aware; changed `pushed_at` requires a new README check.
- Previous good rows must not be lost because one query fails.
- `actual_revenue_verified` stays false unless independent evidence is human-reviewed.
- GitHub Action permissions remain minimal.

## Current known blocker

The GitHub login was identified as `manish91082-coder`. The connected GitHub tool does not provide a create-repository operation. Browser automation to `github.com/new` was attempted but did not start because the automation wallet balance was negative. Therefore the local scaffold is prepared, but no remote project has yet been created or run. See `PROJECT_CONTINUITY.md` for the exact resume point.
