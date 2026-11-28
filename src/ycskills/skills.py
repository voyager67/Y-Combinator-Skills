"""Skill discovery and the small frontmatter subset used by this repository."""

from __future__ import annotations

import os
import re
import sysconfig
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Skill:
    name: str
    description: str
    inputs: str
    outputs: str
    category: str
    roles: str
    stage: str
    path: Path
    instructions: str


def default_skills_dir() -> Path:
    configured = os.getenv("YC_SKILLS_DIR")
    candidates = [Path(configured)] if configured else []
    candidates.extend([
        Path.cwd() / "skills",
        Path(__file__).resolve().parents[2] / "skills",
        Path(__file__).resolve().parents[1] / "share" / "yc-startup-skills" / "skills",
        Path(sysconfig.get_path("data")) / "share" / "yc-startup-skills" / "skills",
    ])
    for candidate in candidates:
        if candidate.is_dir():
            return candidate.resolve()
    raise FileNotFoundError("Skills directory not found. Set YC_SKILLS_DIR or run from the repository root.")


def parse_skill(path: Path) -> Skill:
    content = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\s*\n(.*?)\n---\s*\n(.*)\Z", content, flags=re.DOTALL)
    if not match:
        raise ValueError(f"{path}: missing YAML frontmatter at the start of the file.")
    frontmatter, instructions = match.groups()
    values: dict[str, str] = {}
    in_metadata = False
    for line in frontmatter.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line == "metadata:":
            in_metadata = True
            continue
        if line.startswith("  ") and in_metadata:
            key, separator, value = line.strip().partition(":")
            if separator:
                values[key] = _unquote(value.strip())
            continue
        in_metadata = False
        key, separator, value = line.partition(":")
        if separator:
            values[key.strip()] = _unquote(value.strip())
    name = values.get("name", "")
    description = values.get("description", "")
    if not name or not description:
        raise ValueError(f"{path}: frontmatter must define name and description.")
    return Skill(
        name=name,
        description=description,
        inputs=values.get("inputs", ""),
        outputs=values.get("outputs", ""),
        category=values.get("category", "General"),
        roles=values.get("roles", "founder"),
        stage=values.get("stage", "any"),
        path=path,
        instructions=instructions.strip(),
    )


def list_skills(skills_dir: Path | None = None) -> list[Skill]:
    root = skills_dir or default_skills_dir()
    skills: list[Skill] = []
    for path in sorted(root.glob("*/SKILL.md")):
        skills.append(parse_skill(path))
    return skills


def load_skill(name: str, skills_dir: Path | None = None) -> Skill:
    for skill in list_skills(skills_dir):
        if skill.name == name:
            return skill
    available = ", ".join(skill.name for skill in list_skills(skills_dir))
    raise KeyError(f"Unknown skill '{name}'. Available skills: {available}")


def _unquote(value: str) -> str:
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
        return value[1:-1]
    return value
