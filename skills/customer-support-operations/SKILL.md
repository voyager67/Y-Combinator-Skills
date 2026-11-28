---
name: customer-support-operations
description: "Designs a support operation with intake, triage, escalation, service levels, knowledge reuse, and product feedback loops. Trigger phrases: \"support operations\", \"ticket triage\", \"support playbook\", \"reduce support backlog\". Do NOT use for long-term customer success planning or product analytics instrumentation."
license: MIT
metadata:
  inputs: "Support channels, ticket examples, customer tiers, product workflows, staffing, and obligations."
  outputs: "Triage taxonomy, escalation matrix, response policy, knowledge plan, and support metrics."
  category: "Customer & support"
  roles: "founder,growth,engineer"
  stage: "any"
  triggers: "support operations | ticket triage | support playbook | reduce support backlog"
---
# Customer Support Operations

## When to use

Use when customer requests are inconsistent, important issues get missed, or support load grows faster than the team.

## Step-by-step process

1. Map incoming channels and define a single source of truth for requests and customer context.
2. Create a triage taxonomy by urgency, impact, customer scope, security/privacy risk, and required expertise.
3. Define response targets and escalation rules based on severity and contract promises; avoid promising unstaffed SLAs.
4. Build reusable answers and known-issue guidance, while routing repeated root causes to product and engineering.
5. Review resolution time, reopen rate, backlog age, customer effort, and recurring issue themes; improve the underlying product.

## Forcing questions

- Which ticket could affect many customers or expose data?
- How do we tell a question from a product defect or an incident?
- Which customer promises have we actually committed to?
- What recurring issue should be fixed in the product rather than answered again?

## Output template

```markdown
# Customer Support Operations brief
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

Do not optimize ticket closure time at the expense of resolution quality. Avoid canned replies that miss the underlying issue; tag root causes, protect customer data, escalate safety/security issues, and close the loop with affected users.

## Worked example

**Illustrative example.** A fictional payments app routes suspected account compromise immediately to a security owner, while ordinary billing questions enter the normal queue with an honest response target.

## Operating rules

- Distinguish observed behavior, reported statements, internal assumptions, estimates, and forecasts.
- State material unknowns and the evidence that would change the recommendation.
- Prefer a reversible, bounded experiment over an irreversible commitment when uncertainty is high.
- Assign one accountable owner, a checkpoint, and an explicit success or stop threshold.
- Treat output as a decision aid; the company remains responsible for approvals and execution.
