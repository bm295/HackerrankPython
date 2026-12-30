"""Synthetic TLG regressions, not live release verification or learner data."""
from dataclasses import replace
from datetime import date
from pathlib import Path
import unittest

from adaptive import COMPETENCY_IDS, issue_guard, replay
from technology_lifecycle import Candidate, select

DAY = date(2026, 12, 30)


def candidate(name, major, channel="lts", phase="active", **kw):
    return replace(Candidate(name, (major,), channel, phase, DAY, True, True,
                             ("https://example.invalid/synthetic-policy",), True), **kw)


class LifecycleTests(unittest.TestCase):
    def test_ac_20261230_003_version_only_regression(self):
        # Dated synthetic equivalent of the lifecycle issue; no real answer/key.
        old = candidate("net8", 8, phase="eol")
        current = candidate("net10-csharp14", 10)
        newer_sts = candidate("net11", 11, channel="sts")
        selected = select([old, current, newer_sts], as_of=DAY, policy="lts")
        self.assertEqual(selected, current)
        self.assertIsNone(select([old], as_of=DAY, policy="lts", pinned="net8"))
        self.assertEqual(select([old], as_of=DAY, policy="lts", pinned="net8",
                                purpose="migration"), old)
        # Original synthetic analog: pure quote, separate write orchestration,
        # same policy in a second caller, failed commit never returns success.
        # Version metadata cannot change the behavioral contract. No C# execution.
        def scenario(profile, commit_fails):
            self.assertTrue(profile.ga)
            events = []

            def fee(units):
                return units * 7

            def quote(units):
                return fee(units)

            def create(units):
                amount = fee(units)
                events.append(("stage", amount))
                if commit_fails:
                    raise RuntimeError("commit failed")
                events.append(("commit", amount))
                return amount

            def recalculate(units):
                return fee(units)

            before = (quote(3), recalculate(3), tuple(events))
            try:
                result = create(3)
            except RuntimeError:
                result = "failed"
            return before, result, tuple(events)

        for failed in (False, True):
            self.assertEqual(scenario(old, failed), scenario(selected, failed))
        self.assertEqual(scenario(selected, False),
                         ((21, 21, ()), 21, (("stage", 21), ("commit", 21))))
        self.assertEqual(scenario(selected, True),
                         ((21, 21, ()), "failed", (("stage", 21),)))

    def test_future_lts_only_when_ga_verified_compatible(self):
        prior = candidate("prior", 10)
        future = candidate("future", 12)
        for unavailable in (replace(future, ga=False, channel="preview"),
                            replace(future, compatible=False),
                            replace(future, verified_on=date(2026, 12, 29)),
                            replace(future, sources=()),
                            replace(future, current_patch=False),
                            replace(future, phase="unknown")):
            self.assertEqual(select([prior, unavailable], as_of=DAY, policy="lts"), prior)
        self.assertEqual(select([prior, future], as_of=DAY, policy="lts"), future)

    def test_missing_policy_or_unsupported_only_does_not_claim_current(self):
        for c in (candidate("eol", 8, phase="eol"),
                  candidate("sts", 11, channel="sts"),
                  candidate("unknown", 12, phase="unknown"),
                  candidate("missing", 10, sources=())):
            self.assertIsNone(select([c], as_of=DAY, policy="lts"))
        self.assertIsNone(select([], as_of=DAY, policy="stable"))

    def test_stable_ecosystems_prefer_active_compatible_channel(self):
        active = candidate("stable", 5, "stable")
        security = candidate("security", 4, "stable", "security")
        incompatible = candidate("incompatible", 6, "stable", compatible=False)
        preview = candidate("preview", 7, "preview", ga=False)
        self.assertEqual(select([active, security, incompatible, preview],
                                as_of=DAY, policy="stable"), active)
        self.assertEqual(select([security], as_of=DAY, policy="stable"), security)

    def test_pinned_supported_context_and_explicit_legacy_scope(self):
        old = candidate("older", 8, phase="maintenance")
        latest = candidate("newer", 10)
        self.assertEqual(select([old, latest], as_of=DAY, policy="lts",
                                pinned="older", purpose="sequence"), old)
        expired = replace(old, phase="eol")
        for scope in ("greenfield", "review", "sequence"):
            self.assertIsNone(select([expired], as_of=DAY, policy="lts",
                                     pinned="older", purpose=scope))
        for scope in ("maintenance", "migration", "modernization"):
            self.assertEqual(select([expired], as_of=DAY, policy="lts",
                                    pinned="older", purpose=scope), expired)
        self.assertIsNone(select([replace(old, compatible=False)], as_of=DAY,
                                 policy="lts", pinned="older", purpose="sequence"))

    def test_experimental_is_explicit_and_never_default(self):
        preview = candidate("preview", 12, "preview", ga=False)
        self.assertIsNone(select([preview], as_of=DAY, policy="lts"))
        self.assertIsNone(select([preview], as_of=DAY, policy="lts", pinned="preview"))
        self.assertEqual(select([preview], as_of=DAY, policy="lts", pinned="preview",
                                purpose="experimental"), preview)

    def test_version_selection_cannot_modify_learning_state(self):
        evidence = [{"question_id": "synthetic-before", "attempt_id": "A1",
                     "primary_id": "LD1", "status": "independent",
                     "date": "2026-12-23", "dimensions": {"LD1": "correct"}}]
        state = replay(evidence)
        self.assertEqual(state["LD1"]["difficulty"], 4)
        self.assertTrue(issue_guard(4, 4)["allowed"])
        select([candidate("new", 10)], as_of=DAY, policy="lts")
        self.assertEqual(replay(evidence), state)
        self.assertEqual(len(COMPETENCY_IDS), 15)

    def test_gate_wiring_and_ledger_no_synthetic_attempt(self):
        root = Path(__file__).resolve().parents[1]
        doc = (root / "references/technology-lifecycle.md").read_text()
        for n in range(1, 9):
            self.assertIn(f"TLG-{n:02}", doc)
        self.assertIn("AC-20261230-003", doc)
        for path in ("SKILL.md", "references/adaptive-learning.md",
                     "references/fullstack-practice.md", "references/database-engineering.md",
                     "references/repository-driven-practice.md",
                     "references/repository-evidence-catalog.md",
                     "references/problem-solution-alignment.md",
                     "references/production-grade-question-design.md"):
            self.assertIn("technology-lifecycle.md", (root / path).read_text())
        ledger = (root.parents[1] / "ARCHITECTURE_STUDY_HISTORY.md").read_text()
        self.assertNotIn("example.invalid/synthetic-policy", ledger)
        self.assertNotIn("synthetic-before", ledger)


if __name__ == "__main__":
    unittest.main()
