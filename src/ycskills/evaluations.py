"""Offline contract evaluation runner; no provider keys or network calls are used."""

from __future__ import annotations

import json
from pathlib import Path

from .orchestrator import Orchestrator
from .providers import MockProvider
from .skills import load_skill


def default_eval_file() -> Path:
    candidates = [
        Path(__file__).resolve().parents[2] / "evals" / "scenarios.jsonl",
        Path(__file__).resolve().parents[1] / "share" / "yc-startup-skills" / "evals" / "scenarios.jsonl",
        Path(__import__("sysconfig").get_path("data")) / "share" / "yc-startup-skills" / "evals" / "scenarios.jsonl",
    ]
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    return candidates[0]


def run_evaluations(eval_file: Path | None = None) -> tuple[int, list[str]]:
    source = eval_file or default_eval_file()
    scenarios = [
        json.loads(line)
        for line in source.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    ]
    failures: list[str] = []
    passed = 0
    for index, scenario in enumerate(scenarios, start=1):
        label = f"{scenario.get('skill', '?')} / {scenario.get('id', index)}"
        try:
            skill = load_skill(str(scenario["skill"]))
            response = json.dumps(scenario["fixture"], ensure_ascii=False)
            provider = MockProvider([response])
            orchestrator = Orchestrator(provider, max_calls=1, max_tokens=10_000, max_retries=0)
            state = orchestrator.run(skill, str(scenario["task"]), roles=["founder"])
            if len(provider.calls) != 1 or skill.name not in provider.calls[0].system_prompt:
                raise AssertionError("skill instructions were not passed to the provider")
            for phrase in scenario.get("rubric", {}).get("skill_requirements", []):
                if str(phrase).casefold() not in skill.instructions.casefold():
                    raise AssertionError(f"skill instructions missing required concept: {phrase}")
            handoff = state.handoffs[0]
            actual = "\n".join([
                handoff.summary,
                *handoff.recommendations,
                *handoff.risks,
                *handoff.evidence_needed,
                *handoff.next_actions,
            ]).casefold()
            required = [str(item).casefold() for item in scenario.get("rubric", {}).get("required", [])]
            forbidden = [str(item).casefold() for item in scenario.get("rubric", {}).get("forbidden", [])]
            missing = [item for item in required if item not in actual]
            present_forbidden = [item for item in forbidden if item in actual]
            if handoff.status not in {"complete", "needs-input"} or missing or present_forbidden:
                raise AssertionError(
                    f"status={handoff.status}; missing={missing}; forbidden={present_forbidden}"
                )
            passed += 1
        except Exception as exc:  # report each scenario and keep evaluating the suite
            failures.append(f"{label}: {type(exc).__name__}: {exc}")
    return passed, failures
