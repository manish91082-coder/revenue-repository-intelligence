# Classification Taxonomy

A repository may be assigned to multiple categories. The scanner's rules are intentionally explainable and editable in `src/scanner.py`.

| Category key | Category | Example revenue path |
|---|---|---|
| `ai_agents_automation` | AI agents and workflow automation | Sell agent runs, automate billable operations or provide AI implementation services |
| `saas_billing` | SaaS and subscription businesses | Recurring software subscriptions |
| `usage_based_billing` | Usage-based billing and metering | Charge per API call, token, task, seat or unit |
| `payment_infrastructure` | Payments, checkout and invoicing | Collect, reconcile or invoice customer payments |
| `affiliate_referral` | Affiliate, referral and partner commissions | Commission on attributed sales |
| `lead_generation_sales` | Lead generation, prospecting and sales | Sell qualified leads or acquire customers for a service |
| `marketing_automation` | Marketing, CRM and retention | Campaigns, lifecycle marketing, customer feedback, web/product analytics, conversion tracking and repeat purchases |
| `content_automation` | Content creation and publishing automation | Produce and distribute audience-building assets |
| `content_monetization` | Content, audience and advertising monetization | Advertising, sponsorship or premium content |
| `creator_membership` | Creator, newsletter and paid memberships | Paid newsletters, subscriptions and memberships |
| `ecommerce_marketplace` | E-commerce, D2C and marketplaces | Product, marketplace and order sales |
| `print_on_demand` | Print-on-demand and dropshipping | Made-to-order products and supplier fulfilment |
| `digital_products` | Digital products and delivery | Templates, downloads, software keys and digital goods |
| `api_developer_monetization` | Developer tools, API and software monetization | Paid API access, SDKs, licenses and developer services |
| `data_services` | Data products, enrichment and research services | Sell datasets, research or data-enrichment services |
| `trading_quant` | Algorithmic trading and quant systems | Trading or market-making activity; profit is highly uncertain |
| `defi_finance` | DeFi, crypto and on-chain finance | Protocol fees, staking or liquidity activity; severe financial risk |
| `donations_fundraising` | Donations, crowdfunding and fundraising | Donations, recurring contributions or fundraise campaigns |
| `booking_on_demand` | Booking, reservation and on-demand services | Booking fees, service commissions and rentals |
| `education_training` | Education, courses and training monetization | Paid courses, memberships and cohort training |
| `hosting_infrastructure` | Hosting, cloud and infrastructure services | Hosting, compute, GPU and infrastructure billing |
| `business_automation` | Business operations and revenue enablers | ERP, accounting, customer support, helpdesk, supply chain, order and back-office automation services |
| `games_ad_monetization` | Games, apps and in-app monetization | In-app purchases, ads and virtual goods |
| `freelance_services` | Freelance, gig and service marketplaces | Service commissions, escrow and task fees |
| `open_source_funding` | Open-source sponsorship, grants and maintainer funding | Sponsorships and grants for maintainers |
| `bounty_rewards` | Bug bounties, bounty and reward platforms | Cash rewards for issues, code or security reports |

## Revenue relevance labels

- `DIRECT_MONETIZATION`: repo documentation suggests it can collect or administer money directly.
- `CUSTOMER_ACQUISITION_AND_CONVERSION`: primarily finds, qualifies, converts or retains customers.
- `REVENUE_ENABLING_INFRASTRUCTURE`: provides tools or infrastructure that can support a revenue-generating business.
- `AUDIENCE_OR_DEMAND_GENERATION`: supports content, audience or demand generation.
- `SPECULATIVE_FINANCIAL_ACTIVITY`: performs trading, DeFi or similar financial activity; does not imply profit.
- `REVIEW_REQUIRED`: signals are too weak or ambiguous for a confident revenue path.

## Automation levels

- `HIGH_DOCUMENTED_AUTOMATION_SIGNAL`: multiple automation indicators in public metadata/README.
- `SOME_AUTOMATION_SIGNAL`: one or more workflow/automation indicators.
- `MANUAL_OR_UNCLEAR`: no meaningful automation proof in the inspected text.

These are text-based indicators, not runtime measurements or product certifications.


### Expanded evidence terms (v1.1)

The 16 December 2026 research expansion added explicit category signals for accounting/bookkeeping and accounts receivable/payable; customer support, live chat and helpdesk workflows; web/product analytics, revenue attribution and conversion tracking; and customer feedback/survey platforms. These terms broaden detection of revenue-enabling operations without equating measurement, support or surveys with direct revenue.
