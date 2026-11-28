#!/usr/bin/env python3
"""Validate repository skills against the Agent Skills frontmatter/body contract."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
REQUIRED_HEADINGS = (
    "when to use",
    "step-by-step process",
    "forcing questions",
    "output template",
    "failure modes",
    "worked example",
)


def parse_frontmatter(text: str) -> dict[str, str]:
    match = re.match(r"\A---\s*\n(.*?)\n---\s*\n", text, flags=re.DOTALL)
    if not match:
        raise ValueError("missing YAML frontmatter")
    values: dict[str, str] = {}
    metadata = False
    for line in match.group(1).splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line == "metadata:":
            metadata = True
            continue
        if line.startswith("  ") and metadata:
            key, sep, value = line.strip().partition(":")
            if sep:
                values[f"metadata.{key}"] = _strip_quotes(value.strip())
            continue
        metadata = False
        key, sep, value = line.partition(":")
        if sep:
            values[key.strip()] = _strip_quotes(value.strip())
    return values


def _strip_quotes(value: str) -> str:
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
        return value[1:-1]
    return value


def lint_file(path: Path) -> list[str]:
    issues: list[str] = []
    text = path.read_text(encoding="utf-8")
    folder = path.parent.name
    if len(text.splitlines()) > 500:
        issues.append("exceeds 500 lines; split reusable reference material into separate files")
    try:
        meta = parse_frontmatter(text)
    except ValueError as exc:
        return [str(exc)]
    if meta.get("name") != folder:
        issues.append(f"frontmatter name must match skill folder ({folder})")
    description = meta.get("description", "")
    if not description:
        issues.append("description is required")
    elif len(description) > 1024:
        issues.append(f"description is {len(description)} characters; maximum is 1024")
    if meta.get("license") != "MIT":
        issues.append("license must be declared as MIT")
    for key in ("metadata.inputs", "metadata.outputs", "metadata.category", "metadata.roles", "metadata.stage"):
        if not meta.get(key):
            issues.append(f"{key} must be present")
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", folder) or len(folder) > 64:
        issues.append("skill folder name must follow the Agent Skills name convention")
    body = text.split("---", 2)[-1].casefold()
    for heading in REQUIRED_HEADINGS:
        if f"## {heading}" not in body:
            issues.append(f"missing required section: {heading}")
    if not re.search(r"## step-by-step process\s*\n\s*1\.", body):
        issues.append("step-by-step process must be a numbered sequence")
    if "```" not in body:
        issues.append("output template must include a fenced template")
    if "illustrative example" not in body or "worked example" not in body:
        issues.append("worked example must be clearly labeled and concrete")
    if "trigger phrases:" not in description.casefold():
        issues.append("description must include trigger phrases for discovery")
    if any(marker in text.casefold() for marker in ("todo", "tbd", "coming soon", "placeholder text")):
        issues.append("contains a placeholder or TODO marker")
    return issues


def main() -> int:
    if not SKILLS.is_dir():
        print(f"Missing skills directory: {SKILLS}", file=sys.stderr)
        return 1
    files = sorted(SKILLS.glob("*/SKILL.md"))
    if not files:
        print("No skills found", file=sys.stderr)
        return 1
    failures = 0
    names: set[str] = set()
    for path in files:
        if path.parent.name in names:
            print(f"FAIL {path}: duplicate skill folder")
            failures += 1
            continue
        names.add(path.parent.name)
        issues = lint_file(path)
        if issues:
            failures += 1
            for issue in issues:
                print(f"FAIL {path.relative_to(ROOT)}: {issue}")
        else:
            print(f"PASS {path.relative_to(ROOT)}")
    if failures:
        print(f"Skill lint: {len(files) - failures}/{len(files)} passed; {failures} file(s) failed")
        return 1
    print(f"Skill lint: {len(files)}/{len(files)} passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
