---
name: process-sop-design
description: "Turns repeated operational work into clear standard operating procedures with owners, controls, and exception paths. Trigger phrases: \"write an SOP\", \"document this process\", \"standard operating procedure\", \"operational workflow\". Do NOT use for product roadmap prioritization or employee performance reviews."
license: MIT
metadata:
  inputs: "Process description, participants, tools, inputs, outputs, exceptions, and service expectations."
  outputs: "Process map, SOP, responsibility matrix, quality checks, and revision cadence."
  category: "Operations & leadership"
  roles: "founder,partner,engineer"
  stage: "any"
  triggers: "write an SOP | document this process | standard operating procedure | operational workflow"
---
# Process Sop Design

## When to use

Use when a repeated process depends on one person, produces inconsistent results, or creates avoidable handoff errors.

## Step-by-step process

1. Observe the real process and collect artifacts; do not document the idealized version from memory.
2. Define trigger, inputs, output, customer, owner, handoffs, and expected service level.
3. Write the simplest sequence with decision branches, exception handling, and escalation criteria.
4. Add quality checks, access controls, and a rollback or correction path for consequential steps.
5. Test the SOP with someone who did not create it; revise based on actual ambiguity and schedule periodic ownership review.

## Forcing questions

- What starts the process and what proves it is complete?
- Where do exceptions or rework occur?
- Which step requires judgment or privileged access?
- Could a new teammate complete this with the document alone?

## Output template

```markdown
# Process Sop Design brief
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

Do not document a broken or exceptional process as if it were the standard. Validate the workflow with people who perform it, name an owner and revision trigger, and keep the procedure short enough to use under real conditions.

## Worked example

**Illustrative example.** A fictional subscription company documents refund handling from request to payment reversal, with clear thresholds for agent approval and finance escalation.

## Operating rules

- Distinguish observed behavior, reported statements, internal assumptions, estimates, and forecasts.
- State material unknowns and the evidence that would change the recommendation.
- Prefer a reversible, bounded experiment over an irreversible commitment when uncertainty is high.
- Assign one accountable owner, a checkpoint, and an explicit success or stop threshold.
- Treat output as a decision aid; the company remains responsible for approvals and execution.
