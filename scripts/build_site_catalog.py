#!/usr/bin/env python3
"""Build the website's searchable skill catalogue from canonical SKILL.md files."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
OUTPUT = ROOT / "site" / "data" / "skills.json"


def _unquote(value: str) -> str:
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
        return value[1:-1]
    return value


def parse(path: Path) -> dict[str, object]:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\s*\n(.*?)\n---\s*\n(.*)\Z", text, re.S)
    if not match:
        raise ValueError(f"{path.relative_to(ROOT)}: invalid frontmatter")
    frontmatter, body = match.groups()
    fields: dict[str, str] = {}
    in_metadata = False
    for line in frontmatter.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line == "metadata:":
            in_metadata = True
            continue
        if line.startswith("  ") and in_metadata:
            key, sep, value = line.strip().partition(":")
            if sep:
                fields[key] = _unquote(value.strip())
            continue
        in_metadata = False
        key, sep, value = line.partition(":")
        if sep:
            fields[key.strip()] = _unquote(value.strip())
    name = fields.get("name", "")
    if not name or name != path.parent.name:
        raise ValueError(f"{path.relative_to(ROOT)}: name must match its directory")
    return {
        "name": name,
        "description": fields.get("description", ""),
        "category": fields.get("category", "General"),
        "roles": [part.strip() for part in fields.get("roles", "founder").split(",") if part.strip()],
        "stage": [part.strip() for part in fields.get("stage", "any").split(",") if part.strip()],
        "inputs": fields.get("inputs", ""),
        "outputs": fields.get("outputs", ""),
        "sections": [
            heading.strip().lower()
            for heading in re.findall(r"^##\s+(.+)$", body, re.M)
        ],
    }


def build() -> str:
    entries = [parse(path) for path in sorted(SKILLS.glob("*/SKILL.md"))]
    if not entries:
        raise RuntimeError("No skill files found")
    payload = {
        "project": "Y Combinator Skills",
        "generated_from": "skills/*/SKILL.md",
        "count": len(entries),
        "skills": entries,
    }
    return json.dumps(payload, ensure_ascii=False, indent=2) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail when the generated catalog is stale")
    args = parser.parse_args()
    expected = build()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    if args.check:
        actual = OUTPUT.read_text(encoding="utf-8") if OUTPUT.exists() else ""
        if actual != expected:
            print(f"Stale website catalogue: run {Path(__file__).name}")
            return 1
        print(f"Website catalogue: {json.loads(actual)['count']} skills; up to date")
        return 0
    OUTPUT.write_text(expected, encoding="utf-8")
    print(f"Generated {OUTPUT.relative_to(ROOT)} with {json.loads(expected)['count']} skills")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
