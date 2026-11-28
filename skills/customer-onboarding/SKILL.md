---
name: customer-onboarding
description: "Designs customer onboarding that reaches first value quickly and exposes adoption blockers. Trigger phrases: \"improve onboarding\", \"activation flow\", \"first value\", \"new customer setup\". Do NOT use for general usability testing or market segmentation."
license: MIT
metadata:
  inputs: "Customer segments, product workflow, activation data, onboarding channels, and constraints."
  outputs: "Onboarding journey, first-value milestone, checklist, lifecycle messages, and measurement plan."
  category: "Customer & support"
  roles: "designer,growth,founder,engineer"
  stage: "post-pmf,scale"
  triggers: "improve onboarding | activation flow | first value | new customer setup"
---
# Customer Onboarding

## When to use

Use when new customers sign up but fail to activate, setup is inconsistent, or customer success is highly manual.

## Step-by-step process

1. Define the first valuable outcome for each segment and the minimum data or setup required to reach it.
2. Map the onboarding journey from purchase/signup to first value; mark owner, handoff, wait, and failure points.
3. Remove unnecessary steps and provide human assistance only where it meaningfully accelerates customer value.
4. Create contextual guidance, checklists, and lifecycle messages that trigger on behavior rather than arbitrary blasts.
5. Measure time-to-first-value, completion, support burden, and early retention; interview customers who abandon setup.

## Forcing questions

- What is the first outcome the customer pays for?
- Which onboarding step exists for our internal convenience rather than customer value?
- Where do customers need help, and why?
- What event proves onboarding is complete?

## Output template

```markdown
# Customer Onboarding brief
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

Do not optimize for completed tours or logins when customers have not reached value. Avoid sending every user through the same checklist when roles and jobs differ. Track time-to-first-value, friction, and early failure reasons.

## Worked example

**Illustrative example.** A fictional invoicing product finds customers create accounts but never send an invoice. The revised flow imports one customer, creates one invoice, and measures first-send completion.

## Operating rules

- Distinguish observed behavior, reported statements, internal assumptions, estimates, and forecasts.
- State material unknowns and the evidence that would change the recommendation.
- Prefer a reversible, bounded experiment over an irreversible commitment when uncertainty is high.
- Assign one accountable owner, a checkpoint, and an explicit success or stop threshold.
- Treat output as a decision aid; the company remains responsible for approvals and execution.
