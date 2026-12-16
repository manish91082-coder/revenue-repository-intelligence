# Revenue Verification Policy

## Core rule

A repository's ability to perform a commercial function is not evidence that anyone earned money from it. Automated discovery must never promote an unverified repository to `actual_revenue_verified=true`.

## Evidence ladder

| Level | Label | Acceptable evidence | What it proves |
|---|---|---|---|
| E0 | `INSUFFICIENT_EVIDENCE` | Name/description only; vague claim; incomplete docs | No reliable revenue path yet |
| E1 | `CAPABILITY_DOCUMENTED` | README, docs or source paths describe checkout, orders, affiliate tracking, publishing, lead generation or trading | A documented capability exists; not production success |
| E2 | `COMMERCIAL_PRODUCT_SIGNAL` | Public production service, release, onboarding, pricing, public demo or integration docs | A product/service is presented for operational use; not revenue amount |
| E3 | `SELF_REPORTED_REVENUE_CLAIM` | Project-authored MRR, revenue, GMV, profit or trading-volume claim | The project makes the claim; it remains self-reported |
| E4 | `INDEPENDENT_REVENUE_EVIDENCE` | Independently published, attributable primary evidence such as audited statements, official filings, signed public case study with methodology, or verifiable settlement disclosure | Specific realised revenue metric within its stated period and scope |
| E5 | `INDEPENDENT_NET_PROFIT_EVIDENCE` | Independent evidence of revenue, refunds, variable costs, operating costs and profit for a defined period | Net profitability for that period and scope |

The automated scanner is limited to repository metadata and README text. It can identify E1 and detect some E3 claims. It cannot establish E4 or E5.

## What is not proof of revenue

- GitHub stars, forks, watchers, downloads, npm/PyPI installs or Docker pulls.
- A successful CI test, release, demo deployment or running service.
- Number of users, subscribers, signups, leads or email opens.
- An order that is created but not paid and settled.
- An invoice that is drafted, sent or unpaid.
- A payment intent, pending payment, checkout event or gross payment volume without settlement.
- GMV, payment volume, trading volume, TVL, tokens staked or notional exposure.
- Backtest returns, paper-trading returns, screenshots or testimonials without independently checkable methodology.
- Gross revenue without refunds, chargebacks, fees, taxes and direct operating costs when the question is net profit.

## Minimum human review for E4/E5

1. Confirm the entity and its relationship to the repository (owner, operator, customer or partner).
2. Confirm the source is independent of the repository's marketing claims.
3. Confirm the period, geography, currency, metric definition and scope.
4. Confirm realised/settled amounts; distinguish cash receipts from invoices and bookings.
5. For net profit, subtract refunds, chargebacks, processor fees, direct costs and relevant operating expenses.
6. Record source URL, publication date, exact claim, reviewer, review date and limitations.
7. Keep confidential bank data, credentials and personal financial records out of this public repository.

## Financial activity repositories

Trading and DeFi projects receive a `SPECULATIVE_FINANCIAL_ACTIVITY` relevance label. No profit expectation is inferred. Any performance evidence must disclose fees, funding, slippage, latency, liquidity, drawdown, out-of-sample period, execution assumptions, survivorship bias, taxes and capital base. Paper trading and backtesting are not live realised results.

## Decision status

This policy supports three separate decisions:

- **Reuse candidate:** license, maintenance, architecture and security are suitable.
- **Revenue capability candidate:** a plausible economic workflow is documented.
- **Proven revenue candidate:** independent revenue evidence has passed human review.

A repository can satisfy one, two, all three or none. Do not collapse these statuses into one score.
