from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class SiteCatalogTests(unittest.TestCase):
    def test_catalog_matches_canonical_skills(self) -> None:
        result = subprocess.run([sys.executable, str(ROOT / "scripts" / "build_site_catalog.py"), "--check"], capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        payload = json.loads((ROOT / "site" / "data" / "skills.json").read_text(encoding="utf-8"))
        folders = sorted(path.parent.name for path in (ROOT / "skills").glob("*/SKILL.md"))
        self.assertEqual(payload["count"], len(folders))
        self.assertEqual(sorted(item["name"] for item in payload["skills"]), folders)

    def test_website_is_static_and_does_not_load_remote_scripts(self) -> None:
        html = (ROOT / "site" / "index.html").read_text(encoding="utf-8")
        js = (ROOT / "site" / "app.js").read_text(encoding="utf-8")
        self.assertIn('href="styles.css"', html)
        self.assertIn('src="app.js"', html)
        self.assertIn("data/skills.json", js)
        self.assertNotIn("<script src=\"https://", html)
        self.assertNotIn("gtag(", js)


if __name__ == "__main__":
    unittest.main()
