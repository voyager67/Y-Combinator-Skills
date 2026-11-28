from __future__ import annotations

import unittest
from pathlib import Path

from ycskills.evaluations import run_evaluations

ROOT = Path(__file__).resolve().parents[1]


class EvaluationTests(unittest.TestCase):
    def test_offline_scenarios_cover_every_skill(self) -> None:
        passed, failures = run_evaluations(ROOT / "evals" / "scenarios.jsonl")
        self.assertEqual(failures, [])
        self.assertGreaterEqual(passed, 138)


if __name__ == "__main__":
    unittest.main()
