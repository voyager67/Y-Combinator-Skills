---
name: b2b-outbound
description: "Designs targeted, respectful B2B outbound with account selection, relevance, short messaging, and measurable learning. Trigger phrases: \"write outbound emails\", \"build a prospecting sequence\", \"cold outreach\", \"create an outbound campaign\". Do NOT use for inbound customer support or broad brand content."
license: MIT
metadata:
  inputs: "ICP, prospect source, relevant trigger, offer, legal/consent constraints, and channel limits."
  outputs: "Account filters, personalized message sequence, stop rules, measurement plan, and reply handling."
  category: "Revenue & sales"
  roles: "growth,founder"
  stage: "pre-pmf,post-pmf"
  triggers: "write outbound emails | build a prospecting sequence | cold outreach | create an outbound campaign"
---
# B2B Outbound

## When to use

Use when the team has a defined ICP and needs a controlled way to start sales conversations.

## Step-by-step process

1. Define account-fit criteria and disqualifiers; source only business contact information appropriate for the chosen channel and jurisdiction.
2. Find a verifiable relevance signal for each prospect; do not fabricate personalization or imply a relationship that does not exist.
3. Write a short message with context, problem hypothesis, credible reason for reaching out, and a low-friction ask.
4. Set a small number of thoughtful follow-ups, suppression rules, unsubscribe handling, and a human review step.
5. Track delivery, positive replies, qualified conversations, opt-outs, and conversion by segment; stop sequences that produce complaints or irrelevant replies.

## Forcing questions

- Why is this account a fit beyond company size?
- What recent signal makes the message timely?
- Can we prove every sentence of personalization?
- How will a recipient opt out and be suppressed?

## Output template

```markdown
# B2B Outbound brief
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

Do not scrape or message people without a lawful, relevant basis; avoid bulk personalization that is false or creepy. Do not optimize opens while ignoring qualified replies, meetings, opt-outs, and pipeline outcomes. Stop sequences when a recipient opts out.

## Worked example

**Illustrative example.** A fictional workflow company contacts repair networks after a public job posting for dispatch coordinators, referencing the role as a likely workflow signal without pretending to know internal operations.

## Operating rules

- Distinguish observed behavior, reported statements, internal assumptions, estimates, and forecasts.
- State material unknowns and the evidence that would change the recommendation.
- Prefer a reversible, bounded experiment over an irreversible commitment when uncertainty is high.
- Assign one accountable owner, a checkpoint, and an explicit success or stop threshold.
- Treat output as a decision aid; the company remains responsible for approvals and execution.
