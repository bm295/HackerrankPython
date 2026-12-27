"""Synthetic policy/clock and skill-wiring regressions.

Python datetime fixtures model the original C# comparator and clock semantics.
They neither execute .NET/FakeTimeProvider nor prove real clock precision or
upstream behavior. No actual sleep, external time or history writes.
"""
from datetime import datetime, timedelta, timezone
from pathlib import Path
import unittest

from adaptive import COMPETENCY_IDS, grade_choice, replay, transition


INCIDENT = datetime(2026, 12, 1, tzinfo=timezone.utc)
DEADLINE = INCIDENT + timedelta(days=30)
SECOND = timedelta(seconds=1)


def eligible(incident, evaluation_time):
    return evaluation_time <= incident + timedelta(days=30)


class FixedClock:
    def __init__(self, now):
        self.now = now

    def advance(self, delta):
        self.now += delta

    def read(self):
        return self.now


class ClaimPolicyModel:
    # Represents the same predicate with either controlled or external clock.
    def __init__(self, clock):
        self.clock = clock

    def can_submit(self, incident):
        return eligible(incident, self.clock())


class TestabilityRegressionTests(unittest.TestCase):
    def test_exact_boundary_requires_controllable_evaluation_time(self):
        clock = FixedClock(DEADLINE - SECOND)
        policy = ClaimPolicyModel(clock.read)
        self.assertTrue(policy.can_submit(INCIDENT))
        clock.advance(SECOND)
        self.assertTrue(policy.can_submit(INCIDENT))
        clock.advance(SECOND)
        self.assertFalse(policy.can_submit(INCIDENT))

    def test_equal_deadline_from_separate_clock_read_is_not_reliable(self):
        # A test captures a real clock reading to manufacture a deadline, but
        # the baseline method observes a later instant. Model both observations
        # rather than relying on an actual nondeterministic test/sleep.
        captured = DEADLINE
        incident = captured - timedelta(days=30)
        self.assertTrue(eligible(incident, captured))
        actual_evaluation = captured + timedelta(microseconds=1)
        self.assertFalse(ClaimPolicyModel(lambda: actual_evaluation).can_submit(incident))

    def test_margin_based_real_clock_cases_under_bounded_drift(self):
        # Counterfactual: only broad validity/expiration cases required.
        # Model several clock advances and regressions within a stated margin.
        valid = DEADLINE - timedelta(days=10)
        expired = DEADLINE - timedelta(days=40)
        for delta in (-SECOND, timedelta(0), SECOND, timedelta(hours=1)):
            with self.subTest(delta=delta):
                policy = ClaimPolicyModel(lambda: DEADLINE + delta)
                self.assertTrue(policy.can_submit(valid))
                self.assertFalse(policy.can_submit(expired))
        # No conclusion about exact precision or unbounded jumps.

    def test_existing_clock_needs_no_new_production_wrapper(self):
        existing_clock = FixedClock(DEADLINE - SECOND)
        policy = ClaimPolicyModel(existing_clock.read)
        self.assertTrue(policy.can_submit(INCIDENT))
        existing_clock.advance(2 * SECOND)
        self.assertFalse(policy.can_submit(INCIDENT))

    def test_pure_domain_policy_can_take_trusted_business_instant(self):
        for offset, expected in ((-SECOND, True), (timedelta(0), True), (SECOND, False)):
            with self.subTest(offset=offset):
                self.assertEqual(eligible(INCIDENT, DEADLINE + offset), expected)

    def test_separate_fake_clocks_are_isolated(self):
        a = FixedClock(DEADLINE)
        b = FixedClock(DEADLINE)
        a.advance(SECOND)
        self.assertFalse(ClaimPolicyModel(a.read).can_submit(INCIDENT))
        self.assertTrue(ClaimPolicyModel(b.read).can_submit(INCIDENT))

    def test_app_fake_does_not_advance_authoritative_external_clock(self):
        app = FixedClock(DEADLINE)
        db = FixedClock(DEADLINE)
        app.advance(SECOND)
        self.assertFalse(ClaimPolicyModel(app.read).can_submit(INCIDENT))
        self.assertTrue(ClaimPolicyModel(db.read).can_submit(INCIDENT))

    def test_original_choice_grade_is_not_changed(self):
        result = grade_choice("single", list("ABCD"), ["A"], ["C"])
        self.assertEqual((result["verdict"], result["score_percent"]), ("incorrect", 0))
        step = transition(3, result["verdict"], "independent", "2026-12-27")
        self.assertEqual((step["after"], step["due_date"]), (2, "2026-12-28"))
        self.assertEqual(grade_choice("single", list("ABCD"), ["A"], ["A"])["score_percent"], 100)

    def test_replay_preserves_one_transition_and_other_competencies(self):
        original = dict(question_id="AC-20261227-020", attempt_id="1",
                        status="independent", primary_id="LD4", override=3,
                        dimensions={"LD4": "incorrect"}, date="2026-12-27")
        assisted_retry = dict(original, attempt_id="2", status="retry", dimensions={"LD4": "correct"})
        state = replay([original])
        self.assertEqual(replay([original, original, assisted_retry]), state)
        self.assertEqual((state["LD4"]["difficulty"], state["LD4"]["count"]), (2, 1))
        self.assertEqual(set(state), set(COMPETENCY_IDS))
        self.assertEqual(len(state), 15)
        self.assertTrue(all(state[c]["count"] == 0 for c in state if c != "LD4"))

    def test_gate_is_wired_into_generation_alignment_and_assessment(self):
        root = Path(__file__).resolve().parents[1]
        for name in ("SKILL.md", "references/production-grade-question-design.md",
                     "references/problem-solution-alignment.md", "references/assessment.md",
                     "references/repository-driven-practice.md", "references/testability-practice.md"):
            self.assertIn("Testability & Production Code Intrusion Gate",
                          (root / name).read_text(encoding="utf-8"), name)
        reference = (root / "references/testability-practice.md").read_text(encoding="utf-8")
        for text in ("no-change", "exact-boundary", "test-only", "time-kind",
                     "FakeTimeProvider", "Source and named test assertions were read, not executed"):
            self.assertIn(text, reference)
        self.assertIn("AC-20261227-020", (root / "references/problem-solution-alignment.md").read_text())
        self.assertIn("testability-practice.md", (root / "references/repository-evidence-catalog.md").read_text())
        for name in ("SKILL.md", "references/production-grade-question-design.md",
                     "references/problem-solution-alignment.md"):
            content = (root / name).read_text(encoding="utf-8")
            for gate in ("EF Core Idiomatic Concurrency Gate", "Affected Rows Semantic Validation",
                         "Concurrency Token Ownership & Propagation Gate", "Execution Context Completeness Gate"):
                self.assertIn(gate, content, (name, gate))


if __name__ == "__main__":
    unittest.main()
