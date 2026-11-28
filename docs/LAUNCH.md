# Launch assets

These copy blocks intentionally avoid unverified popularity claims, fabricated benchmarks, or implied YC endorsement.

## Repository description options

1. 46 startup and company skills, a 6-role AI team, and a local multimodal orchestrator. (86 characters)
2. A model-agnostic startup operating toolkit: founder skills, typed agent handoffs, and a searchable library. (105 characters)
3. Turn startup questions into evidence-led workflows with portable skills and a coordinated AI team. (97 characters)

## GitHub topics

`agent-skills`, `agents`, `ai-agents`, `startup`, `founders`, `business-operations`, `customer-discovery`, `product-management`, `growth`, `fundraising`, `multi-agent`, `orchestration`, `multimodal`, `ollama`, `python`

## Hacker News launch post

**Title:** Show HN: Y Combinator Skills – a portable AI operating toolkit for startups

**Body:**

I built Y Combinator Skills because “ask an AI to help with my startup” is too vague to be a reliable operating process.

The repository now contains 46 standalone `SKILL.md` workflows across the founder and company lifecycle: idea selection, customer discovery, MVP scope, product analytics, sales, growth, fundraising, finance, hiring, board preparation, operating cadence, security, privacy, incident response, and more. There is also a small Python orchestrator for running founder, partner, engineer, designer, growth, and finance perspectives against one task.

Specialists can run concurrently, return validated JSON handoffs, and feed a founder synthesis step. The runtime supports OpenAI, Anthropic, Gemini, and Ollama adapters, capability-aware text/image/audio/PDF routing, bounded retries and budgets, and redacted run traces. Skills can be read directly by compatible agents or copied into supported host skill directories.

I also built a public, searchable static website. Its catalogue is generated from the canonical skill files and checked in CI, so it cannot quietly drift from the repository.

The core has no mandatory runtime SDK dependencies. The offline fixture suite validates code paths and output contracts—not live model quality, startup performance, or YC acceptance. I have not run live provider checks with credentials in CI.

This is an unofficial project and is not affiliated with Y Combinator. I used public YC material and open-source projects as research references, wrote the workflows in original wording, and did not vendor their code or skill text.

Feedback I would value most: are the handoff contracts useful in real operations, which skills are missing for a growing company, and where does the guidance become too generic?

## X launch post

46 portable startup and company skills. Six specialist roles. One local, model-agnostic orchestrator.

From customer discovery and MVP scope to sales, retention, runway, hiring, security, and company operations.

OpenAI · Anthropic · Gemini · Ollama. Text, image, audio, PDF routing. Typed handoffs and offline contract tests.

An independent open-source project. Not affiliated with Y Combinator.
