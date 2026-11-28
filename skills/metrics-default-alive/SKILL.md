---
name: metrics-default-alive
description: "Builds a transparent startup KPI view and a scenario-based default-alive/runway analysis from explicit assumptions. Trigger phrases: \"default alive\", \"default dead\", \"calculate runway\", \"startup metrics review\", \"SaaS unit economics\". Do NOT use for audited accounting, tax filings, or investment advice."
license: MIT
metadata:
  inputs: "Cash balance, monthly revenue, gross margin, monthly operating expenses, net burn, growth history, collections, and forecast assumptions."
  outputs: "Metric definitions, runway calculation, break-even scenario, sensitivities, and missing-data warnings."
  category: "Finance & analytics"
  roles: "founder,growth,finance"
  stage: "any"
---
# Metrics and default-alive math

## When to use

Use during weekly/monthly operating reviews, before hiring or fundraising decisions, and whenever the startup financial story is unclear.

## Step-by-step process

1. Collect dated source figures. Distinguish cash collected, recognized revenue, bookings, pipeline, gross profit, and expenses.
2. Define the reporting period and calculate monthly recurring revenue only for recurring contracted revenue using a stated methodology.
3. Calculate gross margin, net burn, cash runway, retention, activation, and unit economics only when denominators and periods are known.
4. For a simple default-alive scenario, estimate current monthly gross profit, operating expenses, revenue growth assumption, and cash runway. State that the model holds assumptions constant and is not a cash-flow forecast.
5. If monthly gross profit grows at rate g and operating expenses are treated as flat, estimate months to gross-profit break-even as log(operating_expenses / current_gross_profit) / log(1 + g), only when inputs are positive and g is greater than zero. Compare with runway as a rough screening test.
6. Run downside, base, and upside sensitivities for growth, gross margin, hiring, collections, and expenses. Show inputs, not only outputs.
7. Flag whether cash runway depends on fundraising, delayed collections, unpaid liabilities, or uncommitted pipeline. Recommend a human finance review before consequential decisions.

## Forcing questions

- What is cash in bank today and what liabilities are due?
- What revenue is recognized versus merely contracted or expected?
- What is the gross margin by customer or product segment?
- How many months of runway remain at the current net burn?
- Which assumption most changes the break-even date?

## Output template

```markdown
## Reporting date and sources
## KPI definitions
| Metric | Value | Period / formula | Source | Confidence |
|---|---:|---|---|---|
## Cash and runway
- Cash balance:
- Average monthly net burn:
- Simple runway estimate:
## Break-even scenario
- Monthly revenue:
- Gross margin:
- Monthly operating expenses:
- Revenue growth assumption:
- Estimated months to gross-profit break-even:
- Runway comparison:
## Sensitivities
## Missing data and risks
## Decision implications
```

## Failure modes

Do not invent values, silently annualize partial periods, equate bookings with cash, or treat the simple default-alive approximation as a full cash-flow forecast. Do not infer a financing outcome.

## Worked example

Illustrative example with synthetic inputs only: monthly revenue 20,000 currency units, gross margin 70%, monthly operating expenses 18,000, monthly revenue growth 10%, cash 60,000, net burn 4,000. Current gross profit is 14,000. A simplified break-even estimate is about 2.6 months, while flat-burn runway is 15 months. This is a screening illustration only; collections, COGS, changing burn, and hiring can change the real result.

## Operating rules

- State what is known, reported, inferred, projected, and unknown.
- Use evidence before recommendations; attach source, date, and sample context when available.
- Do not fabricate customer names, quotations, metrics, revenue, market sizing, credentials, or investor interest.
- Make the smallest next test explicit, including owner, timing, and a decision threshold.
- Treat generated work as a draft. The founder owns decisions and approvals.
