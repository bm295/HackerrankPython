"""Regression checks for the implementation-first question-design contract.

The dispatch model is a synthetic semantic fixture, not execution of the C# sample
or a test of a language model's generated questions.
"""
from pathlib import Path
import re
import unittest

from adaptive import issue_guard, replay
from domain_rotation import domains_from_history
from stack_rotation import history_records
from db_rotation import records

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


class ExecutionContextTests(unittest.TestCase):
    """Synthetic traces and contract checks, not EF or LLM execution."""

    def test_gate_integrated_and_all_dimensions_visible(self):
        dims = ("caller", "call sequence", "lifecycle", "di scope",
                "transaction boundary", "integration code", "failure flow")
        for path in ("SKILL.md", "references/production-grade-question-design.md",
                     "references/problem-solution-alignment.md", "references/assessment.md"):
            source = (ROOT / path).read_text().lower()
            self.assertIn("execution context completeness gate", source)
            for dim in dims:
                self.assertIn(dim, source, (path, dim))
        gate = (ROOT / "references/production-grade-question-design.md").read_text()
        self.assertIn("Execution Context Completeness Gate passed", gate)
        self.assertIn("block issuance", gate)
        self.assertIn("VOID", gate)

    def test_regression_distinguishes_missing_wiring_and_valid_control(self):
        source = (ROOT / "references/problem-solution-alignment.md").read_text()
        fixture = source.split("## Execution context regression: AC-20261226-010")[1]
        for marker in ("Reject question design", "Accept question design",
                       "Approve control", "Request changes control", "Counterfactual",
                       "CreateAsyncScope", "RegisterAsync", "ProcessAsync",
                       "read-committed", "out of study history"):
            self.assertIn(marker, fixture)

        # Model pending/processed durable state and a recovering, idempotent consumer.
        # Failure represents interruption at the named point, then a successful tick.
        def trace(*, scheduled=True, mark_first=False, failure=None):
            registered = False
            pending = False
            deliveries = 0
            effects = set()

            def poll(interruption=None):
                nonlocal pending, deliveries
                if not scheduled or not pending:
                    return
                if mark_first:
                    pending = False
                if interruption == "before_ack":
                    return
                deliveries += 1
                effects.add("event-1")
                if interruption == "after_ack":
                    return
                pending = False

            poll()  # worker may poll before the atomic registration commit
            assert deliveries == 0
            if failure != "registration":
                registered = pending = True
            poll(failure)
            poll()  # after recovery/restart with fresh scope
            return registered, pending, deliveries, len(effects)

        self.assertEqual(trace(), (True, False, 1, 1))
        self.assertEqual(trace(failure="registration"), (False, False, 0, 0))
        self.assertEqual(trace(failure="before_ack"), (True, False, 1, 1))
        self.assertEqual(trace(failure="after_ack"), (True, False, 2, 1))
        self.assertEqual(trace(scheduled=False), (True, True, 0, 0))
        self.assertEqual(trace(mark_first=True, failure="before_ack"),
                         (True, False, 0, 0))

    def test_void_restores_adaptive_state_and_coverage(self):
        valid = dict(question_id="AC-20261226-007", attempt_id="1",
                     primary_id="SD3", date="2026-12-26", status="independent",
                     dimensions={"SD3": "correct"})
        bad = dict(valid, question_id="AC-20261226-010",
                   dimensions={"SD3": "incorrect"})
        self.assertEqual(replay([valid, bad])["SD3"]["difficulty"], 3)
        void = dict(bad, status="void", dimensions={})
        restored = replay([valid, void])
        self.assertEqual(restored, replay([valid]))
        self.assertEqual(restored["SD3"]["difficulty"], 4)
        self.assertEqual(restored["SD3"]["count"], 1)
        self.assertEqual(restored["SD3"]["due_date"], "2027-01-02")
        self.assertTrue(issue_guard(4, 4)["allowed"])
        self.assertFalse(issue_guard(4, 3)["allowed"])
        prior = [{"id": valid["question_id"], "domain": "iot", "layer": "backend",
                  "status": "independent"}]
        history = prior + [{"id": bad["question_id"], "domain": "iot",
                            "layer": "backend", "status": "void"}]
        self.assertEqual(domains_from_history(history), domains_from_history(prior))
        self.assertEqual(history_records(history), history_records(prior))
        self.assertEqual(records(history), records(prior))
        # Also check a void DB exercise does not consume a topic/engine slot.
        db_void = dict(history[-1], id="synthetic-db-void", layer="db",
                       dbtopic="concurrency", dbengine="postgresql")
        self.assertEqual(records(history + [db_void]), records(prior))

if __name__ == "__main__":
    unittest.main()
