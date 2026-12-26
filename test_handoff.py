import json
import unittest
from pathlib import Path

from scripts.storyboard import plan

ROOT = Path(__file__).resolve().parent


class HandoffTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "cup-storyboard.json").read_text())

    def test_brief(self):
        actual = plan(self.data)
        self.assertEqual(actual, json.loads((ROOT / "cup-brief.json").read_text()))
        for topic in self.data["research_hypotheses"]:
            self.assertNotIn(topic, json.dumps(actual, ensure_ascii=False))

    def test_reject_topic(self):
        self.data["shots"][1]["claim"] = "难清洗"
        with self.assertRaisesRegex(ValueError, "verified_facts"):
            plan(self.data)


if __name__ == "__main__":
    unittest.main()
