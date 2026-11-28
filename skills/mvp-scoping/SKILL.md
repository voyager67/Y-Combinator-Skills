---
name: mvp-scoping
description: "Defines the smallest end-to-end product that can deliver real value and test a riskiest assumption. Trigger phrases: \"scope an MVP\", \"what should I build first\", \"cut the roadmap\", \"define the first version\". Do NOT use for a broad idea brainstorm or fundraising narrative."
license: MIT
metadata:
  inputs: "Target customer, job to be done, evidence of pain, proposed solution, constraints, and the assumption to test."
  outputs: "MVP promise, one core journey, in-scope/out-of-scope list, acceptance criteria, instrumentation, and launch gate."
  category: "Product & research"
  roles: "founder,engineer,designer"
  stage: "idea,pre-pmf"
---
# MVP scoping

## When to use

Use when a roadmap is expanding, a prototype is not testable, or the team needs a first usable release.

## Step-by-step process

1. State the single customer and situation the MVP serves.
2. Define the smallest outcome that would make the product worth using even if everything else is missing.
3. Map the one end-to-end journey from trigger to delivered value. Mark human/manual steps explicitly.
4. Write one falsifiable product hypothesis and the behavior that would support it.
5. Classify every requested feature as must-have for the first value moment, manual workaround, later, or reject.
6. Define acceptance criteria, failure handling, privacy/security minimums, and an instrumentation event for activation and repeat use.
7. Set the smallest release audience, owner, timebox, and learning review.

## Forcing questions

- What is the first moment when the customer receives real value?
- Can a human perform this step manually for the first users?
- What is the one thing the MVP must do reliably?
- Which feature request does not support the learning goal?
- What behavior would prove that the product is not useful?

## Output template

```markdown
## MVP promise
## Target user and use situation
## Core journey
1. Trigger
2. User action
3. Product response
4. Value delivered
5. Repeat-use trigger

## In scope
## Manual workaround
## Out of scope
## Acceptance criteria
## Events and metrics
## Risks / privacy / reliability
## Launch gate and learning review
```

## Failure modes

Do not turn the MVP into a feature inventory. Do not call a demo or landing page a product if it cannot deliver the stated outcome. Do not omit safety, privacy, or reliability requirements for the core journey.

## Worked example

Illustrative example: RelayDesk MVP accepts a missed appointment, drafts a recovery message for dispatcher approval, and records the outcome. It excludes full CRM sync, automated calling, billing, and route optimization; a dispatcher can paste details manually during the first pilot.

## Operating rules

- State what is known, reported, inferred, projected, and unknown.
- Use evidence before recommendations; attach source, date, and sample context when available.
- Do not fabricate customer names, quotations, metrics, revenue, market sizing, credentials, or investor interest.
- Make the smallest next test explicit, including owner, timing, and a decision threshold.
- Treat generated work as a draft. The founder owns decisions and approvals.
