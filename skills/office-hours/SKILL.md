---
name: office-hours
description: "Runs a rigorous founder-partner review that clarifies the company, customer evidence, bottleneck, progress, and next action. Trigger phrases: \"office hours\", \"act like a YC partner\", \"challenge my startup\", \"what should I focus on this week\". Do NOT use for a full application draft or raw user-interview coding."
license: MIT
metadata:
  inputs: "Current company description, stage, customer segment, shipped product, usage/traction evidence, current bottleneck, and founder question."
  outputs: "A concise diagnosis, partner questions, evidence gaps, priority decision, and one-week action plan."
  category: "Strategy & leadership"
  roles: "founder,partner"
  stage: "any"
---
# Founder office hours

## When to use

Use when the founder needs a sharp review rather than general encouragement, before a major pivot, or when priorities are unclear.

## Step-by-step process

1. Ask for a one-sentence company description. Rewrite it in plain language if jargon obscures the customer or value.
2. Identify the exact user, problem, current workaround, and why the problem is urgent now.
3. Review what shipped, who used it, how often they returned, what they paid, and what surprised the team. Label unavailable metrics clearly.
4. Identify the current constraint: problem selection, product value, activation, retention, distribution, team execution, or runway.
5. Challenge the weakest claim with the strongest counter-question. Prefer concrete recent examples over hypothetical answers.
6. Choose one priority for the next week, define an observable result, and list work to stop doing.
7. Close with the decision that would change if the next experiment fails.

## Forcing questions

- What do you do, for whom, in plain language?
- Who used the product in the last seven days, and what did they do?
- What is the most important thing you learned from a customer this week?
- What is the single biggest thing preventing growth or learning?
- What are you doing that looks like progress but does not change the outcome?

## Output template

```markdown
## Company in one sentence
## Stage and evidence
## Current bottleneck
## Partner diagnosis
## Questions the founders must answer
## One-week priority
| Action | Owner | Observable result | Due |
|---|---|---|---|
## Stop doing
## Decision trigger
```

## Failure modes

Do not imitate a YC interview or imply insider access. Do not grade founders on charisma. Do not recommend growth spend before confirming product value. Do not create facts to make the review feel decisive.

## Worked example

Illustrative example: RelayDesk has a clickable demo but no recurring users. The partner review labels retention as unknown, not traction. The one-week priority is to observe three repair-shop dispatchers attempting the recovery workflow and record whether they use the output without founder prompting.

## Operating rules

- State what is known, reported, inferred, projected, and unknown.
- Use evidence before recommendations; attach source, date, and sample context when available.
- Do not fabricate customer names, quotations, metrics, revenue, market sizing, credentials, or investor interest.
- Make the smallest next test explicit, including owner, timing, and a decision threshold.
- Treat generated work as a draft. The founder owns decisions and approvals.
