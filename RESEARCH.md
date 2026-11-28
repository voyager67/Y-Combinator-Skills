# Research: startup operating practice and agent-skill systems

**Research snapshot:** 26 November 2026. This is a synthesis of public sources, not a reproduction of YC course material or third-party repository code.

## Executive findings

**Second-phase expansion research:** The deeper GitHub, founder-skill, company-operations, host-convention, and orchestration review is maintained in [docs/RESEARCH_INDEX.md](docs/RESEARCH_INDEX.md). The index records source-level licensing checks, what was learned, and what was deliberately not copied.

The most useful founder workflows repeat a small number of loops: identify a specific painful problem; talk to the people who experience it; ship the smallest useful product; observe use and retention; iterate on evidence; recruit a small team that can execute; manage runway; and communicate progress with clarity. Fundraising, applications, hiring, and launch are downstream of the product and team story—not substitutes for making progress.

This repo turns those loops into explicit procedures, decision gates, and reusable artifacts. Every skill asks for evidence, labels assumptions, gives a concrete output contract, and includes a worked example. The runtime composes independent specialist perspectives but leaves decisions and external actions with the founder.

## 1. YC public methodology translated into repeatable skills

### Idea selection and problem quality

YC's Startup School curriculum places idea generation and evaluation before co-founder work, customer conversations, MVP building, launch, KPI-setting, and fundraising. Its public advice emphasizes specific problems, understanding the customer, and testing ideas through action rather than treating idea selection as a prediction contest.

**Repeatable practices implemented here:**

- Describe the customer narrowly enough to find and interview them.
- Separate observed pain from a founder's preferred solution.
- Score frequency, intensity, urgency, existing workarounds, budget/authority, and founder insight; keep the underlying evidence visible.
- Identify the riskiest assumption and a cheap test that could falsify it.
- Prefer a small group of users with urgent needs over broad, low-intent interest.

Relevant sources: [How to get startup ideas](https://www.ycombinator.com/library/8g-how-to-get-startup-ideas), [YC's essential startup advice](https://www.ycombinator.com/library/4D-yc-s-essential-startup-advice), [Startup School curriculum](https://www.startupschool.org/aspiring-founders).

### Customer discovery, office hours, and MVP

YC's public materials repeatedly place talking to users next to building and iterating. The MVP is framed as the first thing that can deliver a unit of value to the target customer—not a miniature version of the imagined end-state. YC recommends launching early enough to learn, then using real user behavior and conversations to decide what to improve.

YC's public description of its program says group office hours recur every two weeks and founders can book one-on-one sessions as often as they need; the topics change with company stage and the batch cycle. Public Office Hours episodes surface practical founder questions about marketplace cold starts, getting first users, whether to raise before building, and hiring or technical-team fit. The skill turns those patterns into original preparation prompts—not a copied or supposedly canonical YC question list: What decision must be made now? What have users actually done? What changed since the last review? Which assumption could invalidate the plan? What is the smallest next test? What specific help or introduction would unblock it?

**Repeatable practices implemented here:**

- Ask about recent concrete behavior, not hypothetical willingness to use a product.
- Avoid pitching before the problem is understood; record exact workarounds and consequences.
- Capture interview notes as observations, interpretations, and open questions separately.
- Define a single customer, a single painful job, one end-to-end value path, and a measurable activation event for the MVP.
- Use office-hours style reviews to force a plain-language company description, evidence, current bottleneck, and the next experiment.

Relevant sources: [How to Start a Startup: Building Product, Talking to Users, and Growing](https://www.ycombinator.com/library/dS-how-to-start-a-startup-building-product-talking-to-users-and-growing), [How to plan an MVP](https://www.ycombinator.com/library/6f-how-to-plan-an-mvp), [YC's essential startup advice](https://www.ycombinator.com/library/4D-yc-s-essential-startup-advice), [What Happens at YC](https://www.ycombinator.com/about), [Office Hours with Daniel Gross](https://www.ycombinator.com/blog/office-hours-with-daniel-gross), [Office Hours with Sam Altman](https://www.ycombinator.com/blog/office-hours-with-sam-altman).

### Co-founder fit and team formation

Startup School gives co-founder selection and working relationships a dedicated module. YC's public co-founder material highlights the long duration of the work, shared motivation, and the risk of treating equity as a retrospective reward for early work rather than an incentive for years of future execution. YC also advises keeping the founding team focused on the smallest group that can build, launch, and learn.

**Repeatable practices implemented here:**

- Compare mission commitment, pace, complementary skills, conflict style, ownership, and availability.
- Run a time-boxed working trial on a real problem before making long-term commitments.
- Discuss decision rights, role boundaries, expectations, vesting, and what happens if someone leaves.
- Do not present an equity calculator or generic split as legal advice; require professional counsel for company-specific documents.

Relevant sources: [Startup School curriculum](https://www.startupschool.org/aspiring-founders), [Co-Founder Equity Mistakes to Avoid](https://www.ycombinator.com/library/LP-co-founder-equity-mistakes-to-avoid), [How to split equity among co-founders](https://www.ycombinator.com/library/5x-how-to-split-equity-among-co-founders).

### Launch, growth, and product-market fit

YC's public guidance argues for shipping something useful, recruiting early users manually, doing high-touch work that will not scale, and treating growth as the consequence of an increasingly valuable product. Growth should be measured in cohorts and retention, not only top-of-funnel activity. A launch announcement is a distribution event; it is not proof of demand.

**Repeatable practices implemented here:**

- Launch to a named audience with a working product and a clear next step.
- Select one bottleneck metric at a time; run one falsifiable growth experiment with an owner, time window, and guardrails.
- Separate acquisition, activation, engagement, retention, referral, and revenue.
- Inspect cohorts and user behavior to detect whether usage persists after novelty.
- Treat qualitative user evidence and quantitative metrics as complementary.

Relevant sources: [YC's essential startup advice](https://www.ycombinator.com/library/4D-yc-s-essential-startup-advice), [How to Start a Startup: Building Product, Talking to Users, and Growing](https://www.ycombinator.com/library/dS-how-to-start-a-startup-building-product-talking-to-users-and-growing), [Startup School curriculum](https://www.startupschool.org/aspiring-founders).

### Metrics, business models, and default-alive planning

YC's curriculum dedicates a module to KPIs, prioritization, business models, pricing, and growth. Public YC writing defines the default-alive question in terms of whether the business can reach break-even before cash runs out if current revenue growth and expense assumptions continue. This is a scenario test, not a forecast guarantee.

**Repeatable practices implemented here:**

- Show revenue, gross margin, burn, cash, runway, and collection timing as separate inputs.
- State the period and assumptions behind revenue growth and expense projections.
- Calculate a simple default-alive scenario only when the data supports it; label missing inputs and sensitivities.
- Distinguish bookings, recognized revenue, cash collected, and contracted pipeline.
- Use contribution margin and payback assumptions when deciding whether growth spend is sustainable.

Relevant sources: [How Not to Fail](https://www.ycombinator.com/blog/how-not-to-fail/), [Default alive or default dead](https://www.ycombinator.com/library?categories=ALo0jQbA), [Startup School curriculum](https://www.startupschool.org/aspiring-founders).

### YC application, interview, fundraising, and demo day

The public YC interview guide emphasizes plain-language explanations, deep familiarity with the customer and market, actual product demos, user knowledge, and each founder's readiness to participate. The application and interview should represent the company's real status, not an embellished narrative. YC's seed-deck guidance favors concise, clear storytelling around company, problem, product, traction, insight, business model, market, team, and financing needs. Demo-day guidance emphasizes clarity, excitement, informativeness, memorability, and repeated practice.

**Repeatable practices implemented here:**

- Draft application answers from verified company facts and label projections or unvalidated claims.
- Prepare concise responses about customer, problem, solution, progress, growth, market, competitors, and founder roles.
- Include a demo path, a backup recording, and honest product limitations.
- Structure a deck around a coherent narrative; never invent traction, customer logos, market size, or revenue.
- Practice with interruption, short answers, difficult questions, and evidence-backed follow-ups.
- Fundraise with a target, milestone, use of funds, investor pipeline, and follow-up discipline; seek counsel for securities and legal documents.

Relevant sources: [YC Interview Guide](https://www.ycombinator.com/interviews), [How to build your seed round pitch deck](https://www.ycombinator.com/library/2u-how-to-build-your-seed-round-pitch-deck), [A Guide to Demo Day Presentations](https://www.ycombinator.com/blog/guide-to-demo-day-pitches), [How startup fundraising works](https://www.ycombinator.com/library/Il-how-startup-fundraising-works), [What Happens at YC](https://www.ycombinator.com/about).

### Hiring, investor updates, and founder retrospectives

YC's public operating advice links hiring pace to company stage, emphasizes keeping the team small while product-market fit is unproven, and asks founders to communicate progress and financial health clearly. The investor update and weekly-review skills therefore focus on truthful metrics, decisions, bottlenecks, risks, and asks—not polished narratives without evidence.

**Repeatable practices implemented here:**

- Hire against a role outcome and a current bottleneck, not a title or speculative org chart.
- Use consistent, job-related evaluation criteria and structured interviews.
- Make investor updates short and consistent: headline, metrics, wins, misses, runway, risks, and specific asks.
- Review goals versus outcomes, user evidence, key metric movement, what changed, and next week's highest-leverage action.

Relevant sources: [How Not to Fail](https://www.ycombinator.com/blog/how-not-to-fail/), [YC's essential startup advice](https://www.ycombinator.com/library/4D-yc-s-essential-startup-advice), [Startup School curriculum](https://www.startupschool.org/aspiring-founders).

## 2. GitHub and developer-tooling research

### `garrytan/gstack`

Inspected the public README, `skillify/SKILL.md`, `setup`, host-addition guide, uninstall guide, and skill-routing/contract documentation. Relevant design patterns:

- A skill is a role/workflow with a compact frontmatter contract; trigger phrases and explicit tool restrictions can make execution predictable.
- Skill descriptions provide lightweight discovery, while the full body and supporting resources are loaded when needed.
- Host configuration is treated as a compatibility surface: each host has distinct paths, capabilities, setup behavior, and validation rather than a false promise of feature parity.
- Installers distinguish project and user scope, keep an install registry, and protect user-owned files. Uninstall follows ownership evidence instead of deleting by name alone.
- Routing and output-contract hooks can improve skill invocation, but host support is not uniform.
- Product, engineering, review, QA, security, and release workflows are deliberately separated into specialist perspectives.

**Adopted:** short skill metadata, trigger language, role boundaries, explicit host installers, ownership manifests, a skill linter, workflow traces, and clear host support documentation.

**Not adopted:** browser automation, shell hooks, global configuration rewrites, telemetry, auto-updaters, browser binaries, proprietary prompts, or gstack code. This project intentionally does not run commands or make external changes on behalf of the model. Its installer only copies/removes its own skill files and preserves modified or additional user content.

Sources: [gstack README](https://github.com/garrytan/gstack), [gstack skillify/SKILL.md](https://github.com/garrytan/gstack/blob/main/skillify/SKILL.md), [setup](https://github.com/garrytan/gstack/blob/main/setup), [Adding a host](https://github.com/garrytan/gstack/blob/main/docs/ADDING_A_HOST.md), [uninstall](https://github.com/garrytan/gstack/blob/main/docs/uninstall.md), [skill routing and contracts](https://github.com/garrytan/gstack/blob/main/docs/skill-routing-and-contracts.md).

### YC Software organization: `qm`, `pi`, and `waas-mcp`

The `yc-software` GitHub organization publicly lists `qm`, `pi`, `waas-mcp`, and recruiting-related repositories. The inspected `qm` README describes a central core, isolated user/room workspaces, durable memory and permissions, and a deployable configuration boundary. `pi` documents a unified multi-provider LLM API, an agent loop, and a coding-agent CLI. The inspected `waas-mcp` README says the standalone server is superseded by the hosted Bookface MCP service.

**Adopted:** keep provider APIs behind one interface; keep core orchestration independent of model vendors; scope shared state to a run; make provider and model selection explicit; treat permissions and durable data as architectural concerns.

**Not adopted:** YC internal systems, Bookface access, YC credentials, proprietary data, or code from these repositories. `waas-mcp` is treated as a historical integration reference, not a current dependency.

Sources: [YC Software organization](https://github.com/yc-software), [qm](https://github.com/yc-software/qm), [pi](https://github.com/yc-software/pi), [waas-mcp](https://github.com/yc-software/waas-mcp).

### Agent Skills standard and `anthropics/skills`

The open Agent Skills format uses a folder containing a `SKILL.md`, YAML frontmatter with `name` and `description`, and optional resources. Progressive disclosure means agents can discover short descriptions first and load the detailed skill only when required. The Anthropic skills repository describes self-contained skill folders with instructions and supporting resources; its README also distinguishes the public skills examples from the broader open standard.

**Adopted:** one folder per skill, canonical frontmatter, short descriptions with activation triggers, progressive disclosure, separate examples, and a linter for directory/name/body contracts. Inputs and outputs are stored in `metadata` to stay within the open format's top-level field conventions.

Sources: [Agent Skills specification](https://agentskills.io/specification), [Anthropic skills repository](https://github.com/anthropics/skills), [Microsoft Agent Skills overview](https://github.com/microsoft/skills/blob/main/.github/docs/skills.md), [skills-ref reference validator](https://github.com/agentskills/agentskills/tree/main/skills-ref).

### Existing YC and founder skill collections

The GitHub repository search surfaced several projects directly adjacent to the requested name and audience. Their README files were inspected where the connector could retrieve them; the comparison below is about their published scope, not a claim that any project is inferior.

| Repository | What its published README says it does | Useful lesson / honest boundary |
|---|---|---|
| [riteshkew/yc-skills](https://github.com/riteshkew/yc-skills) | Combines a YC Winter 2026 company catalogue with a set of installable Claude skills inspired by selected company product categories. | A strong company-inspired skill pack and catalogue. It is not presented as a founder-operations team or general-purpose agent runtime. This project does not reproduce company products or catalogue data. |
| [ericshang98/yc-explorer-skill](https://github.com/ericshang98/yc-explorer-skill) | A portable skill plus a local YC-company data snapshot and dashboard, sourced from the public company search index. | Valuable for company discovery and personal research. This project does not compete as a YC-company database and does not bundle that dataset. |
| [romankurnovskii/awesome-founder-skills](https://github.com/romankurnovskii/awesome-founder-skills) | A substantial founder skill library, including competitor research, landing-page review, and a pitch-deck workflow with explicit caveats about research-derived scoring. | A direct and serious peer on founder skill depth and research integrity. This project should be judged on orchestration, typed handoffs, multimodal routing, provider portability, and testability—not a claim to own founder guidance. |
| [arturdeinis/startup-playbook-skill](https://github.com/arturdeinis/startup-playbook-skill) | A model-agnostic, stage-based startup playbook with exit gates and detailed supporting references, synthesized from public startup-class material. | A strong portable educational playbook. This project adds independently executable multi-role workflows and a runtime; it does not reproduce lecture transcripts or claim the playbook's pedagogy is novel. |
| [thisisfatih/apply-yc](https://github.com/thisisfatih/apply-yc) and [evalyze-ai/yc-application-coach](https://github.com/evalyze-ai/yc-application-coach) | Repository-search results identify application-focused tools; the available README retrieval was not sufficient for a detailed feature or license assessment. | Treat as adjacent application tooling only. Do not claim detailed superiority or reuse their implementation based on search metadata alone. |

The search also surfaced repositories with names such as `ycombinator-skills`. Some returned repository metadata but not an accessible README through the connected GitHub API at research time. No conclusions about their contents, quality, or license are drawn from a name alone.

### Broader skills and agent runtime references

The study set also included [obra/superpowers](https://github.com/obra/superpowers), [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills), [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills), and [microsoft/skills](https://github.com/microsoft/skills). These reinforce the value of coherent workflows, discoverable skill catalogs, host compatibility, and focused specialist instructions. [LangGraph](https://github.com/langchain-ai/langgraph), [Microsoft AutoGen](https://github.com/microsoft/autogen), [CrewAI](https://github.com/crewAIInc/crewAI), and [Agno](https://github.com/agno-agi/agno) are additional agent-orchestration references for graph/task delegation, agent-team abstractions, and runtime structure; this project intentionally implements a much narrower startup workflow runtime rather than claiming framework-level breadth.

**Positioning opportunity:** focus on startup-specific decision workflows; connect the skill catalog to typed multi-role handoffs; provide modality-aware provider selection; ship offline orchestration and evaluation fixtures; make human approval the default for consequential decisions; and document the limits of fixture-based evaluations.

No GitHub star counts are quoted in this research: search responses did not provide a verified, reproducible ranking snapshot. Repository popularity is not used as evidence of project quality.

Sources: [YC Skills](https://github.com/riteshkew/yc-skills), [YC Explorer Skill](https://github.com/ericshang98/yc-explorer-skill), [Awesome Founder Skills](https://github.com/romankurnovskii/awesome-founder-skills), [Startup Playbook Skill](https://github.com/arturdeinis/startup-playbook-skill), [Apply YC](https://github.com/thisisfatih/apply-yc), [YC Application Coach](https://github.com/evalyze-ai/yc-application-coach), [Superpowers](https://github.com/obra/superpowers), [Agentic Awesome Skills](https://github.com/sickn33/agentic-awesome-skills), [Claude Skills](https://github.com/alirezarezvani/claude-skills), [Microsoft Skills](https://github.com/microsoft/skills), [LangGraph](https://github.com/langchain-ai/langgraph), [AutoGen](https://github.com/microsoft/autogen), [CrewAI](https://github.com/crewAIInc/crewAI), [Agno](https://github.com/agno-agi/agno).

## 3. Modality and provider research

The adapters are designed around provider capabilities rather than a claim that every model accepts every media type:

| Provider | Native path used here | Fallback behavior |
|---|---|---|
| OpenAI | Responses API for text, image, and PDF input | Audio uses the `/audio/transcriptions` endpoint with `gpt-transcribe`, then supplies text to the selected model |
| Anthropic | Messages API for text, image blocks, and base64 PDF document blocks | Audio uses a supplied transcript or explicitly requested OpenAI transcription (`--transcribe-with-openai`); otherwise a clear unsupported-modality error |
| Google Gemini | `generateContent` with inline media for text, image, audio, and PDF | API errors are reported without silently dropping the media |
| Ollama | `/api/chat` for text and image bytes with a vision-capable model | PDF text extraction via optional `pypdf`; audio requires a transcript or explicitly requested OpenAI transcription |

Provider model aliases were checked against the current model catalogues on 26 November 2026. Defaults are `gpt-6.2-sol`, `claude-sonnet-5-5`, `gemini-3.8-flash`, and `gemma4`; all are configurable because aliases, availability, and pricing change. The Gemini adapter targets the Gemini Developer API with a Google API key. Gemini 4 Hydrogen is listed separately on Google Cloud's Gemini Enterprise Agent Platform and requires its project/location authentication setup; it is not substituted as a direct Developer API model ID. The OpenAI file-transcription documentation currently sets a 25 MB upload limit and recommends `gpt-transcribe` for recorded audio. The project sets a 25,000,000-byte per-file local limit across media types, aligned to the documented transcription ceiling so audio is not accidentally sent over the provider's limit.

Sources: [OpenAI model catalogue](https://developers.openai.com/api/docs/models), [OpenAI file inputs](https://developers.openai.com/api/docs/guides/file-inputs), [OpenAI speech-to-text](https://developers.openai.com/api/docs/guides/speech-to-text), [Anthropic model catalogue](https://platform.claude.com/docs/en/models/overview), [Anthropic vision](https://platform.claude.com/docs/en/build-with-claude/vision), [Anthropic PDF support](https://platform.claude.com/docs/en/build-with-claude/pdf-support), [Gemini Developer API model catalogue](https://ai.google.dev/gemini-api/docs/models), [Gemini Developer API pricing/model IDs](https://ai.google.dev/gemini-api/docs/pricing), [Gemini Enterprise Agent Platform's Gemini 4 Hydrogen docs](https://cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen), [Gemini document processing](https://firebase.google.com/docs/ai-logic/analyze-documents), [Gemini audio analysis](https://firebase.google.com/docs/ai-logic/analyze-audio), [Ollama Gemma 4 library](https://ollama.com/library/gemma4), [Ollama vision](https://docs.ollama.com/capabilities/vision), [Ollama API](https://docs.ollama.com/api).

## 4. What this project deliberately does not claim

- It is not a Y Combinator product, partner, accelerator, or endorsement.
- It does not contain YC course transcripts or Paul Graham essays.
- It does not predict acceptance, funding, product-market fit, or startup success.
- It does not claim a benchmark advantage or fabricated performance metric.
- Offline fixture evaluations verify code paths and output contracts; they do not prove that a live model gives excellent startup advice.
- It does not execute code, send emails, contact customers, submit applications, or make financial/legal decisions.

## 5. Licensing and reuse policy

The implementation and original skills in this repository are authored for this project and released under the MIT License. This research document links to external material and summarizes observed practices in original wording. No YC essays, Startup School transcripts, logos, or third-party repository code/skill text are bundled. Third-party documentation is linked, not copied. Future contributions that vendor external content must include its exact source, license, required notices, and an explicit compatibility review before merging.



## Phase II expansion snapshot — 26 November 2026

The second-phase review broadened the library from early founder milestones into the day-to-day work of operating a company. The added workflows include market segmentation, competitive intelligence, positioning, annual planning, product analytics, product roadmaps, usability testing, brand systems, founder-led sales, B2B outbound, enterprise sales, customer onboarding and success, partnerships, content marketing, budget scenarios, cap-table readiness, board meetings, investor pipeline, operating cadence, SOPs, team onboarding, performance feedback, risk, security, privacy, incident response, support operations, and procurement.

The canonical repository now contains 46 skill folders. Every skill remains a portable Markdown directory; the website catalogue is generated from the canonical frontmatter and its consistency is tested. The new website is static and dependency-free, with no analytics or third-party scripts. GitHub Pages deployment is configured but requires the repository owner to enable Pages in repository settings.

The GitHub research distinguished `yc-software` projects from the broader `ycombinator` organisation. The relevant patterns and per-repository license checks are documented in [docs/RESEARCH_INDEX.md](docs/RESEARCH_INDEX.md). The expansion does not vendor source or skill prose from the referenced repositories. In particular, the recruiting repository did not expose a license file during this review, and `waas-mcp` describes itself as superseded; neither was copied.

The general framework review compared stateful graph, role/team, multi-turn conversation, and explicit handoff patterns. This project deliberately retains a bounded, concurrent-specialist → founder-synthesis workflow rather than attempting to recreate a general agent framework. The workflow is more inspectable and easier to test for the intended brief-generation use case; it is not a replacement for long-running background orchestration or enterprise permission systems.
