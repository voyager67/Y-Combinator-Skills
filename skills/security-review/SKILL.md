---
name: security-review
description: "Performs a practical security design review of assets, trust boundaries, threats, controls, and evidence gaps. Trigger phrases: \"security review\", \"threat model\", \"secure our product\", \"security readiness\". Do NOT use for a penetration test or certification attestation."
license: MIT
metadata:
  inputs: "System architecture, data flows, assets, user roles, trust boundaries, and existing controls."
  outputs: "Threat model, prioritized control gaps, remediation plan, and verification evidence."
  category: "Trust & risk"
  roles: "engineer,founder,partner"
  stage: "any"
  triggers: "security review | threat model | secure our product | security readiness"
---
# Security Review

## When to use

Use before launch, a major architecture change, enterprise security review, or when handling sensitive customer data.

## Step-by-step process

1. Identify assets, identities, entry points, data stores, integrations, privileged operations, and third-party dependencies.
2. Draw trust boundaries and data flows; identify where untrusted input crosses into privileged systems.
3. Enumerate threats such as account takeover, injection, data exposure, privilege escalation, supply-chain compromise, and denial of service.
4. Prioritize by exploitability, impact, exposure, and compensating controls; assign one owner and due date per remediation.
5. Verify fixes with tests, configuration evidence, and independent review; do not claim a certification or security guarantee.

## Forcing questions

- What is the highest-value asset an attacker would target?
- Where does untrusted content become an instruction or executable action?
- Can one compromised account access every customer workspace?
- What evidence proves the control is active in production?

## Output template

```markdown
# Security Review brief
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

Do not equate a checklist or clean scan with security. Trace assets, trust boundaries, identities, secrets, data flows, and failure modes. Prioritize exploitable paths and verify remediations; do not perform unauthorized testing.

## Worked example

**Illustrative example.** A fictional SaaS review finds that uploaded CSV cells are later interpreted as formulas in an export. The team neutralizes dangerous cells and adds a regression test for the export path.

## Operating rules

- Distinguish observed behavior, reported statements, internal assumptions, estimates, and forecasts.
- State material unknowns and the evidence that would change the recommendation.
- Prefer a reversible, bounded experiment over an irreversible commitment when uncertainty is high.
- Assign one accountable owner, a checkpoint, and an explicit success or stop threshold.
- Treat output as a decision aid; the company remains responsible for approvals and execution.
