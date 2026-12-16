# Initial Discovery Evidence — 16 December 2026

## Scope and method

A connector-assisted research pass executed 20 broad thematic GitHub repository search queries plus 18 first-round and 20 second-round category-gap searches. Forty-one selected public repositories were then individually checked against the GitHub REST repository metadata endpoint and their current default-branch README. This was a bounded sample, not a full scan and not an exhaustive search of GitHub. The metadata reflects the collection point on 16 December 2026; counters can change.

The full machine-readable notes are in `data/reports/initial-discovery-evidence-2026-12-16.json`; the canonical structured records are now in `data/catalog/repositories.jsonl` and `repositories.csv`.

## Findings

- 58 thematic/category-gap queries were executed; 41 selected repository metadata records and 41 README/README.rst documents were checked.
- All candidates are public and not archived according to the metadata checked in this research batch; recent activity varies by repository.
- Candidate capability paths include affiliate/referral, B2B lead generation, creator subscriptions, content creation, ecommerce, order fulfilment, workflow automation, email marketing, SaaS billing, metering and algorithmic trading.
- The strongest direct commercial infrastructure group includes Polar, Lago, Meteroid, Flexprice, Recurso and TakeSlice. These provide billing, payment, metering or affiliate-program infrastructure; they do not themselves supply customers.
- Commerce primitives are represented by WooCommerce, Medusa and Saleor; fulfilment routing by OpenShip.
- Demand-generation and content workflows include MoneyPrinterV2, MoneyPrinterTurbo, OpenOutreach, Mautic, listmonk, Ghost and n8n.
- Trading infrastructure includes Freqtrade, Hummingbot and OctoBot. These are speculative financial activity and must not be treated as predictable income systems.

- The second research batch expands coverage into bug bounties/freelance contracts (Algora), booking (Cal.diy), education (Moodle, Open edX), hosting infrastructure (Coolify, CapRover), data extraction (Crawlee, Crawl4AI, Firecrawl), event ticketing (pretix), and open-source funding/bounties (Open Collective frontend).

## Supplemental examples

| Repository | Documented capability | Material qualification |
|---|---|---|
| Algora | GitHub bounties, paid OSS work, contracts and payout processing | Platform eligibility and payout terms need verification; AGPL-3.0 |
| Cal.diy | Self-hosted scheduling infrastructure | Booking capability is not payment collection; self-hosting required |
| Moodle / Open edX | LMS and course authoring/delivery | Course delivery does not prove paid enrolments; payment integrations separate |
| Coolify / CapRover | Self-hosted PaaS and deployment infrastructure | Servers, backups, bandwidth and support are not free; licence review |
| Crawlee / Crawl4AI / Firecrawl | Crawling, scraping and extraction APIs/frameworks | Data rights, site terms, privacy and compute costs require review |
| pretix | Ticket shop and event ticket presales | README's claimed ticket counts are not revenue/profit evidence; license review |
| Open Collective frontend | Frontend of community funding platform; includes OSS bounty contribution path | Frontend alone is not payment platform; bounty access is conditional |

## Important example-level evidence

| Repository | Documented capability | Material qualification |
|---|---|---|
| MoneyPrinterV2 | YouTube Shorts, X/Twitter scheduling, affiliate workflow, local-business prospecting | No commission or settled income verified; AGPL-3.0 review |
| MoneyPrinterTurbo | Topic-to-video production and cross-platform publishing | Video output is not audience, eligibility or revenue |
| OpenOutreach | Prospect discovery, qualification and email outreach; affiliate-link disclosure | No closed deals/commission settlement; privacy and anti-spam review |
| Ghost | Publishing, membership, newsletter and subscriptions | Subscription capability does not prove paying members |
| WooCommerce / Medusa / Saleor | Ecommerce and payment/order capabilities | Requires products, traffic, provider integration and operations |
| OpenShip | Sales-channel order routing and fulfilment automation | Does not create demand or positive contribution margin |
| Polar / Lago / Meteroid / Flexprice / Recurso | Usage pricing, subscriptions, checkout, invoicing, tax/payment workflows | Payment-provider fees, jurisdiction availability and licensing require review |
| TakeSlice | Affiliate attribution, commission/refund lifecycle and manual payouts | New release-candidate project; code maturity and controls need audit |
| Freqtrade / Hummingbot / OctoBot | Automated trading strategy infrastructure | Financial risk; backtests and volume are not profit |

## Evidence discipline

- 41/41 records are classified as capability documentation, not verified earnings.
- `actual_revenue_verified=false` and `net_profit_verified=false` for every candidate.
- Hummingbot's README states a user-generated trading-volume figure; that is a project-reported activity/volume claim, not revenue, earnings or profit.
- GitHub stars, forks, issue counts and update dates are discovery/maintenance signals, never financial proof.
- Licence/API/hosting/provider costs, deployment security, legal compliance and actual execution results remain separate review gates.

## Limitations

This is not a scan of all GitHub repositories. Search is query-driven, limited by result caps and query wording. README evidence is project-authored. The source code was not executed or comprehensively audited. No customer ledgers, bank settlements, tax filings, independent audited financial statements or net-profit disclosures were verified.


## Third research batch: revenue operations and customer intelligence

| Repository | README-documented capability | Qualification |
|---|---|---|
| frappe/erpnext | ERP, accounting, cash-flow reporting, order management, CRM and operational workflows | GPL-3.0; deployment/integration and services required; not direct customer acquisition. |
| invoiceninja/invoiceninja | Invoicing, quotes, projects and time tracking; hosted and white-label offers referenced | README calls the code source-available; GitHub licence metadata is NOASSERTION/Other; commercial terms require review. |
| akaunting/akaunting | Online accounting software for small businesses and freelancers | GitHub licence metadata is NOASSERTION/Other; exact licence and paid edition restrictions require review. |
| chatwoot/chatwoot | Multi-channel customer-support desk, live chat and support AI agent | Can support retention and conversion; GitHub licence metadata is NOASSERTION/Other. |
| twentyhq/twenty | CRM building blocks, objects, views, workflows and agents | Customer-acquisition enablement, not a lead source or closed-sales proof; licence metadata needs review. |
| plausible/analytics | Privacy-first web analytics, conversion goals, revenue attribution and funnels | Measurement/attribution infrastructure; AGPL-3.0 and privacy configuration require review. |
| umami-software/umami | Web/product analytics for acquisition, behaviour, conversion and retention | Measurement infrastructure; MIT metadata; hosting and privacy controls still matter. |
| formbricks/formbricks | Survey and customer-feedback workflows with no-code, conversion-oriented surveys | Supports customer research; GitHub licence metadata is NOASSERTION/Other; no demand or revenue proof. |
| bagisto/bagisto | E-commerce and multi-vendor marketplace with seller commissions and order handling | MIT; seller acquisition, logistics, payment integrations and returns remain operator responsibilities. |
| openpromoter/openpromoter | Affiliate/referral tracking, commissions, provider integrations, fraud checks and partner payouts | Very new project; maturity and payout/webhook security need review; README fee claims are not independently verified. |

The third batch was selected from 20 category-gap searches. Directus metadata was checked but excluded from the canonical sample because its README could not be retrieved in this pass. An archived crowdfunding candidate was also excluded.
