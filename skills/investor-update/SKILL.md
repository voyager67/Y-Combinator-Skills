---
name: investor-update
description: "Creates concise, candid investor updates with verified metrics, wins, misses, runway, risks, and specific asks. Trigger phrases: \"write an investor update\", \"monthly startup update\", \"investor email\", \"share runway and progress\". Do NOT use to obscure bad news or present unaudited projections as actuals."
license: MIT
metadata:
  inputs: "Reporting period, metric sources, progress, misses, runway, upcoming milestones, risks, and specific asks."
  outputs: "A send-ready update draft, metric/source table, and unresolved fact-check list."
  category: "Finance & fundraising"
  roles: "founder,finance"
  stage: "fundraise,scale"
---
# Investor update

## When to use

Use for a monthly or quarterly investor communication or when a material company change needs a clear update.

## Step-by-step process

1. Confirm the reporting period and gather dated, source-backed metrics.
2. Lead with the company status and the most important change since the last update.
3. Show a compact metric table with definitions, comparison periods, and actual versus target.
4. Share concrete wins and misses; explain what was learned and what changed as a result.
5. State cash, net burn, and runway only from a current finance source and clarify assumptions.
6. Name the next milestone, current risks, and asks that recipients can act on.
7. Run a consistency and confidentiality check; get founder approval before sending.

## Forcing questions

- What changed since the last update?
- Which metric best describes customer value at this stage?
- What did the team miss, and what changed because of it?
- What is the current cash/runway view and its source?
- What specific introduction, expertise, or decision would help?

## Output template

```markdown
## Subject: [Company] — [reporting period]
## Headline
## Metrics
| Metric | Current | Prior | Definition / source |
|---|---:|---:|---|
## Wins
## Misses and learning
## Runway and finance
## Next milestone
## Risks
## Specific asks
## Fact-check before sending
```

## Failure modes

Do not invent metrics, hide misses, exaggerate pipeline, or imply an ask is urgent if it is not. Do not send without a human review of confidential information and recipient list.

## Worked example

Illustrative example: “We completed the first manual pilot workflow with two shops; repeat use is not yet established. Our main learning is that dispatchers need approval before a message is sent. This month we are testing a faster approval step.” All counts and details are fictional.

## Operating rules

- State what is known, reported, inferred, projected, and unknown.
- Use evidence before recommendations; attach source, date, and sample context when available.
- Do not fabricate customer names, quotations, metrics, revenue, market sizing, credentials, or investor interest.
- Make the smallest next test explicit, including owner, timing, and a decision threshold.
- Treat generated work as a draft. The founder owns decisions and approvals.
