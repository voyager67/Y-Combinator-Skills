"""Collision-safe installers with content-level ownership tracking."""

from __future__ import annotations

import hashlib
import json
import shutil
import uuid
from contextlib import suppress
from pathlib import Path, PurePosixPath
from typing import Any

from .skills import default_skills_dir, list_skills

HOST_PATHS: dict[str, dict[str, str]] = {
    "claude": {"project": ".claude/skills", "user": ".claude/skills"},
    "codex": {"project": ".agents/skills", "user": ".agents/skills"},
    "cursor": {"project": ".cursor/skills", "user": ".cursor/skills"},
    "opencode": {"project": ".opencode/skills", "user": ".config/opencode/skills"},
    "gemini": {"project": ".gemini/skills", "user": ".gemini/skills"},
    "copilot": {"project": ".github/skills", "user": ".copilot/skills"},
    "windsurf": {"project": ".windsurf/skills", "user": ".windsurf/skills"},
    "cline": {"project": ".cline/skills", "user": ".cline/skills"},
    "roo": {"project": ".roo/skills", "user": ".roo/skills"},
    "goose": {"project": ".goose/skills", "user": ".goose/skills"},
    "kiro": {"project": ".kiro/skills", "user": ".kiro/skills"},
    "antigravity": {"project": ".agent/skills", "user": ".gemini/antigravity/skills"},
    "continue": {"project": ".continue/skills", "user": ".continue/skills"},
    "trae": {"project": ".trae/skills", "user": ".trae/skills"},
    "generic": {"project": ".agents/skills", "user": ".agents/skills"},
}
MANIFEST_NAME = ".ycskills-owned.json"
MANIFEST_FORMAT = 2


class InstallError(RuntimeError):
    """Raised when an install would overwrite or delete content it does not own."""


def skills_destination(host: str, scope: str, target: Path | None = None) -> Path:
    host = host.strip().lower()
    scope = scope.strip().lower()
    if host not in HOST_PATHS:
        raise ValueError(f"Unsupported host '{host}'. Choose: {', '.join(HOST_PATHS)}.")
    if scope not in {"project", "user"}:
        raise ValueError("Scope must be 'project' or 'user'.")
    base = (target or Path.cwd()).expanduser().resolve() if scope == "project" else Path.home()
    return (base / HOST_PATHS[host][scope]).resolve()


def install_skills(
    *, host: str, scope: str, target: Path | None = None, source: Path | None = None
) -> tuple[Path, list[str]]:
    host = host.strip().lower()
    scope = scope.strip().lower()
    source_root = (source or default_skills_dir()).resolve()
    skills = list_skills(source_root)
    if not skills:
        raise InstallError(f"No skills found in {source_root}.")
    inventories = {skill.name: _inventory(source_root / skill.name) for skill in skills}
    if any(not files for files in inventories.values()):
        raise InstallError("Every skill must contain at least one regular file.")

    destination = skills_destination(host, scope, target)
    destination.mkdir(parents=True, exist_ok=True)
    manifest_path = destination / MANIFEST_NAME
    if manifest_path.is_symlink():
        raise InstallError(f"Refusing to follow a symlink ownership manifest: {manifest_path}")
    old_owned = _read_manifest(manifest_path, host=host, scope=scope) if manifest_path.exists() else {}
    names = [skill.name for skill in skills]

    collisions = [name for name in names if (destination / name).exists() and name not in old_owned]
    if collisions:
        raise InstallError("Refusing to overwrite unowned skill folders: " + ", ".join(collisions))
    invalid_owned = [name for name in old_owned if not _safe_skill_name(name)]
    if invalid_owned:
        raise InstallError("Ownership manifest contains unsafe paths; refusing to continue.")

    # An installed folder remains ours only while every file still matches its
    # recorded digest. Extra files and human edits are preserved, not replaced.
    for name in names:
        existing = destination / name
        if existing.exists():
            if not existing.is_dir() or existing.is_symlink():
                raise InstallError(f"Refusing to replace an unsafe owned path: {existing}")
            if name not in old_owned or _inventory(existing) != old_owned[name]:
                raise InstallError(f"Owned skill '{name}' has user changes; refusing to overwrite it.")

    staging = destination / f".ycskills-staging-{uuid.uuid4().hex[:8]}"
    staging.mkdir(mode=0o700)
    backup_root = staging / ".backups"
    moved_backups: list[str] = []
    installed_names: list[str] = []
    manifest_committed = False
    try:
        for name in names:
            shutil.copytree(source_root / name, staging / name)
        staged_manifest = {
            "format": MANIFEST_FORMAT,
            "host": host,
            "scope": scope,
            "skills": inventories,
        }
        staged_manifest_path = staging / MANIFEST_NAME
        staged_manifest_path.write_text(json.dumps(staged_manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        _secure_file(staged_manifest_path)

        backup_root.mkdir(mode=0o700)
        for name in names:
            final_path = destination / name
            if final_path.exists():
                (backup_root / name).parent.mkdir(mode=0o700, parents=True, exist_ok=True)
                final_path.replace(backup_root / name)
                moved_backups.append(name)
            (staging / name).replace(final_path)
            installed_names.append(name)
        staged_manifest_path.replace(manifest_path)
        manifest_committed = True
    except Exception:
        if not manifest_committed:
            for name in reversed(installed_names):
                shutil.rmtree(destination / name, ignore_errors=True)
            for name in reversed(moved_backups):
                backup = backup_root / name
                if backup.exists():
                    backup.replace(destination / name)
        raise
    finally:
        shutil.rmtree(staging, ignore_errors=True)

    with suppress(OSError):
        manifest_path.chmod(0o600)
    return destination, names


def uninstall_skills(*, host: str, scope: str, target: Path | None = None) -> tuple[Path, list[str]]:
    host = host.strip().lower()
    scope = scope.strip().lower()
    destination = skills_destination(host, scope, target)
    manifest_path = destination / MANIFEST_NAME
    if manifest_path.is_symlink() or not manifest_path.is_file():
        raise InstallError(f"Ownership manifest not found or unsafe at {manifest_path}; nothing was removed.")
    owned = _read_manifest(manifest_path, host=host, scope=scope)

    # Validate every target before mutating anything. A symlink or special file
    # is never followed or removed, even if it sits inside an owned directory.
    for name in owned:
        path = destination / name
        if not path.exists():
            continue
        if not path.is_dir() or path.is_symlink():
            raise InstallError(f"Owned path is not a safe directory: {path}; nothing was removed.")
        for item in path.rglob("*"):
            if item.is_symlink() or (not item.is_dir() and not item.is_file()):
                raise InstallError(f"Unsafe entry found in owned skill folder: {item}; nothing was removed.")

    removed: list[str] = []
    for name, expected_files in owned.items():
        folder = destination / name
        if not folder.exists():
            continue
        removed_from_skill = False
        for relative, expected_digest in expected_files.items():
            file_path = folder.joinpath(*PurePosixPath(relative).parts)
            if file_path.is_file() and not file_path.is_symlink() and _sha256(file_path) == expected_digest:
                file_path.unlink()
                removed_from_skill = True
        # Remove only empty directories; user-created content remains in place.
        directories = sorted((item for item in folder.rglob("*") if item.is_dir()), key=lambda item: len(item.parts), reverse=True)
        for directory in directories:
            with suppress(OSError):
                directory.rmdir()
        with suppress(OSError):
            folder.rmdir()
        if removed_from_skill:
            removed.append(name)

    manifest_path.unlink()
    with suppress(OSError):
        destination.rmdir()
    return destination, removed


def _read_manifest(path: Path, *, host: str, scope: str) -> dict[str, dict[str, str]]:
    try:
        manifest: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
        skills = manifest.get("skills")
        if manifest.get("format") != MANIFEST_FORMAT or not isinstance(skills, dict):
            raise ValueError("invalid manifest shape")
        if manifest.get("host") != host or manifest.get("scope") != scope:
            raise InstallError("Ownership manifest belongs to a different host/scope; nothing was changed.")
        parsed: dict[str, dict[str, str]] = {}
        for raw_name, raw_inventory in skills.items():
            name = str(raw_name)
            if not _safe_skill_name(name) or not isinstance(raw_inventory, dict) or not raw_inventory:
                raise ValueError("unsafe skill ownership entry")
            files: dict[str, str] = {}
            for raw_path, raw_digest in raw_inventory.items():
                raw_relative = str(raw_path)
                relative = PurePosixPath(raw_relative)
                digest = str(raw_digest)
                if (
                    not relative.parts
                    or relative.is_absolute()
                    or "\\" in raw_relative
                    or ":" in raw_relative
                    or any(part in {"", ".", ".."} for part in relative.parts)
                ):
                    raise ValueError("unsafe owned file path")
                if len(digest) != 64 or any(char not in "0123456789abcdef" for char in digest):
                    raise ValueError("invalid file digest")
                files[relative.as_posix()] = digest
            parsed[name] = files
        return parsed
    except InstallError:
        raise
    except (OSError, ValueError, TypeError, json.JSONDecodeError):
        raise InstallError(f"Malformed ownership manifest at {path}; nothing was changed.") from None


def _inventory(directory: Path) -> dict[str, str]:
    if not directory.is_dir() or directory.is_symlink():
        raise InstallError(f"Skill source is not a regular directory: {directory}")
    result: dict[str, str] = {}
    for path in sorted(directory.rglob("*")):
        if path.is_symlink() or (not path.is_dir() and not path.is_file()):
            raise InstallError(f"Skill contains a symlink or special file: {path}")
        if path.is_file():
            result[path.relative_to(directory).as_posix()] = _sha256(path)
    return result


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _secure_file(path: Path) -> None:
    with suppress(OSError):
        path.chmod(0o600)


def _safe_skill_name(name: str) -> bool:
    return bool(name) and name not in {".", ".."} and all(char.isalnum() or char in "-_" for char in name)
