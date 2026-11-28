---
name: pitch-deck
description: "Builds a concise, evidence-grounded seed deck narrative around customer, problem, product, traction, insight, business model, market, team, and use of funds. Trigger phrases: \"make a pitch deck\", \"seed deck outline\", \"investor presentation\", \"pitch narrative\". Do NOT use for YC application answers or financial due diligence."
license: MIT
metadata:
  inputs: "Company one-liner, customer/problem evidence, product/demo, traction, business model, market method, team, ask, and funding milestones."
  outputs: "Slide-by-slide narrative, proof checklist, claim audit, and speaker notes."
  category: "Fundraising"
  roles: "founder,partner,designer,finance"
  stage: "fundraise"
---
# Seed pitch deck

## When to use

Use when preparing for investor conversations or refining a confusing company story.

## Step-by-step process

1. Start with a one-sentence explanation of what the company does and who receives value.
2. Build the narrative in a clear order: problem, product, customer, traction or learning, insight, business model, market, competition/alternatives, team, and financing plan.
3. For each claim, record its source, reporting period, sample size, and whether it is observed, estimated, or projected.
4. Use only traction that can be reproduced from company records. If there is no traction yet, show validated learning and what is not known.
5. Explain the market bottom-up from a reachable initial segment, pricing, and expansion assumptions; label external estimates.
6. State how much capital is sought only if decided, how it will be used, and which milestones it is intended to reach.
7. Remove slides that do not strengthen the story. Add a demo path and backup if product understanding depends on a live demo.

## Forcing questions

- Can a stranger understand the product in one sentence?
- What is the strongest proof that customers need this?
- Which chart is sourced and reproducible?
- Why is this team unusually suited to solve the problem?
- What milestone will the proposed capital buy?

## Output template

```markdown
## Deck narrative
1. Company and one-line description
2. Problem and customer
3. Product and demo
4. Traction / evidence / learning
5. Insight and why now
6. Business model
7. Market and expansion logic
8. Alternatives and differentiation
9. Team and founder-market fit
10. Ask, use of funds, and milestones

## Claim audit
| Claim | Evidence / source | Period | Observed or projected? |
|---|---|---|---|
## Speaker notes and demo backup
```

## Failure modes

Do not fabricate logos, testimonials, market size, revenue, growth, or investor interest. Do not hide weak retention behind cumulative signups. Do not use a deck template as a substitute for a coherent story.

## Worked example

Illustrative example: RelayDesk has a pilot workflow but not yet enough data to claim retention. Its deck labels pilot status honestly, shows the observed dispatcher workflow, and names the next milestone as repeated weekly use by a defined set of shops.

## Operating rules

- State what is known, reported, inferred, projected, and unknown.
- Use evidence before recommendations; attach source, date, and sample context when available.
- Do not fabricate customer names, quotations, metrics, revenue, market sizing, credentials, or investor interest.
- Make the smallest next test explicit, including owner, timing, and a decision threshold.
- Treat generated work as a draft. The founder owns decisions and approvals.
