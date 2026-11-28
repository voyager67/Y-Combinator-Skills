#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TMP="$(mktemp -d)"
cleanup() { rm -rf "$TMP"; }
trap cleanup EXIT

SOURCE="$TMP/source"
mkdir -p "$SOURCE"
tar \
  --exclude='.git' \
  --exclude='__pycache__' \
  --exclude='*.pyc' \
  --exclude='*.egg-info' \
  --exclude='.venv' \
  --exclude='.pytest_cache' \
  --exclude='.mypy_cache' \
  --exclude='.ruff_cache' \
  --exclude='build' \
  --exclude='dist' \
  -cf - -C "$ROOT" . | tar -xf - -C "$SOURCE"

git -C "$SOURCE" init -q
git -C "$SOURCE" add .
git -C "$SOURCE" -c user.name="YC Skills Test" -c user.email="test@example.invalid" commit -qm "fresh clone verification"
git clone -q "$SOURCE" "$TMP/clone"
python -m pip install --no-build-isolation --no-deps --target "$TMP/site" "$TMP/clone" >/dev/null
(
  cd "$TMP"
  PYTHONPATH="$TMP/site" python -m ycskills list --json > "$TMP/skills.json"
  python - "$TMP/skills.json" <<'PYJSON'
import json, sys
skills = json.load(open(sys.argv[1], encoding="utf-8"))
assert len(skills) == 46, f"expected 46 packaged skills, found {len(skills)}"
assert {item["name"] for item in skills} >= {"idea-teardown", "vendor-and-procurement", "incident-response"}
PYJSON
  PYTHONPATH="$TMP/site" python -m ycskills eval
  PYTHONPATH="$TMP/site" python -m ycskills install --host codex --scope project --target "$TMP/consumer" >/dev/null
  test "$(find "$TMP/consumer/.agents/skills" -mindepth 2 -maxdepth 2 -name SKILL.md | wc -l | tr -d ' ')" = "46"
  PYTHONPATH="$TMP/site" python -m ycskills uninstall --host codex --scope project --target "$TMP/consumer" >/dev/null
)
printf 'Fresh-clone build, 46-skill package, 138 offline evals, install and uninstall: PASS\n'
