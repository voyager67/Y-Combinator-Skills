---
name: enterprise-sales
description: "Maps complex B2B buying committees, enterprise pilots, security review, procurement, and contract progression. Trigger phrases: \"sell to enterprise\", \"enterprise sales process\", \"procurement checklist\", \"design a paid pilot\". Do NOT use for self-serve SaaS sales or legal contract interpretation."
license: MIT
metadata:
  inputs: "Enterprise target account, stakeholders, use case, proof, security posture, and commercial constraints."
  outputs: "Stakeholder map, mutual action plan, pilot scorecard, risk register, and next-step plan."
  category: "Revenue & sales"
  roles: "founder,growth,partner,engineer"
  stage: "post-pmf,scale"
  triggers: "sell to enterprise | enterprise sales process | procurement checklist | design a paid pilot"
---
# Enterprise Sales

## When to use

Use when multiple teams, budget owners, IT/security, procurement, and legal all affect a sale.

## Step-by-step process

1. Map users, champions, economic buyer, technical evaluator, security, legal, procurement, and executive sponsor.
2. Confirm the business case and baseline; quantify outcomes only with customer-supplied or validated data.
3. Design a bounded pilot with scope, success measures, data access, owners, dates, exit criteria, and conversion path.
4. Prepare evidence for security and procurement; never claim certifications or controls the company does not have.
5. Maintain a mutual action plan and escalate stalled decisions with a clear risk, owner, and deadline.

## Forcing questions

- Who can approve budget and who can veto deployment?
- What proof would make the customer expand beyond the pilot?
- Which security or compliance requirements are contractual blockers?
- What is the customer’s fallback if the pilot fails?

## Output template

```markdown
# Enterprise Sales brief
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

Do not mistake enthusiasm from a champion for a completed buying process. Map economic buyer, users, procurement, security, legal, and implementation owners. Do not promise custom work or security controls that engineering and operations cannot deliver.

## Worked example

**Illustrative example.** A fictional data platform pilots with one department using a restricted dataset. The mutual plan names security review, weekly checkpoints, and a success threshold before any wider rollout.

## Operating rules

- Distinguish observed behavior, reported statements, internal assumptions, estimates, and forecasts.
- State material unknowns and the evidence that would change the recommendation.
- Prefer a reversible, bounded experiment over an irreversible commitment when uncertainty is high.
- Assign one accountable owner, a checkpoint, and an explicit success or stop threshold.
- Treat output as a decision aid; the company remains responsible for approvals and execution.
