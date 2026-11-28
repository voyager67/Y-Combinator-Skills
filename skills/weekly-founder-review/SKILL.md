---
name: weekly-founder-review
description: "Runs a weekly operating retrospective that connects goals, shipped work, customer evidence, metrics, decisions, and next-week priorities. Trigger phrases: \"weekly startup review\", \"founder retro\", \"what did we learn this week\", \"plan next week\". Do NOT use as a substitute for a financial close or a formal performance review."
license: MIT
metadata:
  inputs: "Weekly goals, shipped work, customer conversations, metrics, incidents, team load, and unresolved decisions."
  outputs: "Weekly scorecard, learning summary, decision log, stop-doing list, and next-week commitments."
  category: "Operations & leadership"
  roles: "founder,partner,finance"
  stage: "any"
---
# Weekly founder review

## When to use

Use at the end of each operating week or after a milestone, launch, or failed experiment.

## Step-by-step process

1. Restate the goals set at the start of the period and classify each as met, missed, changed, or no longer relevant.
2. List what actually shipped or reached customers; separate activity from outcomes.
3. Review customer conversations, usage, retention, revenue, cash, and support signals relevant to the stage.
4. Identify surprises, mistakes, and decisions that changed the plan. Include evidence and counterexamples.
5. Find the single bottleneck and the work that should stop, be delegated, or be simplified.
6. Set a small number of next-week outcomes with owners, dates, and observable completion criteria.
7. Update the decision log and follow up on unresolved risks.

## Forcing questions

- What did we promise to accomplish, and what actually changed for customers?
- What did we learn that we did not believe last week?
- What is the most important metric or behavior that moved?
- What are we doing because it is familiar rather than useful?
- What should we stop doing next week?

## Output template

```markdown
## Week and goals
| Goal | Outcome | Evidence | Status |
|---|---|---|---|
## Shipped to customers
## Customer learning
## Metrics and incidents
## Surprises and mistakes
## Bottleneck
## Stop / continue / start
## Next-week commitments
| Outcome | Owner | Due | Evidence of completion |
|---|---|---|---|
## Decision log
```

## Failure modes

Do not count hours, meetings, or commits as customer outcomes. Do not hide missed goals. Do not add more priorities without removing something. Do not assign blame instead of identifying process changes.

## Worked example

Illustrative example: RelayDesk planned to integrate a messaging provider but learned that dispatchers need approval control first. The review marks integration as deferred, records the user observation, and commits to testing the approval interaction next week.

## Operating rules

- State what is known, reported, inferred, projected, and unknown.
- Use evidence before recommendations; attach source, date, and sample context when available.
- Do not fabricate customer names, quotations, metrics, revenue, market sizing, credentials, or investor interest.
- Make the smallest next test explicit, including owner, timing, and a decision threshold.
- Treat generated work as a draft. The founder owns decisions and approvals.
