---
name: budget-scenarios
description: "Builds a cash-aware operating budget with base, downside, and upside scenarios and explicit assumptions. Trigger phrases: \"startup budget\", \"scenario planning\", \"forecast expenses\", \"how much can we spend\". Do NOT use for legal or tax advice or historical bookkeeping reconciliation."
license: MIT
metadata:
  inputs: "Cash balance, revenue history, commitments, hiring plan, expense categories, and planning horizon."
  outputs: "Assumptions ledger, monthly cash forecast, scenario table, variance thresholds, and owner actions."
  category: "Finance & analytics"
  roles: "founder,finance,partner"
  stage: "any"
  triggers: "startup budget | scenario planning | forecast expenses | how much can we spend"
---
# Budget Scenarios

## When to use

Use before a hiring or spend decision, when runway changes, or when revenue uncertainty affects commitments.

## Step-by-step process

1. Start from reconciled cash and committed obligations; distinguish cash from recognized revenue and bookings.
2. Classify fixed, variable, one-time, discretionary, and contractual costs; identify renewal dates and cancellation windows.
3. Build base, downside, and upside scenarios with explicit drivers for revenue, collections, hiring, and spend.
4. Calculate cash runway and decision thresholds; stress-test delayed revenue, slower collections, and unexpected costs.
5. Set monthly variance review and pre-agreed actions for each trigger; never present scenario assumptions as guaranteed outcomes.

## Forcing questions

- Which costs cannot be reversed quickly?
- What happens if revenue arrives two months later than expected?
- Which hiring decision changes the runway most?
- What threshold triggers a spending freeze or plan reset?

## Output template

```markdown
# Budget Scenarios brief
- Decision:
- Target customer or stakeholder:
- Context and constraints:
- Evidence ledger:
- Known unknowns:
- Recommendation:
- Decision boundary:
- Owner and checkpoint:
- Success threshold:
- Risks and trade-offs:
- Next actions:
```

## Failure modes

Do not mix cash accounting with accrual revenue or present an unlabelled best case as the operating plan. Make assumptions visible, reconcile opening and closing cash, model collections and hiring timing, and flag tax/accounting questions for professionals.

## Worked example

**Illustrative example.** A fictional SaaS team models hiring one engineer now versus after a renewal milestone. The downside case delays the hire and preserves a cash buffer.

## Operating rules

- Distinguish observed behavior, reported statements, internal assumptions, estimates, and forecasts.
- State material unknowns and the evidence that would change the recommendation.
- Prefer a reversible, bounded experiment over an irreversible commitment when uncertainty is high.
- Assign one accountable owner, a checkpoint, and an explicit success or stop threshold.
- Treat output as a decision aid; the company remains responsible for approvals and execution.
