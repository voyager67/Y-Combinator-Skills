---
name: product-roadmap
description: "Builds an evidence-based product roadmap that prioritizes customer outcomes, dependencies, and learning over feature volume. Trigger phrases: \"prioritize our roadmap\", \"what should we build next\", \"product backlog review\", \"roadmap planning\". Do NOT use for MVP scoping of a brand-new idea or sprint task breakdown."
license: MIT
metadata:
  inputs: "Product strategy, customer feedback, usage data, constraints, backlog, and technical dependencies."
  outputs: "Outcome-based roadmap, prioritization rationale, sequencing, trade-offs, and decision log."
  category: "Product & research"
  roles: "founder,engineer,designer,partner"
  stage: "any"
  triggers: "prioritize our roadmap | what should we build next | product backlog review | roadmap planning"
---
# Product Roadmap

## When to use

Use when the backlog is growing, stakeholders disagree, delivery is slow, or teams need to connect product work to business outcomes.

## Step-by-step process

1. Group requests by underlying user problem and affected segment; merge duplicate feature requests into one job or friction point.
2. Score candidate bets on customer impact, evidence strength, strategic fit, frequency, effort, risk reduction, and reversibility.
3. Identify the smallest intervention that changes the customer outcome; distinguish discovery work from delivery work.
4. Sequence by dependency and learning value; state what is explicitly not being built and why.
5. Define a success metric and post-release review date for every major bet; remove roadmap commitments that have no owner or evidence.

## Forcing questions

- Which customer behavior should change if this ships?
- What evidence says this is a top problem for the target segment?
- What is the smallest solution that could validate the outcome?
- What are we choosing not to build?

## Output template

```markdown
# Product Roadmap brief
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

Do not equate stakeholder requests with roadmap priority or publish delivery dates as promises before dependencies are understood. Do not let the roadmap become a backlog dump. Preserve explicit capacity for reliability, debt, and discovery.

## Worked example

**Illustrative example.** A fictional scheduling product declines a custom analytics dashboard and instead fixes a confusing reminder flow after support logs show repeated appointment no-shows tied to missed notifications.

## Operating rules

- Distinguish observed behavior, reported statements, internal assumptions, estimates, and forecasts.
- State material unknowns and the evidence that would change the recommendation.
- Prefer a reversible, bounded experiment over an irreversible commitment when uncertainty is high.
- Assign one accountable owner, a checkpoint, and an explicit success or stop threshold.
- Treat output as a decision aid; the company remains responsible for approvals and execution.
