---
name: vendor-and-procurement
description: "Evaluates vendors and procurement decisions using business fit, total cost, security, operational risk, and exit options. Trigger phrases: \"evaluate a vendor\", \"procurement checklist\", \"choose software suppliers\", \"vendor due diligence\". Do NOT use for employee hiring or contract legal interpretation."
license: MIT
metadata:
  inputs: "Business need, vendor options, pricing proposals, data access, integrations, and service requirements."
  outputs: "Vendor scorecard, total-cost model, due-diligence questions, recommendation, and exit plan."
  category: "Operations & leadership"
  roles: "founder,finance,engineer,partner"
  stage: "any"
  triggers: "evaluate a vendor | procurement checklist | choose software suppliers | vendor due diligence"
---
# Vendor And Procurement

## When to use

Use when selecting, renewing, consolidating, or terminating a material supplier or software service.

## Step-by-step process

1. Define the business outcome, must-have requirements, volume assumptions, and alternatives including building or doing nothing.
2. Compare functional fit, implementation effort, support, reliability, portability, lock-in, and total cost over the expected term.
3. Assess data access, security posture, subprocessors, retention, incident handling, and evidence; escalate high-risk gaps.
4. Review commercial terms, renewal windows, price increases, termination, data export, and business continuity with qualified reviewers.
5. Run a bounded trial or reference check and name the owner responsible for ongoing vendor health.

## Forcing questions

- What happens if this vendor is unavailable tomorrow?
- What is the total cost after implementation and renewal?
- Can we export our data and migrate without them?
- What customer data or privileges does the vendor receive?

## Output template

```markdown
# Vendor And Procurement brief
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

Do not choose a vendor on demo quality or headline price alone. Review data access, subprocessors, security posture, availability, portability, exit costs, contractual terms, and internal ownership before purchase.

## Worked example

**Illustrative example.** A fictional startup compares two analytics vendors and chooses the lower-risk option only after confirming event export, data deletion, renewal terms, and a working migration path.

## Operating rules

- Distinguish observed behavior, reported statements, internal assumptions, estimates, and forecasts.
- State material unknowns and the evidence that would change the recommendation.
- Prefer a reversible, bounded experiment over an irreversible commitment when uncertainty is high.
- Assign one accountable owner, a checkpoint, and an explicit success or stop threshold.
- Treat output as a decision aid; the company remains responsible for approvals and execution.
