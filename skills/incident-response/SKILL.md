---
name: incident-response
description: "Coordinates a calm, evidence-preserving response to security, reliability, privacy, or customer-impact incidents. Trigger phrases: \"incident response\", \"we have an outage\", \"data breach response\", \"production incident\". Do NOT use for routine bug triage or legal notification decisions."
license: MIT
metadata:
  inputs: "Incident symptoms, timeline, systems, customer impact, responders, and known containment options."
  outputs: "Incident timeline, severity assessment, containment plan, communication draft, and post-incident actions."
  category: "Trust & risk"
  roles: "engineer,founder,partner"
  stage: "any"
  triggers: "incident response | we have an outage | data breach response | production incident"
---
# Incident Response

## When to use

Use when a live incident affects users, data, availability, money, or trust.

## Step-by-step process

1. Assign an incident commander and scribe; establish a severity level, communication channel, and update cadence.
2. Preserve evidence and timeline; record observed facts separately from hypotheses and avoid destructive cleanup before evidence capture.
3. Contain the issue using the least harmful reversible action; protect users and prevent further exposure.
4. Coordinate customer, internal, vendor, regulator, and legal communications with authorized owners; do not invent root cause or deadlines.
5. After recovery, complete a blameless review with root causes, contributing factors, detection gaps, remediation owners, and verification dates.

## Forcing questions

- Who is incident commander and who can authorize containment?
- What is confirmed versus suspected?
- Which users or data may be affected?
- What evidence must be preserved before changes are made?

## Output template

```markdown
# Incident Response brief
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

Do not speculate publicly or overwrite evidence while containment is underway. Establish an incident lead, preserve logs, communicate verified facts, and separate containment from eradication and recovery. Do not declare closure before validating service and controls.

## Worked example

**Illustrative example.** A fictional API provider sees elevated error rates after a release. The commander rolls back the release, records affected regions and time windows, and communicates confirmed impact without guessing at cause.

## Operating rules

- Distinguish observed behavior, reported statements, internal assumptions, estimates, and forecasts.
- State material unknowns and the evidence that would change the recommendation.
- Prefer a reversible, bounded experiment over an irreversible commitment when uncertainty is high.
- Assign one accountable owner, a checkpoint, and an explicit success or stop threshold.
- Treat output as a decision aid; the company remains responsible for approvals and execution.
