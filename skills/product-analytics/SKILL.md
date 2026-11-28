---
name: product-analytics
description: "Designs a lean product measurement plan with event definitions, activation, retention cohorts, and decision-useful dashboards. Trigger phrases: \"instrument our product\", \"define analytics events\", \"build a metrics plan\", \"why are users dropping off\". Do NOT use for cash runway forecasting or market research interviews."
license: MIT
metadata:
  inputs: "Product journey, user roles, business model, key decisions, and current instrumentation."
  outputs: "Event taxonomy, metric definitions, funnel and cohort plan, QA checklist, and dashboard brief."
  category: "Product & research"
  roles: "founder,engineer,growth,finance"
  stage: "any"
  triggers: "instrument our product | define analytics events | build a metrics plan | why are users dropping off"
---
# Product Analytics

## When to use

Use before implementing analytics, when teams debate metrics, or when product changes need measurable outcomes.

## Step-by-step process

1. Start from decisions the team must make; define the customer journey and the observable behaviors that indicate value.
2. Create a compact event taxonomy with consistent names, properties, actor, timestamp, source, and privacy classification.
3. Define activation and retention in terms of meaningful customer value, not page views or vanity signups.
4. Specify funnel, cohort, segmentation, and guardrail metrics; document denominator, time window, and exclusions.
5. QA event delivery and identity stitching with test accounts; check for duplicates, missing events, PII leakage, and timezone errors.

## Forcing questions

- What decision will this metric change?
- Does the event represent user value or merely product activity?
- Can the same user be counted twice across devices or workspaces?
- Are we collecting personal data we do not need?

## Output template

```markdown
# Product Analytics brief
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

Do not collect events without a decision they inform, count signups as activation by default, or retain unnecessary personal data. Validate event semantics, identity joins, deduplication, time windows, and denominators before reading a chart as truth.

## Worked example

**Illustrative example.** A fictional collaboration app defines `workspace_created`, `first_project_shared`, and `weekly_collaboration`, then uses first-project sharing as activation because it represents a completed team workflow.

## Operating rules

- Distinguish observed behavior, reported statements, internal assumptions, estimates, and forecasts.
- State material unknowns and the evidence that would change the recommendation.
- Prefer a reversible, bounded experiment over an irreversible commitment when uncertainty is high.
- Assign one accountable owner, a checkpoint, and an explicit success or stop threshold.
- Treat output as a decision aid; the company remains responsible for approvals and execution.
