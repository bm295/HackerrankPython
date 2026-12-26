"""Regression checks for the implementation-first question-design contract.

The dispatch model is a synthetic semantic fixture, not execution of the C# sample
or a test of a language model's generated questions.
"""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]

class ReviewDesignTests(unittest.TestCase):
    def test_seven_rules_in_generation_and_gate(self):
        rules = ("Code-first Review", "Requirement Traceability", "Valid Implementation",
                 "Minimal Change", "Repository Evidence", "Solution Code", "Adaptive Complexity")
        for path in ("SKILL.md", "references/production-grade-question-design.md"):
            source = (ROOT / path).read_text()
            for rule in rules:
                self.assertIn(f"**{rule}**", source.replace(f"**{rule}.**", f"**{rule}**").replace(f"**{rule}:**", f"**{rule}**"), (path, rule))

    def test_competency_ids_unchanged(self):
        data = (ROOT / "references/competency-map.md").read_text()
        ids = re.findall(r"^\| ((?:SD|LD|AR)\d+) \|", data, re.M)
        self.assertEqual(ids, [f"SD{i}" for i in range(1, 7)]
                         + [f"LD{i}" for i in range(1, 5)]
                         + [f"AR{i}" for i in range(1, 6)])

    def test_regression_fixture_has_both_review_outcomes(self):
        data = (ROOT / "references/problem-solution-alignment.md").read_text()
        fixture = data.split("## Implementation review regression: AC-20261226-008")[1]
        for marker in ("Reject question design", "Accept question design",
                       "Request changes fixture", "Approve control", "Counterfactual",
                       "LD3", "LD1", "LD4", "out of study history"):
            self.assertIn(marker, fixture)
        expected = {"Email": 2, "Sms": 4, "Push": 1}
        def review(policies):
            return "approve" if policies == expected else "request changes"
        # Simulated different channel settings; one shared setting violates them.
        self.assertEqual(review(dict.fromkeys(expected, 2)), "request changes")
        self.assertEqual(review(expected.copy()), "approve")
        # Additional patterns are irrelevant to the stated behavior.
        self.assertEqual(review(dict(expected)), "approve")

    def test_review_is_presentation_not_new_scoring(self):
        adaptive = (ROOT / "references/adaptive-learning.md").read_text()
        self.assertIn("Do not convert it into the architecture-review format", adaptive)
        self.assertIn("Explicit manual coding requests remain valid", adaptive)
        assessment = (ROOT / "references/assessment.md").read_text()
        self.assertIn("Choice scoring remains unchanged", assessment)
        self.assertIn("No new review score", assessment)

if __name__ == "__main__":
    unittest.main()
