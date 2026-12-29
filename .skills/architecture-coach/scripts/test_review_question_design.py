"""Regression checks for the implementation-first question-design contract.

The dispatch model is a synthetic semantic fixture, not execution of the C# sample
or a test of a language model's generated questions.
"""
from pathlib import Path
import re
import unittest

from adaptive import grade_choice, grade_review_decision, issue_guard, replay, transition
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
        self.assertIn("All newly issued questions and replacements use Multiple Choice", adaptive)
        self.assertIn("After adaptive selection", adaptive)
        self.assertIn("no new method metadata, separate mastery score, format cycle, or competency", adaptive)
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


class StructuredReviewTests(unittest.TestCase):
    OPTIONS = list("ABCDEFGH")
    KEY = list("BCEG")

    def grade(self, decision, selections, expected="Approve"):
        return grade_review_decision(self.OPTIONS, self.KEY, selections, expected, decision)

    def test_ac_011_exact_and_partial_composite(self):
        full = self.grade(" approve ", ["g", "b", "c", "e", "B"])
        self.assertEqual((full["score_percent"], full["raw_score"], full["verdict"]),
                         (100, "4", "correct"))
        for chosen in (list("BCE"), list("ABCEG")):
            partial = self.grade("Approve", chosen)
            self.assertEqual((partial["score_fraction"], partial["raw_score"],
                              partial["verdict"]), ("13/16", "13/4", "partially correct"))
        wrong_decision = self.grade("Request Changes", self.KEY)
        self.assertEqual((wrong_decision["score_percent"], wrong_decision["verdict"]),
                         (75, "partially correct"))

    def test_both_decisions_and_unrestricted_subsets(self):
        self.assertEqual(self.grade("Request Changes", self.KEY, "Request Changes")
                         ["score_percent"], 100)
        self.assertEqual(self.grade("Approve", self.OPTIONS)["score_percent"], 25)
        self.assertEqual(self.grade("Approve", [])["score_percent"], 25)
        self.assertEqual(self.grade("Request Changes", list("ADFH"))["verdict"], "incorrect")
        self.assertEqual(self.grade("Approve", ["B", "A", "D"])["reasoning_fraction"], "0")
        self.assertEqual(self.grade("Request Changes", [])["score_percent"], 0)
        # Vary hidden key size, including just one correct reason and nine.
        for count, key in ((6, ["A"]), (10, list("ABCDEFGHI"))):
            opts = list("ABCDEFGHIJ")[:count]
            self.assertEqual(grade_review_decision(opts, key, key, "Approve", "Approve")
                             ["score_percent"], 100)

    def test_pending_invalid_and_key_validation(self):
        for decision, selected in ((None, self.KEY), ("", self.KEY),
                                   ("maybe", self.KEY), ("Approve", None),
                                   ("Approve", ["Z"]), ("Approve", "BCEG")):
            with self.assertRaises(ValueError):
                self.grade(decision, selected)
        for opts, key in ((list("ABCDE"), ["A"]), (list("ABCDEFGHIJK"), ["A"]),
                          (list("ABCDEA"), ["A"]), (self.OPTIONS, []),
                          (self.OPTIONS, self.OPTIONS), (self.OPTIONS, ["Z"]),
                          (self.OPTIONS, ["A", "a"])):
            with self.assertRaises(ValueError):
                grade_review_decision(opts, key, [], "Approve", "Approve")

    def test_exact_match_verdict_once_and_retry_no_transition(self):
        initial = dict(question_id="AC-20261226-007", attempt_id="1",
                       primary_id="SD3", date="2026-12-26", status="independent",
                       dimensions={"SD3": "correct"})
        # A fresh synthetic variant (not the actual historical open question).
        result = self.grade("Approve", self.KEY)
        row = dict(initial, question_id="synthetic-unseen-review",
                   dimensions={"SD3": result["verdict"]})
        state = replay([initial, row, row])
        self.assertEqual((state["SD3"]["difficulty"], state["SD3"]["count"]), (5, 2))
        self.assertEqual(state["SD3"]["due_date"], "2027-01-02")
        self.assertEqual(len(state), 15)
        for status in ("retry", "assisted", "unresolved", "void"):
            self.assertEqual(replay([initial, dict(row, status=status)]), replay([initial]))
        t = transition(4, self.grade("Request Changes", self.KEY)["verdict"],
                       "independent", "2026-12-26")
        self.assertEqual((t["after"], t["due_date"]), (4, "2026-12-29"))
        # Historical AC-011 open response cannot be retroactively upgraded.
        original = dict(initial, question_id="AC-20261226-011",
                        dimensions={"SD3": "incorrect"})
        retry = dict(original, attempt_id="2", status="retry",
                     dimensions={"SD3": result["verdict"]})
        self.assertEqual(replay([initial, original, retry]), replay([initial, original]))

    def test_existing_choice_contract_unchanged(self):
        self.assertEqual(grade_choice("multiple", list("ABCD"), ["A", "C"], ["A"])
                         ["score_percent"], 50)
        self.assertEqual(grade_choice("single", list("ABCD"), ["B"], ["B"])
                         ["score_percent"], 100)
        with self.assertRaises(ValueError):
            grade_choice("multiple", self.OPTIONS, self.KEY, self.KEY)
        with self.assertRaises(ValueError):
            grade_choice("multiple", list("ABCD"), ["A", "C"], [])

    def test_structured_gate_and_regression_documented(self):
        skill = (ROOT / "SKILL.md").read_text()
        gate = (ROOT / "references/production-grade-question-design.md").read_text()
        assessment = (ROOT / "references/assessment.md").read_text()
        adaptive = (ROOT / "references/adaptive-learning.md").read_text()
        fixture = (ROOT / "references/problem-solution-alignment.md").read_text().split(
            "## Structured review regression: AC-20261226-011")[1]
        for text, markers in (
                (skill, ("Mandatory question format", "no selection quota", "only for a question previously issued in that format")),
                (gate, ("Historical structured review response check", "6–10", "selection cap", "Execution Context Completeness")),
                (assessment, ("25%", "75%", "exactly equals key", "retry")),
                (adaptive, ("one logical attempt", "one transition", "no new rotation bucket")),
                (fixture, ("Approve control", "Request changes control", "Counterfactual",
                           "B,C,E,G", "retry", "out of study history"))):
            for marker in markers:
                self.assertIn(marker, text)

if __name__ == "__main__":
    unittest.main()

