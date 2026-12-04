import importlib.util
from pathlib import Path
import unittest

script = Path(__file__).resolve().parents[1] / "cjj181-defect-grading/scripts/grade.py"
spec = importlib.util.spec_from_file_location("grade", script)
grade = importlib.util.module_from_spec(spec)
spec.loader.exec_module(grade)


class GradingTests(unittest.TestCase):
    def submit(self, code, pct, kind="reviewed_measurement"):
        return grade.evaluate({
            "defect_code": code,
            "section_loss_pct": pct,
            "evidence": {"kind": kind, "ref": "synthetic:fixture-01"},
        })

    def test_boundaries_and_scores(self):
        cases = [
            ("15", 1), ("15.0001", 2), ("25", 2), ("25.0001", 3),
            ("50", 3), ("50.0001", 4), ("100", 4),
        ]
        for code, first in [("SG", "0.5"), ("ZW", "0.1")]:
            for pct, level in cases:
                with self.subTest(code=code, pct=pct):
                    result = self.submit(code, pct)
                    self.assertEqual(result["status"], "suggested")
                    self.assertEqual(result["grade"], level)
                    self.assertEqual(result["score"], [first, "2", "5", "10"][level - 1])
                    self.assertEqual(result["standard_ref"], "CJJ 181-2012 table 8.2.4")
                    self.assertTrue(result["rule_version"])

    def test_no_measurement(self):
        self.assertEqual(self.submit("SG", None)["status"], "needs_review")
        self.assertEqual(self.submit("SG", "0")["status"], "needs_review")

    def test_untrusted_evidence(self):
        self.assertEqual(self.submit("ZW", "20", "yolo_bbox")["status"], "needs_review")
        self.assertEqual(grade.evaluate({"defect_code": "SG", "section_loss_pct": "20"})["status"], "needs_review")

    def test_invalid_measurement(self):
        for pct in [True, "-1", "100.1", "NaN", "Infinity", "15%", 15.1]:
            with self.subTest(pct=pct):
                self.assertEqual(self.submit("SG", pct)["status"], "invalid_input")

    def test_scope(self):
        self.assertEqual(self.submit("PL", "20")["status"], "unsupported")

    def test_invalid_record(self):
        self.assertEqual(grade.evaluate([])["status"], "invalid_input")
        self.assertEqual(grade.evaluate({})["status"], "invalid_input")


if __name__ == "__main__":
    unittest.main()
