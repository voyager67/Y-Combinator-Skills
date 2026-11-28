# Research index: startup skills, YC material, and agent systems

**Snapshot date:** 26 November 2026  
**Purpose:** Record the public references used to expand Y Combinator Skills. This is an independent synthesis, not a YC product or a reproduction of YC courseware.

## Research conclusions

The category already has several strong resources. Some are founder playbooks, some are skill catalogs, some are company databases, some are hiring tools, and some are general agent runtimes. The opportunity is not to claim that no one has published startup skills before. It is to combine four things in one small, inspectable project:

1. A stage-aware, company-wide skill library from idea discovery through company operations.
2. One portable `SKILL.md` source format that can be read directly by compatible agents without this runtime.
3. A small model-agnostic orchestrator with bounded concurrent specialists and validated JSON handoffs.
4. A public, searchable website whose catalogue is generated from the repository's own skill files and checked for drift.

The skills are useful as decision aids, not as proof that a business is good. Every skill should separate facts from hypotheses, name missing evidence, set an owner and checkpoint, and keep human responsibility explicit.

## 1. Y Combinator public material

YC's public Startup Library and Startup School resources cover the company lifecycle: ideas, co-founders, talking to users, MVPs, growth, sales, hiring, fundraising, finances, culture, and operating. The project translates those topics into workflows rather than copying essays, lecture transcripts, videos, or branded materials.

| Public source | Repeatable practice translated into this project |
|---|---|
| [YC's essential startup advice](https://www.ycombinator.com/library/4D-yc-s-essential-startup-advice) | Launch something useful, learn directly from customers, stay focused, do manual work early, and don't confuse fundraising or valuation with success. |
| [Startup School curriculum](https://www.startupschool.org/aspiring-founders) | Treat idea selection, founder fit, customer discovery, MVP, metrics, growth, and fundraising as connected but stage-dependent work. |
| [YC's How to Start a Startup library](https://www.ycombinator.com/library) | Build an indexed set of focused workflows across product, sales, growth, team, and company operations. |
| [How to plan an MVP](https://www.ycombinator.com/library/6f-how-to-plan-an-mvp) | Scope an end-to-end first value path, not a toy feature list; ship to learn. |
| [How to Start a Startup: Building Product, Talking to Users, and Growing](https://www.ycombinator.com/library/dS-how-to-start-a-startup-building-product-talking-to-users-and-growing) | Keep product development and customer contact as a tight feedback loop. |
| [YC interview guide](https://www.ycombinator.com/interviews) | Explain the product clearly, know the customer and metrics deeply, demonstrate the product, and answer from actual company evidence. |
| [What Happens at YC](https://www.ycombinator.com/about) | Treat first customers, public launch, demo day, and fundraising as distinct operating moments with different preparation needs. |
| [How to build your seed round pitch deck](https://www.ycombinator.com/library/2u-how-to-build-your-seed-round-pitch-deck) | Build a short, legible, evidence-based company narrative; don't invent traction or market claims. |
| [A Guide to Demo Day Presentations](https://www.ycombinator.com/blog/guide-to-demo-day-pitches) | Make the company understandable and memorable, and rehearse a clear short presentation. |
| [How startup fundraising works](https://www.ycombinator.com/library/Il-how-startup-fundraising-works) | Make fundraising a planned process with an actual milestone, use of funds, investor pipeline, and follow-through. |
| [How Not to Fail](https://www.ycombinator.com/blog/how-not-to-fail/) and [default-alive material](https://www.ycombinator.com/library?categories=ALo0jQbA) | Keep burn, cash, runway, growth assumptions, and downside scenarios visible. |
| [YC sales resources](https://www.ycombinator.com/library) | Give founders practical prospecting, discovery, outreach, and pipeline workflows rather than assuming an early sales team exists. |
| [Co-founder equity mistakes](https://www.ycombinator.com/library/LP-co-founder-equity-mistakes-to-avoid) and [how to split founder equity](https://www.ycombinator.com/library/5x-how-to-split-equity-among-co-founders) | Structure difficult conversations and prepare questions for professional legal advice; don't present generic equity rules as legal guidance. |

### Principles carried into the new skill set

- **Customer behaviour beats hypothetical enthusiasm.** Ask about the last time a user faced the problem, what they did, what it cost, and what they tried before.
- **Launch and learn before scaling.** Early acquisition and support may be manual; the important output is learning and repeat usage, not a large activity count.
- **Retention is a product signal.** Growth workflows should inspect activation and retention before treating paid acquisition or virality as a solution.
- **Cash is a decision variable.** Scenario models should expose assumptions, cash timing, burn, runway, and the event that changes the plan.
- **Hiring is a company design decision.** Define outcomes, fair scorecards, ownership, onboarding, and feedback; never delegate employment decisions to an opaque score.
- **Application and investor material must be honest.** Facts, estimates, projections, and aspirations should be labeled distinctly.

## 2. YC GitHub and official software references

The GitHub research distinguished repositories under the `yc-software` organisation from projects under the `ycombinator` organisation. They are useful references for architecture and founder workflows, but they are not a public canonical YC Skills API.

| Repository | License / status checked | Relevant pattern | How this project uses the research |
|---|---|---|---|
| [yc-software/qm](https://github.com/yc-software/qm) | MIT | Shared agent workspaces, scope-aware memory and permissions, skill sharing, background jobs, and deployable team infrastructure. | Adopted the importance of explicit state, scoped work, permissions, and clear boundaries. This project is a local CLI and skill library, not a persistent multiplayer service. |
| [yc-software/pi](https://github.com/yc-software/pi) | MIT | Agent loop separated from provider API, provider collections, usage tracking, context serialization, and cross-provider handoff. | Reinforced the provider-interface design and usage-budget accounting. No Pi code is bundled. |
| [yc-software/recruiting](https://github.com/yc-software/recruiting) | No repository license file surfaced during this review; no source copied. | Hiring skills separate process from company-specific configuration and connect to ATS, email, calendar, and recruiting MCP tools. Its README explicitly warns against spam and says founder judgement remains necessary. | Added recruiting, onboarding, performance, and company-operations workflows. The repo does not import private hiring integrations or company-specific configuration. |
| [yc-software/waas-mcp](https://github.com/yc-software/waas-mcp) | README marks it superseded by Bookface MCP; no repository license file surfaced during this review. | Shows the shape of authenticated recruiting, company launch, scheduling, and fundraising tools. | Used only as context. No code, API schema, or account integration is copied or implemented. |
| [yc-software/minecraft-agent-harness](https://github.com/yc-software/minecraft-agent-harness) | MIT | Durable per-agent sessions, team configuration, provider choices, and per-agent state. | Reinforced that agent state and shared work should be explicit. Its game-specific tools are unrelated and not imported. |
| [yc-software/t3code](https://github.com/yc-software/t3code) | MIT | A local agent control plane with multiple agent frontends, remote approval, and Git workflows. | Informs the distinction between portable skill instructions and a UI/control-plane product. This site is a static documentation/catalogue site, not a remote agent controller. |
| [Y Combinator on GitHub](https://github.com/ycombinator) | Multiple repositories; each repo's license applies. | Public code, documentation, developer tools, and other historical and current projects. | Reviewed as a source ecosystem, not as a unified skill collection. No logo or source tree is copied. |
| [YC Software on GitHub](https://github.com/yc-software) | Repository-specific licenses | Current YC software projects include agent, recruiting, and developer-tool work. | Reference links are kept in this index for future review. |

**Important:** an accessible public repository is not automatically reusable. `yc-software/recruiting` and `yc-software/waas-mcp` did not expose a license file in the reviewed paths; the project therefore does not vendor their files. Where a repository includes an MIT or Apache license, redistribution still requires the exact notice and license terms to be retained. No source from these repositories is bundled in this expansion.

## 3. Similar startup and founder skill collections

| Project | Repository | License inspected | Focus and distinction |
|---|---|---|---|
| Startup Playbook skill | [arturdeinis/startup-playbook-skill](https://github.com/arturdeinis/startup-playbook-skill) | MIT | Detailed stage-based founder roadmap with stage references, exit gates, and public lecture attribution. Strong direct reference for stage sequencing. This expansion uses the stage-gate concept but does not copy the repository's prose or reference files. |
| Awesome Founder Skills | [romankurnovskii/awesome-founder-skills](https://github.com/romankurnovskii/awesome-founder-skills) | MIT | Founder skill collection with competitor research, landing-page checks, pitch-deck review, source caveats, and explicit limitations. Strong quality bar for sourced analysis and anti-fabrication rules. |
| YC Skills | [riteshkew/yc-skills](https://github.com/riteshkew/yc-skills) | MIT | Company-inspired skills based on public YC batch companies. The project is closer to a catalog of company-product capabilities than a complete founder/company operating system. |
| YC Explorer Skill | [ericshang98/yc-explorer-skill](https://github.com/ericshang98/yc-explorer-skill) | MIT | Searchable YC company data and a personal local dashboard. Useful discovery and dashboard pattern, not an operating playbook for founders. This project does not query the YC index or bundle its company data. |
| YC Application Coach | [evalyze-ai/yc-application-coach](https://github.com/evalyze-ai/yc-application-coach) | Not assessed in this research pass | Focused on application preparation, narrower than the end-to-end company skill library. |
| Agentic Awesome Skills | [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | MIT for original code, CC BY 4.0 for original writing; imported entries retain their own licenses | Large skill catalogue with provenance, catalog inspection, and selective install guidance. Its own license notes are a good reminder that imported skills need per-source provenance. |
| Awesome Agent Skills | [VoltAgent/awesome-agent-skills](https://github.com/VoltAgent/awesome-agent-skills) | MIT | Curated index of skills from engineering teams and the community; stresses provenance over bulk-generated skill count. |

### What the expansion adds beyond a founder-only collection

The new skills extend the original founder set into recurring company work: market segmentation, competitive intelligence, positioning, annual planning, product analytics, usability, brand systems, B2B and enterprise sales, onboarding, customer success, partnerships, content, budget scenarios, cap-table readiness, board preparation, investor pipeline, company cadence, SOPs, team onboarding, performance feedback, risk management, security, privacy, incident response, support operations, and procurement.

The goal is not to include every imaginable business task. Each workflow needs a clear trigger, a useful input/output contract, a repeatable process, forcing questions, failure modes, and a worked example. A narrow, tested skill is preferable to an unreviewed generic instruction file.

## 4. Agent Skills format and host conventions

The project follows the vendor-neutral [Agent Skills specification](https://agentskills.io/specification): one directory per skill, a required `SKILL.md`, YAML frontmatter with `name` and `description`, and optional `scripts/`, `references/`, and `assets/`. The `metadata` mapping contains the project-specific inputs, outputs, category, roles, and stage fields. The implementation does not depend on experimental `allowed-tools` behavior.

Useful host and ecosystem references reviewed:

- [Anthropic Skills](https://github.com/anthropics/skills): self-contained skills and progressive disclosure; its README says many skill examples are Apache-2.0; check the individual skill and bundled-resource notices before redistribution.
- [Microsoft Skills](https://github.com/microsoft/skills): selective skills, agent definitions, MCP configurations, and a browsable catalog.
- [Vercel Agent Skills](https://github.com/vercel-labs/agent-skills): distribution and host-aware installation patterns.
- [gstack](https://github.com/garrytan/gstack): declarative host configuration, ownership-aware install/uninstall, role-based review, QA, and shipping workflows.
- [Superpowers](https://github.com/obra/superpowers): structured development process, explicit approval gates, and multi-host installation guidance.

Host paths can and do evolve. The installer exposes named path profiles, but the project does not claim to have certified every agent release. For each target host, check its current documentation and confirm the destination before using a global install.

## 5. Orchestration architecture research

General-purpose frameworks solve different orchestration problems:

- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/) documents sequential, concurrent, handoff, group-chat, and manager-directed patterns, along with human approval and request-info interactions.
- [CrewAI](https://docs.crewai.com/) separates Flows (stateful process/control flow) from Crews (role-specialized task execution) and documents memory as an explicit system.
- [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview) models stateful graph execution with checkpointing and human interrupts. That is a better fit than a single local run when work must resume over time or wait for approval.
- [AutoGen](https://microsoft.github.io/autogen/stable/) offers conversational agent teams, group-chat patterns, and handoff mechanisms. This is more flexible than a fixed team but can be harder to budget and validate than bounded specialist reports.
- [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/) makes handoffs, guardrails, sessions, and tracing explicit primitives. It is a useful reference for control transfer and observability, but this repository remains a smaller local orchestration layer rather than an SDK wrapper.

This project chooses a much smaller pattern: parallel, independent specialist reviews followed by a founder synthesis. That choice is appropriate for a founder brief that benefits from different lenses without requiring a persistent group conversation or autonomous routing mesh. It avoids hidden agent-to-agent free-form context sharing by using typed JSON handoffs. For longer-running company workflows, resumable jobs, background watches, approvals, tool execution, team identity, permissions, and shared memory, a full agent framework or service architecture may be a better fit.

## 6. Product and implementation decisions

| Decision | Rationale |
|---|---|
| Python standard-library core | Keeps the local CLI, tests, HTTP adapters, filesystem install, and budget logic small and inspectable. |
| Provider interface | Keeps provider auth, endpoint conventions, and response parsing outside the orchestration contract. |
| Capability-aware modality routing | Prevents media from being silently removed when a model lacks image, audio, or PDF support. |
| Typed JSON handoffs | Makes specialist outputs validatable and easier to store, inspect, test, and pass to a synthesis step. |
| Offline mock evaluations | Lets contributors test routing and contract behavior without credentials or paid requests. |
| Generated website catalogue | Prevents the static website from becoming a separate, stale list of skills. |
| File-level installer ownership | Prevents overwriting a user's unrelated skill folder and preserves user edits on uninstall. |

## 7. Licensing, reuse, and content integrity

- The repository's original code and documentation are released under the root MIT license.
- YC ideas are summarized in original wording, and readers are directed to canonical public sources. No YC essays, lecture transcripts, quotations beyond ordinary attribution, logos, or proprietary content are bundled.
- Third-party repositories are linked and described. Their source code and skill prose are not copied into this expansion.
- A repository with no license file is not treated as permission to copy or redistribute its contents.
- Future vendoring requires an exact source URL, a pinned source commit, a compatible license, the full license and attribution notices, and a review of all nested licenses and quoted materials.

## 8. Limits of this research

This is a focused research snapshot, not a comprehensive crawl of every repository or skill on the web. GitHub search and repository contents can change, and host paths can move. The skill evaluation suite uses deterministic fixtures; it verifies contracts and code paths, not model quality or business outcomes. Any current provider model name, price, host path, or legal/compliance rule must be rechecked before operational use.
