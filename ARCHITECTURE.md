# Architecture

## Design goals

1. Keep the skill pack portable across coding agents through the open `SKILL.md` convention.
2. Keep model-provider details behind one typed request/response contract.
3. Route image, audio, and PDF inputs through capabilities, with explicit fallbacks rather than silent media loss.
4. Give every agent a constrained role and a typed handoff.
5. Bound cost exposure, retries, concurrency, and retained data.
6. Make offline verification possible without credentials or paid API calls.

## Why Python

Python is the implementation language because the primary product is founder workflow orchestration, not a UI framework or a browser automation engine. Python's standard library supplies the CLI, HTTP transport, JSON handling, concurrency, filesystem operations, and test runner. Provider SDKs are intentionally avoided: the adapters use documented HTTPS APIs with `urllib`, which keeps installation small and makes HTTP behavior testable with mocks. Python also has a mature optional ecosystem for PDF text extraction. TypeScript would be a strong choice for a browser-first product, but would add a Node runtime and dependency-management burden without improving this CLI-first MVP.

The package targets Python 3.10+ and has no mandatory runtime dependencies. The optional `pdf` extra installs `pypdf`; the `dev` extra installs Ruff, mypy, and pytest.

## System diagram

```mermaid
flowchart TD
  CLI[ycskills CLI] --> SkillLoader[Skill loader and linter]
  CLI --> Router[Modality router]
  CLI --> Orchestrator[Multi-agent orchestrator]
  SkillLoader --> Orchestrator
  Router --> Orchestrator
  Orchestrator --> Budget[Token, call and cost budget]
  Orchestrator --> State[Run-scoped shared state]
  Orchestrator --> Trace[Redacted execution trace]
  Orchestrator --> Roles[Founder / Partner / Engineer / Designer / Growth / Finance]
  Roles --> Provider[Provider interface]
  Provider --> OpenAI[OpenAI adapter]
  Provider --> Anthropic[Anthropic adapter]
  Provider --> Google[Google Gemini adapter]
  Provider --> Ollama[Ollama adapter]
  State --> Result[Typed JSON handoffs and final report]
  Trace --> Result
  SkillLoader --> Installers[Claude / Codex / Cursor / OpenCode / Gemini / Copilot / more]
  Site[Static skill catalogue] --> Catalog[Generated from SKILL.md metadata]
  SkillLoader --> Catalog
```

## Main modules

- `models.py`: typed content parts, requests, responses, roles, and agent handoffs.
- `providers.py`: `Provider` protocol and OpenAI, Anthropic, Google Gemini, Ollama, and mock adapters.
- `modality.py`: extension/MIME detection and capability-aware conversion.
- `orchestrator.py`: role prompts, parallel execution, bounded retries, shared state, budgets, and traces.
- `skills.py`: skill discovery, frontmatter parsing, and skill metadata.
- `evaluations.py`: fixture-driven, offline pass/fail evaluation harness.
- `installers.py`: ownership-aware host installation and safe uninstall.
- `cli.py`: `list`, `run`, `team`, `eval`, `install`, and `uninstall` commands.
- `scripts/build_site_catalog.py`: generates the static website's searchable catalogue from canonical skill frontmatter and supports a drift-check mode.
- `site/`: dependency-free documentation and discovery website; GitHub Pages deployment is configured separately from the runtime.

## Provider contract

Every adapter implements:

```python
class Provider(Protocol):
    name: str
    supported_modalities: frozenset[Modality]
    def generate(self, request: LLMRequest) -> LLMResponse: ...
    def transcribe(self, part: ContentPart) -> str: ...
```

The actual provider request is normalized to `LLMRequest`: system instruction, user prompt, typed media parts, model, output limit, and temperature. Provider-specific JSON, authentication headers, endpoint paths, and response parsing remain inside adapters. API keys are read only when the adapter is created and are never copied into state or trace events.

## Modality routing

The router checks each part against the selected provider's declared capabilities:

- Text is universally supported.
- Image data is sent only to image-capable adapters; unsupported images require a caller-provided description or a provider switch.
- Audio is sent natively to Gemini. OpenAI, Anthropic, and Ollama can use an explicit transcript or an OpenAI transcription adapter when the operator explicitly passes `--transcribe-with-openai`; the presence of `OPENAI_API_KEY` alone never initiates a hosted transcription request. There is no silent audio omission.
- PDFs are sent natively to OpenAI Responses, Anthropic Messages, or Gemini. For Ollama or another provider without PDF input, the router extracts text using optional `pypdf`; scanned-only PDFs may require OCR outside this project.

A router error identifies the unsupported media and a practical next step. It never silently changes provider or strips an attachment.

## Multi-agent execution

The built-in roles are:

| Role | Responsibility |
|---|---|
| `founder` | Customer focus, prioritization, founder ownership, next action |
| `partner` | Skeptical review, assumptions, evidence gaps, downside cases |
| `engineer` | Feasibility, technical risk, implementation sequence, reliability |
| `designer` | User journey, comprehension, friction, accessibility |
| `growth` | Acquisition, activation, retention, referral, experiments |
| `finance` | Runway, unit economics, cash conversion, financing implications |

When the founder role is selected with other roles (as it is by default in `ycskills team`), non-founder specialists execute in parallel using a bounded thread pool. Each specialist receives the initial task, selected skill, its role charter, and a read-only snapshot of initial shared state. The founder then receives the validated specialist handoffs and synthesizes the next actions in a separately budgeted model call. This makes the coordination cost visible in the same call, token, and cost budget. If `founder` is not selected, requested specialists execute in parallel and are returned without a synthesis call.

Every role returns a JSON handoff with `summary`, `recommendations`, `risks`, `evidence_needed`, `next_actions`, and `confidence`. The orchestrator validates the shape before adding the handoff to run state. Agents do not receive tools and cannot execute each other's recommendations. Parallel specialists do not see sibling outputs while running; this avoids nondeterministic race-dependent context.

## Budgets, retries, and traces

- Default limits: 12 provider calls, 50,000 estimated tokens, 6 concurrent roles, and 1 retry after a failed attempt.
- Text input is estimated from character count; images, audio, and PDFs reserve modality-specific allowances (PDF allowances account for page count when `pypdf` is installed). Provider usage metadata replaces estimates when returned. Media estimates are conservative planning values, not exact vendor tokenization.
- A projected cost ceiling is enforced only when the operator supplies both input and output rates. The estimate reserves the configured output limit and a conservative input estimate; it is not a provider-side hard billing limit because actual tokenization, hidden system overhead, media tokenization, and provider accounting may differ. Independent OpenAI transcription requests have separate audio pricing and are not included in the primary model token/cost ledger. No vendor prices are hardcoded because pricing changes and contract rates differ.
- Retries are bounded and apply to transient provider errors or malformed handoff JSON. Invalid JSON gets one explicit repair attempt; it is not silently accepted as a free-form answer.
- Every run receives a unique ID, a `state.json`, and an append-only `trace.jsonl` under `.ycskills/runs/` unless another run directory is configured.
- Trace events include role, skill, model/provider, event type, timestamps, attempts, estimated/actual token counts, budget decisions, status, safe error class, and content hashes. Raw prompts, raw responses, media bytes, auth headers, and secrets are excluded.
- Run files are owner-only where POSIX permissions are available. Operators should still treat founder outputs as confidential business data.

## Installers and ownership

Installers copy skill folders only. They do not alter host configuration, install hooks, edit shell startup files, add MCP servers, or start background processes. Each destination contains an ownership manifest with file-level digests. Installation refuses unowned collisions and refuses to overwrite a folder whose installed files were edited or extended. Uninstall removes only unchanged files listed in the manifest, preserves modified content and added user files, and removes empty directories only.

Host paths are documented in `docs/INSTALLATION.md`. A host may support different global and project directories across versions; verify the generated path in the output before relying on automatic discovery.

## Security boundaries

The agent runtime has no tool-calling, shell, browser, database, or general-purpose filesystem interface. It reads only CLI-supplied media files and this repository's skill text. The provider adapters send content only to the selected model provider. The CLI never prints API keys. The trace design records complete execution metadata while excluding raw content by default.

Human review remains mandatory for hiring decisions, investment decisions, legal/tax matters, cap-table changes, application submission, and any outbound communication. This project is a decision-support system, not an autonomous company operator.

## Evaluation strategy and limitations

`evals/scenarios.jsonl` contains three fixture scenarios per skill. `ycskills eval` routes each scenario through the real skill loader, orchestrator, mock provider, handoff parser, and rubric matcher. This proves that every skill has a callable path and that the evaluation contract is executable offline. It does not measure live model judgment or factual accuracy. Live evaluations should use anonymized cases, human grading, repeated trials, and tracked regressions before making quality claims.

## Expanded skill catalogue and website

The canonical catalogue is `skills/*/SKILL.md`. Skill frontmatter stores inputs, outputs, category, applicable roles, and stage tags under the Agent Skills `metadata` mapping. `ycskills list --json` exposes those fields to local tools. The website's `site/data/skills.json` is generated from the same files by `scripts/build_site_catalog.py`; CI runs the generator in check mode so the site does not drift from the source.

The installer includes destination profiles for Claude Code, Codex CLI, Cursor, OpenCode, Gemini CLI, GitHub Copilot, Windsurf, Cline, Roo Code, Goose, Kiro, Antigravity, Continue, Trae, and a generic Agent Skills directory. A profile is a path mapping, not proof that every host version has been live-certified. Host maintainers may change their discovery paths; users should verify them before installing globally.

## Scope boundaries

This is a local workflow runtime, not a multi-tenant hosted service, long-lived chat platform, autonomous browser, or enterprise permission manager. It does not execute arbitrary tools, call customers, send emails, submit applications, or mutate company systems. The skills may help prepare inputs for a professional; they are not legal, tax, securities, employment, accounting, privacy, or security advice.
