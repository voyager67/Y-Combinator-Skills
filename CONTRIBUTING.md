# Contributing

Contributions should make a founder's next decision clearer, faster, and more
verifiable. Prefer a small, complete workflow over a large collection of vague
prompts.

## Development setup

```bash
python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
python -m unittest discover -s tests -v
python scripts/lint_skills.py
ycskills eval
```

## Adding or changing a skill

- Add one directory under `skills/` whose name exactly matches its `name`.
- Keep the Agent Skills frontmatter compatible: `name`, `description`, and
  optional fields under `metadata` for inputs and outputs.
- Include trigger phrases, when to use / not use, a numbered process, forcing
  questions, an explicit output template, failure modes, and a worked example.
- Keep the worked example synthetic and label illustrative figures clearly.
- Add at least three offline evaluation scenarios with a pass/fail rubric in
  `evals/scenarios.jsonl`.
- Run the skill linter and offline eval suite.

## Runtime and adapter changes

- Preserve the provider interface and modality fallback contract.
- Add adapter tests with mocked HTTP responses; tests must not call paid APIs.
- Never log authorization headers, environment variable values, raw request
  bodies, or unredacted provider responses.
- Keep tools and file access least-privilege. The current runtime intentionally
  has no tool-execution surface.
- Update `ARCHITECTURE.md` and `SECURITY.md` when trust boundaries change.

## Pull requests

Explain the founder problem, the behavioral change, failure modes, and how you
verified it. Do not include credentials, private business data, or generated
run directories. A maintainer may ask for a focused example or an additional
negative test before merging.

## Licensing

Only contribute material you wrote or are authorized to distribute. Link to
YC and third-party material instead of copying their essays, transcripts,
code, or skill files. Retain required attribution and license notices for any
new third-party dependency or asset.
