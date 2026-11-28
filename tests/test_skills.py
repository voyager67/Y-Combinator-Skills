from __future__ import annotations

import subprocess
import sys
import unittest
from pathlib import Path

from ycskills.skills import list_skills, load_skill

ROOT = Path(__file__).resolve().parents[1]


class SkillTests(unittest.TestCase):
    def test_all_skills_have_discovery_metadata_and_content(self) -> None:
        skills = list_skills(ROOT / "skills")
        self.assertGreaterEqual(len(skills), 46)
        self.assertEqual(len({skill.name for skill in skills}), len(skills))
        for skill in skills:
            self.assertTrue(skill.description)
            self.assertTrue(skill.inputs)
            self.assertTrue(skill.outputs)
            self.assertTrue(skill.category)
            self.assertTrue(skill.roles)
            self.assertTrue(skill.stage)
            self.assertIn("## Step-by-step process", skill.instructions)
            self.assertIn("## Worked example", skill.instructions)

    def test_load_known_and_unknown_skill(self) -> None:
        skill = load_skill("idea-teardown", ROOT / "skills")
        self.assertEqual(skill.name, "idea-teardown")
        with self.assertRaises(KeyError):
            load_skill("unknown-skill", ROOT / "skills")

    def test_skill_linter_passes(self) -> None:
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "lint_skills.py")],
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("46/46 passed", result.stdout)


if __name__ == "__main__":
    unittest.main()
