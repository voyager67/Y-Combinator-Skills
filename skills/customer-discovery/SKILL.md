---
name: customer-discovery
description: "Designs and synthesizes non-leading customer interviews to reveal recent behavior, costly workarounds, and unmet needs. Trigger phrases: \"talk to users\", \"customer discovery\", \"write interview questions\", \"analyze interview notes\", \"validate this problem\". Do NOT use for writing launch copy or designing a production roadmap."
license: MIT
metadata:
  inputs: "Target segment, problem hypothesis, known workarounds, recruitment constraints, and interview notes or transcripts if available."
  outputs: "Recruiting plan, neutral interview script, evidence-coded notes, patterns, contradictions, and next learning question."
  category: "Product & research"
  roles: "founder,partner,designer,growth"
  stage: "idea,pre-pmf"
---
# Customer discovery

## When to use

Use before deciding what to build and after launch when usage or churn is not understood.

## Step-by-step process

1. Define one narrow segment and the decision the interviews must inform.
2. Recruit people who recently experienced the problem. State exclusion criteria to avoid friendly but irrelevant respondents.
3. Open with context and consent. Ask about the last real occurrence, sequence of actions, people involved, time/cost, and consequences.
4. Probe existing tools, manual workarounds, frequency, switching costs, budget ownership, and what the user already tried.
5. Avoid pitching the product until the problem story is understood. If a concept is shown, ask what is confusing or missing rather than “would you use it?”.
6. Code each note as observation, interpretation, or unverified hypothesis. Preserve contradictory cases.
7. Summarize patterns by segment, state sample limitations, and choose the next question or prototype test.

## Forcing questions

- Tell me about the last time this happened. What triggered it?
- What did you do next, step by step?
- How often has this happened in the last month?
- What have you tried already? Why did it not solve the problem?
- Who owns the budget or decision to change the current workflow?

## Output template

```markdown
## Learning decision
## Target segment and recruitment criteria
## Interview script
1. Context and permission
2. Recent incident
3. Current workflow
4. Frequency and consequences
5. Existing workaround and spend
6. Decision process
7. Close and follow-up permission

## Evidence ledger
| Note | Observation / interpretation / hypothesis | Confidence |
|---|---|---|
## Patterns and counterexamples
## What remains unknown
## Next experiment
```

## Failure modes

Do not use leading questions, ask for hypothetical feature preferences, cherry-pick enthusiastic respondents, or convert one anecdote into a market-wide claim. Do not store personal data without a legitimate purpose and appropriate consent.

## Worked example

Illustrative example: A repair-shop owner describes a specific appointment missed last Tuesday, the dispatcher’s calls, the lost technician slot, and whether the customer rebooked. The interviewer records the sequence and cost estimate as owner-reported, then checks it against other shops before generalizing.

## Operating rules

- State what is known, reported, inferred, projected, and unknown.
- Use evidence before recommendations; attach source, date, and sample context when available.
- Do not fabricate customer names, quotations, metrics, revenue, market sizing, credentials, or investor interest.
- Make the smallest next test explicit, including owner, timing, and a decision threshold.
- Treat generated work as a draft. The founder owns decisions and approvals.
