# Installation and host support

The installer copies each canonical `skills/<name>/SKILL.md` directory into a selected skill directory. A local ownership manifest records the files this project created. Existing unowned folders are never overwritten. Reinstall refuses to replace edited skills, and uninstall removes only unchanged files the installer still owns; personal additions and edits are preserved.

## Destination profiles

These are installer destination profiles, not claims that every host release has been live-certified by this project. Verify the path against your host's current documentation before installing globally. For hosts that follow the Agent Skills directory convention, the generic profile is available.

| Profile | Project scope | User scope |
|---|---|---|
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Codex CLI | `.agents/skills/` | `~/.agents/skills/` |
| Cursor | `.cursor/skills/` | `~/.cursor/skills/` |
| OpenCode | `.opencode/skills/` | `~/.config/opencode/skills/` |
| Gemini CLI | `.gemini/skills/` | `~/.gemini/skills/` |
| GitHub Copilot | `.github/skills/` | `~/.copilot/skills/` |
| Windsurf | `.windsurf/skills/` | `~/.windsurf/skills/` |
| Cline | `.cline/skills/` | `~/.cline/skills/` |
| Roo Code | `.roo/skills/` | `~/.roo/skills/` |
| Goose | `.goose/skills/` | `~/.goose/skills/` |
| Kiro | `.kiro/skills/` | `~/.kiro/skills/` |
| Antigravity | `.agent/skills/` | `~/.gemini/antigravity/skills/` |
| Continue | `.continue/skills/` | `~/.continue/skills/` |
| Trae | `.trae/skills/` | `~/.trae/skills/` |
| Generic Agent Skills | `.agents/skills/` | `~/.agents/skills/` |

## Install and uninstall

From the repository root:

```bash
python -m pip install -e .
ycskills install --host claude --scope project --target .
```

Replace `claude` with one of the profiles above. Use `--scope user` to install into the configured user-home path. `--target` is the project root and is ignored for user scope.

Uninstall only the files that remain unchanged and match the local ownership manifest:

```bash
ycskills uninstall --host claude --scope project --target .
```

If the manifest is missing, malformed, mismatched, or an installed file was edited, uninstall stops or preserves the changed content instead of guessing ownership.

## Run a workflow

```bash
ycskills list
ycskills run --skill customer-discovery --provider ollama \
  --task "Help me plan interviews with the buyers who feel this problem most."
```

Use `ycskills team` to run the selected set of specialist roles and founder synthesis. The orchestrator is optional: any compatible agent can read an individual skill folder directly.

## Provider configuration

Set only the credential needed by the selected adapter: `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, or `GOOGLE_API_KEY` (`GEMINI_API_KEY` is also accepted). Ollama uses a local endpoint. Override model IDs with `YC_SKILLS_OPENAI_MODEL`, `YC_SKILLS_ANTHROPIC_MODEL`, `YC_SKILLS_GOOGLE_MODEL`, or `YC_SKILLS_OLLAMA_MODEL`; change the local server with `YC_SKILLS_OLLAMA_URL`. Model aliases and availability change; check the current provider catalogue before using an override in production.

Audio transcription through OpenAI is never activated merely because an API key exists. Use `--transcribe-with-openai` only when you explicitly approve sending the selected audio file to OpenAI for transcription.

## Multimodal inputs

Use `--file` once per image, audio, or PDF attachment. The modality router checks the selected provider's declared capabilities. Unsupported image inputs require an explicit description or a different provider. Gemini accepts native audio; other providers can use a supplied transcript or the explicit OpenAI transcription fallback. PDF text extraction for providers without native PDF support uses the optional `pypdf` extra. Scanned PDFs without extractable text fail with a clear message; OCR is not silently invoked. Media files are size-checked before upload.

## Website preview and publication

```bash
python scripts/build_site_catalog.py
python -m http.server 8000 --directory site
```

Open `http://localhost:8000`. The catalogue is generated from canonical skill metadata and checked in CI. GitHub Pages publication is configured in `.github/workflows/pages.yml`; set **Settings → Pages → Build and deployment → GitHub Actions** to enable it.
