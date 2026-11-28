"""Command-line entry point for startup skills and the multi-agent runtime."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Sequence

from .evaluations import run_evaluations
from .installers import InstallError, install_skills, uninstall_skills
from .modality import load_media
from .orchestrator import Orchestrator
from .providers import OpenAIProvider, ProviderError, create_provider
from .skills import list_skills, load_skill


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="ycskills", description="A portable startup team for any capable AI agent.")
    parser.add_argument("--version", action="version", version="yc-startup-skills 0.1.0")
    sub = parser.add_subparsers(dest="command", required=True)

    listing = sub.add_parser("list", help="List the available startup and company skills.")
    listing.add_argument("--json", action="store_true", help="Print machine-readable JSON.")

    for command in ("run", "team"):
        run = sub.add_parser(command, help="Run one founder skill or a multi-agent startup team.")
        run.add_argument("--skill", required=True, help="Skill name, for example idea-teardown.")
        run.add_argument("--task", required=True, help="The founder question or task.")
        run.add_argument("--provider", choices=["openai", "anthropic", "google", "ollama"], default="ollama")
        run.add_argument("--model", help="Provider model override.")
        run.add_argument("--file", action="append", default=[], metavar="PATH", help="Attach image, audio, or PDF (repeatable).")
        run.add_argument("--image-description", help="Text fallback for image files with text-only models.")
        run.add_argument("--role", action="append", choices=["founder", "partner", "engineer", "designer", "growth", "finance"], help="Specialist role; repeat to choose multiple.")
        run.add_argument("--run-dir", type=Path, default=Path(".ycskills/runs"))
        run.add_argument("--max-calls", type=int, default=12)
        run.add_argument("--max-tokens", type=int, default=50_000)
        run.add_argument("--transcribe-with-openai", action="store_true", help="Explicitly use OpenAI transcription when the selected model lacks audio input.")
        run.add_argument("--max-cost-usd", type=float)
        run.add_argument("--input-price-per-million", type=float)
        run.add_argument("--output-price-per-million", type=float)

    evaluation = sub.add_parser("eval", help="Run the offline mock-provider contract evaluation suite.")
    evaluation.add_argument("--file", type=Path)

    for command in ("install", "uninstall"):
        installer = sub.add_parser(command, help=f"{command.capitalize()} skills for a coding-agent host.")
        installer.add_argument("--host", choices=["claude", "codex", "cursor", "opencode", "gemini", "copilot", "windsurf", "cline", "roo", "goose", "kiro", "antigravity", "continue", "trae", "generic"], required=True)
        installer.add_argument("--scope", choices=["project", "user"], default="project")
        installer.add_argument("--target", type=Path, default=Path.cwd(), help="Project root (ignored for user scope).")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        if args.command == "list":
            skills = list_skills()
            if args.json:
                print(json.dumps([{"name": item.name, "description": item.description, "category": item.category, "roles": item.roles.split(","), "stage": item.stage.split(",")} for item in skills], indent=2))
            else:
                print(f"{ 'SKILL':30} { 'CATEGORY':24} DESCRIPTION")
                print("-" * 92)
                for item in skills:
                    print(f"{item.name:30} {item.category[:24]:24} {item.description.split(' Trigger phrases:')[0]}")
            return 0

        if args.command == "eval":
            passed, failures = run_evaluations(args.file)
            total = passed + len(failures)
            print(f"Offline evals: {passed}/{total} passed")
            for failure in failures:
                print(f"FAIL {failure}", file=sys.stderr)
            return 0 if not failures else 1

        if args.command in {"install", "uninstall"}:
            operation = install_skills if args.command == "install" else uninstall_skills
            destination, names = operation(host=args.host, scope=args.scope, target=args.target)
            verb = "Installed" if args.command == "install" else "Removed"
            print(f"{verb} {len(names)} skill(s) at {destination}")
            for name in names:
                print(f"- {name}")
            return 0

        skill = load_skill(args.skill)
        provider = create_provider(args.provider, model=args.model)
        parts = tuple(load_media(Path(file_path), description=args.image_description) for file_path in args.file)
        transcriber = None
        if args.transcribe_with_openai:
            transcriber = OpenAIProvider()
        roles = args.role or (["founder", "partner", "engineer", "designer", "growth", "finance"] if args.command == "team" else ["founder"])
        runner = Orchestrator(
            provider,
            max_calls=args.max_calls,
            max_tokens=args.max_tokens,
            max_cost_usd=args.max_cost_usd,
            input_price_per_million=args.input_price_per_million,
            output_price_per_million=args.output_price_per_million,
            run_dir=args.run_dir,
            transcriber=transcriber,
        )
        state = runner.run(skill, args.task, roles=roles, parts=parts)
        print(json.dumps(state.to_dict(), indent=2, ensure_ascii=False))
        print(f"\nTrace and run state: {args.run_dir / state.run_id}", file=sys.stderr)
        return 0
    except (FileNotFoundError, ValueError, KeyError, ProviderError, InstallError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
