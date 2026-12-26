import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from runpy import run_path

base = Path(__file__).resolve().parent
script = base / "scripts" / "storyboard.py"
example = base / "references" / "example.json"
plan = run_path(str(script))["plan"]


class StoryboardTests(unittest.TestCase):
    def setUp(self):
        self.v = json.loads(example.read_text("utf-8"))

    def test_unverified(self):
        self.v["shots"][0]["claim"] = "永久防漏"
        self.assertRaises(ValueError, plan, self.v)

    def test_consistency(self):
        self.v["channel"] = "通用电商"
        for kind in ["主图", "详情图", "社媒图", "场景图"]:
            self.v["shots"] = [{"kind": kind, "ratio": "1:1"}]
            if kind == "详情图":
                self.v["shots"][0]["claim"] = "杯盖可拆卸"
            self.assertIn(self.v["style"], plan(self.v)["shots"][0]["prompt"])

    def test_empty(self):
        self.v["shots"] = []
        self.assertRaises(ValueError, plan, self.v)

    def test_detail_required(self):
        del self.v["shots"][1]["claim"]
        self.assertRaisesRegex(ValueError, "详情图必须", plan, self.v)

    def test_claim_trim(self):
        self.v["shots"][1]["claim"] = " 杯盖可拆卸 "
        self.assertEqual(plan(self.v)["shots"][1]["caption"], "杯盖可拆卸")

    def test_unknown_kind(self):
        self.v["shots"][0]["kind"] = "A+"
        self.assertRaisesRegex(ValueError, "未知画面类型.*主图", plan, self.v)

    def test_free_text_flag(self):
        self.v["product"] = "永久防漏随行杯"
        result = plan(self.v)
        self.assertTrue(result["unverified_free_text"])
        self.assertIn("product", result["review_required"])

    def test_hypotheses_do_not_enter_prompt(self):
        self.v["research_hypotheses"] = ["难清洗"]
        output = plan(self.v)
        self.assertNotIn("难清洗", json.dumps(output, ensure_ascii=False))
        self.assertIn("杯盖可拆卸", output["shots"][1]["prompt"])

    def test_channel_rules(self):
        self.v["channel"] = "亚马逊"
        shot = self.v["shots"][0]
        self.assertEqual(plan(self.v)["shots"][0]["background"], "#FFFFFF")
        for key, val in [("ratio", "4:5"), ("background", "#000000"), ("claim", "杯盖可拆卸")]:
            shot[key] = val
            self.assertRaises(ValueError, plan, self.v)
            del shot[key]
            shot["ratio"] = "1:1"
        self.v["channel"] = "社媒"
        self.assertRaises(ValueError, plan, self.v)
        self.v["channel"] = "未知"
        self.assertRaises(ValueError, plan, self.v)

    def test_modes(self):
        for mode in ["brief", "generate"]:
            self.v["mode"] = mode
            output = plan(self.v)
            self.assertEqual(output["mode"], mode)
            self.assertFalse(output["rendered"])

    def test_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "data.json"
            cmd = [sys.executable, str(script), str(p)]
            p.write_text(json.dumps(self.v), encoding="utf-8")
            result = subprocess.run(cmd, cwd=tmp, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0)
            self.assertTrue(json.loads(result.stdout))
            del self.v["shots"][1]["claim"]
            p.write_text(json.dumps(self.v), encoding="utf-8")
            result = subprocess.run(cmd, cwd=tmp, capture_output=True, text=True)
            self.assertEqual(result.returncode, 1)
            self.assertIn("详情图必须", result.stderr)
            self.assertEqual(result.stdout, "")


if __name__ == "__main__":
    unittest.main(verbosity=2)
