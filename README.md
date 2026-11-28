<div align="center">
  <h1>Y Combinator Skills</h1>
  <h3>Run the company. <em>Not just the prompts.</em></h3>
  <p><strong>A local-first AI operating crew for the real work of building a company.</strong></p>
  <p>
    46 founder workflows&nbsp; · &nbsp;6 specialist roles&nbsp; · &nbsp;4 model providers&nbsp; · &nbsp;14+ agent-host profiles
  </p>
  <p>
    <a href="#quickstart"><strong>Get started →</strong></a>&nbsp;&nbsp; · &nbsp;&nbsp;
    <a href="#the-skill-library">Explore the skills</a>&nbsp;&nbsp; · &nbsp;&nbsp;
    <a href="ARCHITECTURE.md">Read the architecture</a>
  </p>
  <p>
    <img alt="MIT license" src="https://img.shields.io/badge/license-MIT-8fca55?style=flat-square">
    <img alt="Python 3.10 plus" src="https://img.shields.io/badge/python-3.10%2B-3776ab?style=flat-square">
    <img alt="46 startup workflows" src="https://img.shields.io/badge/startup_workflows-46-203b2c?style=flat-square">
    <img alt="6 specialist roles" src="https://img.shields.io/badge/specialist_roles-6-203b2c?style=flat-square">
    <img alt="4 model providers" src="https://img.shields.io/badge/model_providers-4-203b2c?style=flat-square">
    <img alt="138 offline evaluation scenarios" src="https://img.shields.io/badge/offline_eval_scenarios-138-203b2c?style=flat-square">
  </p>
  <p><sub>Independent, unofficial open-source project · Not affiliated with or endorsed by Y Combinator</sub></p>
</div>

<p align="center">
  <img src="docs/assets/startup-team-loop.gif" width="360" alt="Animated illustration of specialist modules coordinating around a shared startup team hub">
</p>

Most founders do not have a prompt problem. They have a **coordination problem**.

Customer discovery competes with product decisions. Sales competes with hiring. Runway competes with growth. Every important decision needs context, evidence, trade-offs, and an owner—and the work rarely arrives in a neat sequence.

**Y Combinator Skills gives your AI agent a structured operating crew for that work.** It combines a library of portable founder workflows with six specialist perspectives and a bounded multi-agent runtime. Bring your own model, keep the workflow in your environment, and turn vague questions into evidence to collect, decisions to make, and actions to own.

This is not a promise that AI can build a company for you. It is a practical system for helping people do the hard work with more structure and less chaos.

---

## The product at a glance

<p align="center">
  <img src="docs/assets/website-preview.png" width="100%" alt="Preview of the Y Combinator Skills website and interactive founder workflow catalogue">
</p>

| You bring | The toolkit provides |
|---|---|
| A company question, goal, or messy decision | A relevant, structured founder workflow |
| Your preferred model | OpenAI, Anthropic, Google Gemini, or local Ollama adapters |
| Context and supporting files | Capability-aware text, image, audio, and PDF routing |
| A need for more than one point of view | Six specialist roles with validated, typed handoffs |
| Your existing coding-agent environment | Safe skill installers for 14 named hosts plus a generic Agent Skills profile |
| A need to stay in control | Local execution, bounded budgets, explicit fallbacks, and redacted traces |

## Why it is different

### 1. A library built around company-building work

Not a random pile of prompts. Each of the **46 standalone `SKILL.md` workflows** is structured around a real operating job: when to use it, what information it needs, what to do, what a useful output looks like, what can go wrong, and an example of the finished work.

### 2. Six perspectives, one decision process

A single model can answer a question. A coordinated team can challenge it from multiple responsibilities. Specialist roles review the task in parallel, return structured handoffs, and—when the founder role is included—feed a final synthesis owned by the founder perspective.

### 3. Your model, your environment

Use one of the supported provider adapters, run locally with Ollama, or install the portable skills into a compatible host and use that host's own agent runtime. The orchestrator is optional: the skill files remain readable and usable on their own.

### 4. Multimodal by design—not by assumption

Attach images, audio, or PDFs. The router checks what the selected provider actually accepts. When a modality is unsupported, it requests an explicit description, transcript, provider change, or documented PDF extraction path. It does not silently pretend that an attachment was understood.

### 5. Guardrails that make the system easier to trust

Execution has call, token, retry, and concurrency limits. A cost ceiling can be configured when you provide pricing rates. Run traces record operational metadata while excluding raw prompts, model responses, media bytes, and secrets by default. Host installers track ownership and refuse to overwrite unowned or modified files.

---

## The skill library

The library covers the work from first idea to repeatable company operations. A few entry points:

| Area | Start here |
|---|---|
| **Direction & founder decisions** | [Idea teardown](skills/idea-teardown/SKILL.md) · [Office hours](skills/office-hours/SKILL.md) · [Co-founder fit](skills/cofounder-fit/SKILL.md) · [Annual planning](skills/annual-planning/SKILL.md) |
| **Customers & product** | [Customer discovery](skills/customer-discovery/SKILL.md) · [Market segmentation](skills/market-segmentation/SKILL.md) · [MVP scoping](skills/mvp-scoping/SKILL.md) · [Product-market fit](skills/product-market-fit/SKILL.md) · [Product roadmap](skills/product-roadmap/SKILL.md) |
| **Positioning & growth** | [Positioning](skills/positioning-and-messaging/SKILL.md) · [Founder-led sales](skills/founder-led-sales/SKILL.md) · [B2B outbound](skills/b2b-outbound/SKILL.md) · [Growth experiments](skills/growth-experiments/SKILL.md) · [Launch planning](skills/launch-planning/SKILL.md) |
| **Money & fundraising** | [Pricing](skills/business-model-and-pricing/SKILL.md) · [Runway / default-alive](skills/metrics-default-alive/SKILL.md) · [Budget scenarios](skills/budget-scenarios/SKILL.md) · [Fundraising](skills/fundraising/SKILL.md) · [Investor updates](skills/investor-update/SKILL.md) |
| **People & operations** | [Hiring](skills/hiring/SKILL.md) · [Team onboarding](skills/team-onboarding/SKILL.md) · [Operating system](skills/company-operating-system/SKILL.md) · [SOP design](skills/process-sop-design/SKILL.md) · [Performance feedback](skills/performance-and-feedback/SKILL.md) |
| **Trust & resilience** | [Security review](skills/security-review/SKILL.md) · [Privacy governance](skills/privacy-data-governance/SKILL.md) · [Incident response](skills/incident-response/SKILL.md) · [Customer support operations](skills/customer-support-operations/SKILL.md) |

Every workflow is independently usable. Browse all of them in [`skills/`](skills/) or launch the searchable website locally using the instructions in [`site/README.md`](site/README.md).

## Meet the six specialist roles

| Role | What it brings to the table |
|---|---|
| **Founder** | Customer value, focus, trade-offs, accountability, and the next decisive action |
| **Partner** | Skepticism, assumption checks, evidence gaps, and downside cases |
| **Engineer** | Feasibility, dependencies, architecture, and implementation risk |
| **Designer** | User journey, comprehension, accessibility, and product friction |
| **Growth** | Acquisition, activation, retention, referrals, and measurable experiments |
| **Finance** | Cash, runway, pricing, margins, unit economics, and scenarios |

<p align="center">
  <img src="docs/assets/architecture.svg" width="100%" alt="Architecture diagram showing inputs, skill library, modality router, bounded orchestrator, six specialist roles, founder synthesis, model providers, and host installers">
</p>

## Quickstart

### 1. Clone and install

```bash
git clone https://github.com/voyager67/y-combinator-skills.git
cd y-combinator-skills
python -m pip install -e .
```

Python 3.10 or newer is required. The core package has no mandatory third-party runtime dependencies. For text extraction from PDFs when using a provider without native PDF support, install the optional extra:

```bash
python -m pip install -e ".[pdf]"
```

### 2. See what is available

```bash
ycskills list
```

### 3. Run your first workflow

With a local Ollama model available:

```bash
ycskills run \
  --skill idea-teardown \
  --provider ollama \
  --task "Evaluate this idea: an assistant that helps independent repair shops recover missed appointments."
```

For a hosted model, choose `openai`, `anthropic`, or `google` and set the matching API key in your shell. Provider credentials are not stored in the repository.

### 4. Bring in the whole team

`team` runs the six specialist roles by default, with the founder role synthesizing the validated handoffs:

```bash
ycskills team \
  --skill customer-discovery \
  --provider ollama \
  --task "Identify the highest-risk assumptions and design a two-week customer discovery sprint."
```

Choose specific perspectives by repeating `--role`:

```bash
ycskills team \
  --skill mvp-scoping \
  --provider openai \
  --role founder --role partner --role engineer --role designer \
  --task "Scope the smallest useful version of this product and identify what not to build."
```

### 5. Give the workflow real context

Attach one or more media files with `--file`:

```bash
ycskills run \
  --skill pitch-deck \
  --provider google \
  --file ./pitch-deck.pdf \
  --task "Review the narrative, missing evidence, and questions an investor may ask."
```

Audio is sent natively to Gemini. Other providers can use a supplied transcript or the explicit `--transcribe-with-openai` fallback. That fallback sends the selected audio to OpenAI for transcription only when you request it. See the [installation and modality guide](docs/INSTALLATION.md) before sending sensitive files to a hosted provider.

---

## Providers and modalities

| Provider | Text | Images | Audio | PDF |
|---|:---:|:---:|:---:|:---:|
| **OpenAI** | ✓ | Native | Explicit transcription fallback or supplied transcript | Native |
| **Anthropic** | ✓ | Native | Explicit transcription fallback or supplied transcript | Native |
| **Google Gemini** | ✓ | Native | Native | Native |
| **Ollama** | ✓ | Model-dependent image support | Supplied transcript or explicit transcription fallback | Text extraction with optional `pypdf` |

The runtime uses capability declarations rather than assuming all models accept the same inputs. Model capabilities and provider API details can change; verify the exact model you configure. Scanned PDFs may need OCR outside this project. OCR is not silently started.

## Install skills into your agent host

The installer copies the canonical skill folders and records file-level ownership. It does not rewrite host configuration, install hooks, edit shell startup files, register MCP servers, or start background processes.

```bash
# Claude Code
ycskills install --host claude --scope project --target .

# Codex CLI
ycskills install --host codex --scope project --target .

# Cursor
ycskills install --host cursor --scope project --target .
```

Profiles are also included for OpenCode, Gemini CLI, GitHub Copilot, Windsurf, Cline, Roo Code, Goose, Kiro, Antigravity, Continue, Trae, and a generic Agent Skills directory. These are destination profiles—not a claim that every host version has been live-certified. Check the [full profile table and safe uninstall behavior](docs/INSTALLATION.md).

To remove only unchanged files still owned by the installer:

```bash
ycskills uninstall --host claude --scope project --target .
```

## How the runtime works

```mermaid
flowchart LR
    A[Founder task + optional media] --> B[Skill loader]
    B --> C[Capability-aware modality router]
    C --> D[Bounded orchestrator]
    D --> E[Partner / Engineer / Designer / Growth / Finance]
    E --> F[Validated JSON handoffs]
    F --> G[Founder synthesis]
    G --> H[Decision brief + next actions]
    D --> I[Run-scoped state + redacted trace]
    C --> J[OpenAI / Anthropic / Gemini / Ollama]
```

The specialists receive the same initial task and a read-only snapshot of initial state; they do not race to consume each other's partial outputs. The founder synthesis step receives validated handoffs and gets its own share of the same call and token budget. Agents do not receive shell, browser, database, or general-purpose tool access through this runtime.

For implementation details, request and handoff schemas, limits, trace fields, and security boundaries, read [`ARCHITECTURE.md`](ARCHITECTURE.md).

## Safety and operational boundaries

This project is designed to be useful without pretending to be autonomous infrastructure.

- **No hidden tool execution.** The runtime does not give agents shell, browser, database, email, or arbitrary filesystem tools.
- **No silent modality changes.** Unsupported attachments produce a clear error or an explicit, documented fallback.
- **Bounded runs.** Calls, estimated tokens, concurrency, and retries have limits. An optional projected cost ceiling requires rates you provide; it is not a provider-side billing guarantee.
- **Redacted traces.** Raw prompts, model responses, media bytes, authentication headers, and secrets are excluded from trace events by default.
- **Conservative installers.** Unowned collisions and modified installed content are preserved rather than overwritten or deleted.
- **Human accountability.** People must review hiring, investment, legal, tax, cap-table, privacy, security, and outbound-communication decisions.

Treat business context and outputs as confidential. Review provider data handling and your organization's policies before sending sensitive information to any hosted model.

## Tests and evaluation

The repository includes **138 offline fixture scenarios**—three for each of the 46 skills. They exercise the skill loader, orchestrator, mock provider, handoff parser, and rubric matcher without requiring a live API key.

```bash
python scripts/build_site_catalog.py --check
python scripts/lint_skills.py
python -m unittest discover -s tests -v
ycskills eval
bash scripts/fresh_clone_test.sh
```

**Important:** passing offline scenarios demonstrates that the workflows are discoverable and that the evaluation contracts run. It does not prove live model accuracy, factual reliability, host-version compatibility, startup outcomes, or production readiness in your environment. Use anonymized cases, human review, repeated live trials, and regression tracking before relying on it for consequential decisions.

## Project map

```text
skills/                 46 portable founder and company workflows
src/ycskills/           CLI, providers, modality router, orchestrator and installers
evals/                  Offline fixture scenarios
tests/                  Unit and integration-contract tests
site/                   Static, searchable skill catalogue and website
docs/                   Install guide, launch guide, research index and visual assets
.github/workflows/      CI checks and optional GitHub Pages deployment
```

Useful project documents: [Architecture](ARCHITECTURE.md) · [Research and design decisions](RESEARCH.md) · [Research index](docs/RESEARCH_INDEX.md) · [Installation guide](docs/INSTALLATION.md) · [Launch checklist](docs/LAUNCH.md) · [Security policy](SECURITY.md) · [Contributing](CONTRIBUTING.md).

## Help build a better founder toolkit

A useful open-source project gets stronger when real founders, operators, engineers, designers, and investors challenge it with real workflows.

- **Found it useful?** Star the repository so other builders can discover it, and share it with one founder or operator who would put it to work.
- **Found a gap?** Open an issue with the role, stage, and decision the missing workflow should support.
- **Have a better method?** Submit a focused pull request with an example, a failure mode, and a way to evaluate the result.

Please read [CONTRIBUTING.md](CONTRIBUTING.md) before proposing changes. Do not submit private company data, customer information, API keys, or confidential pitch materials.

---

## Project status and disclaimer

This is an independently developed, open-source project. Its workflows are decision-support materials, not professional advice, and its local tests are not a substitute for live provider validation, security review, host compatibility testing, or operational due diligence.

**Y Combinator Skills is unofficial and is not affiliated with, sponsored by, approved by, or endorsed by Y Combinator.** The project does not represent Y Combinator, provide access to any YC program, or reproduce YC's proprietary materials. It does not predict application acceptance, fundraising outcomes, product-market fit, or business success.

<p align="center"><strong>Build with evidence. Decide with clarity. Keep the company moving.</strong></p>
