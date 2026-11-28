---
name: risk-register
description: "Creates a practical business risk register with likelihood, impact, owner, mitigations, triggers, and review cadence. Trigger phrases: \"risk register\", \"business risks\", \"what could go wrong\", \"risk assessment\". Do NOT use for a technical security penetration test or incident response execution."
license: MIT
metadata:
  inputs: "Business goals, systems, dependencies, obligations, incident history, and stakeholder concerns."
  outputs: "Ranked risk register, trigger indicators, mitigations, owners, and review plan."
  category: "Operations & leadership"
  roles: "founder,partner,engineer,finance"
  stage: "any"
  triggers: "risk register | business risks | what could go wrong | risk assessment"
---
# Risk Register

## When to use

Use during planning, fundraising diligence, vendor selection, product launch, or leadership reviews.

## Step-by-step process

1. Define scope and risk categories: market, customer, product, operational, financial, people, legal, security, and reputation.
2. Write each risk as cause → uncertain event → business impact; avoid vague labels such as “execution risk.”
3. Estimate likelihood and impact with stated assumptions and confidence; prioritize by exposure and speed of onset.
4. Choose prevention, detection, response, or acceptance actions with owners, cost, and trigger thresholds.
5. Review leading indicators and update the register after incidents, material changes, and each planning cycle.

## Forcing questions

- What could prevent the company from reaching its next milestone?
- Which dependency has no realistic fallback?
- What signal would warn us before the impact becomes severe?
- Who has authority and budget to reduce this risk?

## Output template

```markdown
# Risk Register brief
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

Do not create a risk list without owners, triggers, or mitigations. Avoid false precision in probability scores; include low-likelihood catastrophic scenarios and review the register when assumptions, systems, or markets change.

## Worked example

**Illustrative example.** A fictional marketplace lists seller concentration as a risk, with a warning threshold on top-seller share, a diversification action, and a named owner.

## Operating rules

- Distinguish observed behavior, reported statements, internal assumptions, estimates, and forecasts.
- State material unknowns and the evidence that would change the recommendation.
- Prefer a reversible, bounded experiment over an irreversible commitment when uncertainty is high.
- Assign one accountable owner, a checkpoint, and an explicit success or stop threshold.
- Treat output as a decision aid; the company remains responsible for approvals and execution.
