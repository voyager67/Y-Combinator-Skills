from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from ycskills.installers import InstallError, install_skills, uninstall_skills

ROOT = Path(__file__).resolve().parents[1]


class InstallerTests(unittest.TestCase):
    def test_install_and_uninstall_only_owned_skills(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            destination, names = install_skills(host="codex", scope="project", target=project, source=ROOT / "skills")
            self.assertIn("idea-teardown", names)
            self.assertTrue((destination / "idea-teardown" / "SKILL.md").is_file())
            (destination / "personal-skill").mkdir()
            (destination / "personal-skill" / "SKILL.md").write_text("user-owned", encoding="utf-8")
            removed_destination, removed = uninstall_skills(host="codex", scope="project", target=project)
            self.assertEqual(removed_destination, destination)
            self.assertEqual(set(removed), set(names))
            self.assertTrue((destination / "personal-skill" / "SKILL.md").exists())

    def test_install_refuses_to_overwrite_unowned_folder(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            conflict = project / ".cursor" / "skills" / "idea-teardown"
            conflict.mkdir(parents=True)
            (conflict / "SKILL.md").write_text("do not overwrite", encoding="utf-8")
            with self.assertRaises(InstallError):
                install_skills(host="cursor", scope="project", target=project, source=ROOT / "skills")
            self.assertEqual((conflict / "SKILL.md").read_text(encoding="utf-8"), "do not overwrite")

    def test_uninstall_requires_matching_host_and_scope(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            destination, names = install_skills(host="codex", scope="project", target=project, source=ROOT / "skills")
            with self.assertRaises(InstallError):
                uninstall_skills(host="generic", scope="project", target=project)
            self.assertTrue((destination / names[0] / "SKILL.md").is_file())


    def test_uninstall_preserves_extra_files_and_modified_skill_content(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            destination, names = install_skills(host="codex", scope="project", target=project, source=ROOT / "skills")
            skill_folder = destination / "idea-teardown"
            personal = skill_folder / "my-notes.md"
            personal.write_text("my own notes", encoding="utf-8")
            changed_skill = destination / "office-hours" / "SKILL.md"
            changed_skill.write_text("user-modified workflow", encoding="utf-8")

            _, removed = uninstall_skills(host="codex", scope="project", target=project)

            self.assertIn("idea-teardown", removed)
            self.assertNotIn("office-hours", removed)
            self.assertEqual(personal.read_text(encoding="utf-8"), "my own notes")
            self.assertEqual(changed_skill.read_text(encoding="utf-8"), "user-modified workflow")
            self.assertFalse((skill_folder / "SKILL.md").exists())

    def test_reinstall_refuses_to_overwrite_user_modified_owned_skill(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            destination, _ = install_skills(host="cursor", scope="project", target=project, source=ROOT / "skills")
            skill_file = destination / "idea-teardown" / "SKILL.md"
            skill_file.write_text("keep my custom change", encoding="utf-8")

            with self.assertRaises(InstallError):
                install_skills(host="cursor", scope="project", target=project, source=ROOT / "skills")

            self.assertEqual(skill_file.read_text(encoding="utf-8"), "keep my custom change")

    def test_reinstall_of_unchanged_install_is_idempotent(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            first_destination, first_names = install_skills(host="generic", scope="project", target=project, source=ROOT / "skills")
            second_destination, second_names = install_skills(host="generic", scope="project", target=project, source=ROOT / "skills")
            self.assertEqual(first_destination, second_destination)
            self.assertEqual(first_names, second_names)

    def test_uninstall_refuses_symlink_without_removing_anything(self) -> None:
        with tempfile.TemporaryDirectory() as tmp, tempfile.TemporaryDirectory() as outside:
            project = Path(tmp)
            outside_file = Path(outside) / "keep.txt"
            outside_file.write_text("outside", encoding="utf-8")
            destination, _ = install_skills(host="codex", scope="project", target=project, source=ROOT / "skills")
            link = destination / "idea-teardown" / "external-link"
            link.symlink_to(outside_file)

            with self.assertRaises(InstallError):
                uninstall_skills(host="codex", scope="project", target=project)

            self.assertTrue((destination / "idea-teardown" / "SKILL.md").is_file())
            self.assertEqual(outside_file.read_text(encoding="utf-8"), "outside")
            self.assertTrue((destination / ".ycskills-owned.json").is_file())

    def test_uninstall_without_manifest_does_nothing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            with self.assertRaises(InstallError):
                uninstall_skills(host="claude", scope="project", target=project)

    def test_malformed_manifest_refuses_uninstall(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            directory = project / ".agents" / "skills"
            directory.mkdir(parents=True)
            (directory / ".ycskills-owned.json").write_text(json.dumps({"format": 1, "skills": ["../outside"]}), encoding="utf-8")
            with self.assertRaises(InstallError):
                uninstall_skills(host="generic", scope="project", target=project)


    def test_all_declared_host_profiles_resolve_to_skill_directories(self) -> None:
        from ycskills.installers import HOST_PATHS, skills_destination

        expected = {"claude", "codex", "cursor", "opencode", "gemini", "copilot", "windsurf", "cline", "roo", "goose", "kiro", "antigravity", "continue", "trae", "generic"}
        self.assertTrue(expected.issubset(set(HOST_PATHS)))
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for host in sorted(expected):
                destination = skills_destination(host, "project", root)
                self.assertEqual(destination.name, "skills")
                self.assertTrue(destination.is_relative_to(root.resolve()))


if __name__ == "__main__":
    unittest.main()
