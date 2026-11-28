---
name: usability-testing
description: "Plans and synthesizes usability tests that expose task friction without leading participants. Trigger phrases: \"run usability tests\", \"test this prototype\", \"find UX friction\", \"review onboarding usability\". Do NOT use for visual brand critique or customer discovery about market demand."
license: MIT
metadata:
  inputs: "Prototype or product, target users, tasks, known hypotheses, and accessibility constraints."
  outputs: "Test plan, neutral tasks, observation log, severity-ranked findings, and retest criteria."
  category: "Product & research"
  roles: "designer,founder,engineer"
  stage: "any"
  triggers: "run usability tests | test this prototype | find UX friction | review onboarding usability"
---
# Usability Testing

## When to use

Use before a launch, after a major workflow change, or when users fail to complete a key task.

## Step-by-step process

1. Choose representative participants based on role and context; document who is excluded and why.
2. Write realistic tasks around goals rather than pointing participants to interface elements.
3. Ask participants to think aloud, observe behavior, and avoid coaching; record only with consent.
4. Separate observed behavior from interpretation and recommendation; group repeated friction by root cause.
5. Prioritize issues by task impact, frequency, recovery cost, and accessibility; retest the fixes with fresh participants.

## Forcing questions

- What task is the user trying to complete in their real work?
- Where does the participant hesitate, backtrack, or seek help?
- Which issue blocks completion versus merely slows it down?
- Did the moderator accidentally teach the interface?

## Output template

```markdown
# Usability Testing brief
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

Do not lead participants, teach the interface during an observation, or treat stated preference as observed usability. Recruit people who match the target context, document task failures, and distinguish a one-person signal from a repeated pattern.

## Worked example

**Illustrative example.** In a fictional invoice tool, four participants try to send a first invoice. Three look for the send action in the preview pane; the team tests a clearer primary action before changing colors or typography.

## Operating rules

- Distinguish observed behavior, reported statements, internal assumptions, estimates, and forecasts.
- State material unknowns and the evidence that would change the recommendation.
- Prefer a reversible, bounded experiment over an irreversible commitment when uncertainty is high.
- Assign one accountable owner, a checkpoint, and an explicit success or stop threshold.
- Treat output as a decision aid; the company remains responsible for approvals and execution.
