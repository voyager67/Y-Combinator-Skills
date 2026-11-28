---
name: growth-experiments
description: "Diagnoses a startup growth bottleneck and designs measurable, falsifiable experiments across acquisition, activation, retention, referral, and revenue. Trigger phrases: \"growth experiment\", \"increase activation\", \"improve retention\", \"find a growth channel\". Do NOT use before defining the target customer or to manufacture vanity metrics."
license: MIT
metadata:
  inputs: "Stage, funnel/cohort data, target segment, current bottleneck, available channels, and experiment constraints."
  outputs: "Bottleneck diagnosis, experiment cards, measurement plan, guardrails, and next decision."
  category: "Go-to-market"
  roles: "founder,growth,finance"
  stage: "pre-pmf,post-pmf"
---
# Growth experiments

## When to use

Use after a product can deliver value and the team has enough usage evidence to identify a bottleneck.

## Step-by-step process

1. Define the growth objective and stage. If there is no reliable baseline, make measurement the first experiment.
2. Map acquisition, activation, engagement, retention, referral, and revenue using consistent event definitions.
3. Find the largest evidenced drop-off or constraint. Segment by customer type and acquisition source where possible.
4. Write a hypothesis in the form: for this segment, this change should cause this behavior because of this observed reason.
5. Choose one primary metric, a minimum meaningful change, sample/time window, owner, and guardrail metrics.
6. Rank experiment ideas by expected learning, effort, reversibility, and risk; launch the smallest safe test.
7. Record result, uncertainty, segment effects, and whether to ship, iterate, or stop.

## Forcing questions

- Which stage is the constraint, and what data shows it?
- What user behavior should change?
- What is the baseline and minimum useful effect?
- What could get worse while the primary metric improves?
- What decision will the result unlock?

## Output template

```markdown
## Growth objective and stage
## Funnel definitions and baseline
## Bottleneck and evidence
## Experiment card
- Segment:
- Hypothesis:
- Change:
- Primary metric:
- Guardrails:
- Baseline / target:
- Sample or time window:
- Owner:
## Result and uncertainty
## Decision: ship / iterate / stop
```

## Failure modes

Do not optimize click-through while retention is falling. Do not call a small noisy sample conclusive. Do not run multiple overlapping changes without attribution. Do not scale acquisition before onboarding and product value work.

## Worked example

Illustrative example: RelayDesk tests whether a dispatcher-approved SMS draft increases completed recovery attempts. The primary metric is attempts sent per eligible missed appointment; guardrails are opt-out rate and staff minutes. The pilot is not declared a win until the sample and time window are adequate.

## Operating rules

- State what is known, reported, inferred, projected, and unknown.
- Use evidence before recommendations; attach source, date, and sample context when available.
- Do not fabricate customer names, quotations, metrics, revenue, market sizing, credentials, or investor interest.
- Make the smallest next test explicit, including owner, timing, and a decision threshold.
- Treat generated work as a draft. The founder owns decisions and approvals.
