---
name: idea-teardown
description: "Stress-tests a startup idea against a specific customer, urgent problem, existing workaround, founder insight, and cheap falsification test. Trigger phrases: \"tear down this idea\", \"is this a good startup\", \"evaluate my startup idea\", \"find the riskiest assumption\". Do NOT use for customer interview synthesis or investor-deck drafting."
license: MIT
metadata:
  inputs: "A problem/solution description, target customer, observed evidence, founder context, and constraints."
  outputs: "A scored idea brief, evidence ledger, riskiest assumption, and next validation experiment."
  category: "Strategy & research"
  roles: "founder,partner,growth"
  stage: "idea"
---
# Idea teardown

## When to use

Use before committing meaningful build time, when comparing ideas, or when a founder is unsure whether a problem is urgent enough. Do not treat a score as a probability of success.

## Step-by-step process

1. Rewrite the idea in one sentence: customer, painful job, current workaround, and proposed outcome. If one of these is unknown, mark it unknown instead of filling the gap.
2. Separate direct evidence (observed behavior, interviews, payment, usage) from founder beliefs, market claims, and projections.
3. Assess problem frequency, intensity, urgency, current spend/workaround, reachable customer concentration, willingness-to-change, market expansion path, and founder insight. Score each from 1 to 5 only when the evidence supports a score; otherwise use unknown.
4. List the strongest disconfirming evidence and the customer segment most likely to reject the product.
5. Choose the single riskiest assumption. Design the cheapest test that could disprove it within days, with a pass threshold and a stop condition.
6. Recommend pursue, narrow, test, or pause. Explain what new evidence would change the recommendation.

## Forcing questions

- Who experiences the problem personally, and how can you find five of them this week?
- What did the customer do the last time this happened?
- What do they use today, and what does that workaround cost in time, money, or risk?
- What evidence would make you stop pursuing this idea?
- Why are you the right people to solve this now?

## Output template

```markdown
## Idea brief
- One-line company:
- Initial customer:
- Painful job:
- Existing workaround:
- Evidence (observed / reported / assumed):

## Assessment
| Dimension | Score (1–5 or unknown) | Evidence |
|---|---:|---|
| Pain intensity | | |
| Frequency | | |
| Urgency | | |
| Current spend/workaround | | |
| Customer reachability | | |
| Founder insight | | |
| Expansion potential | | |

## Riskiest assumption
- Assumption:
- Cheap falsification test:
- Pass threshold:
- Stop condition:

## Recommendation
- Decision:
- Evidence that would change it:
- Next owner and date:
```

## Failure modes

Do not score enthusiasm as demand. Do not invent market size, user quotes, conversion rates, or customer counts. Do not mistake a broad market for an accessible first customer segment. Do not hide unknowns inside a numeric score.

## Worked example

Illustrative example: “RelayDesk helps independent appliance-repair shops recover missed appointments.” A teardown would not claim demand from the market size alone. It would first test whether owners currently lose meaningful revenue to missed visits, what dispatchers do to recover them, and whether five shops will share recent examples. The first test is a manual missed-appointment recovery service before building automation.

## Operating rules

- State what is known, reported, inferred, projected, and unknown.
- Use evidence before recommendations; attach source, date, and sample context when available.
- Do not fabricate customer names, quotations, metrics, revenue, market sizing, credentials, or investor interest.
- Make the smallest next test explicit, including owner, timing, and a decision threshold.
- Treat generated work as a draft. The founder owns decisions and approvals.
