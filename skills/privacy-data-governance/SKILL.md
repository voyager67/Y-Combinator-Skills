---
name: privacy-data-governance
description: "Maps personal-data collection, purpose, access, retention, sharing, and deletion needs into a practical privacy governance plan. Trigger phrases: \"privacy review\", \"data governance\", \"personal data inventory\", \"retention policy\". Do NOT use for legal conclusions or a formal regulatory audit."
license: MIT
metadata:
  inputs: "Data inventory, product flows, jurisdictions, user roles, vendors, and retention practices."
  outputs: "Data map, purpose register, minimization actions, retention schedule, and counsel questions."
  category: "Trust & risk"
  roles: "founder,engineer,partner"
  stage: "any"
  triggers: "privacy review | data governance | personal data inventory | retention policy"
---
# Privacy Data Governance

## When to use

Use before launching a data-heavy feature, onboarding enterprise customers, or reviewing third-party processors.

## Step-by-step process

1. Inventory personal and sensitive data by source, purpose, system, location, recipient, and lifecycle stage.
2. Identify the minimum data needed for each feature and remove collection that has no explicit purpose.
3. Map access roles, sharing, exports, subprocessors, retention, deletion, and incident handling.
4. Record jurisdiction and contractual questions for qualified privacy counsel; avoid asserting compliance without review.
5. Create owner-based controls and periodic checks for access, retention, deletion requests, and vendor changes.

## Forcing questions

- Why do we need each data field and how is it used?
- Who can access, export, or share it?
- When should it be deleted and how can we prove deletion?
- Which jurisdictions or contracts require specialist advice?

## Output template

```markdown
# Privacy Data Governance brief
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

Do not collect sensitive information just because a vendor supports it. Establish purpose, legal basis, notice, minimization, retention, access, deletion, and transfer controls. Refer jurisdiction-specific legal questions to qualified counsel.

## Worked example

**Illustrative example.** A fictional recruiting platform removes date-of-birth collection because screening does not require it, then records the purpose, access owner, and retention period for resumes.

## Operating rules

- Distinguish observed behavior, reported statements, internal assumptions, estimates, and forecasts.
- State material unknowns and the evidence that would change the recommendation.
- Prefer a reversible, bounded experiment over an irreversible commitment when uncertainty is high.
- Assign one accountable owner, a checkpoint, and an explicit success or stop threshold.
- Treat output as a decision aid; the company remains responsible for approvals and execution.
