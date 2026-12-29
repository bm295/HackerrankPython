"""Synthetic shape regressions; no actual learner keys or answers."""
import copy
from pathlib import Path
import unittest

from adaptive import COMPETENCY_IDS, grade_choice, issue_guard, replay
from answer_pattern import audit
from domain_rotation import domains_from_history
from stack_rotation import history_records
from db_rotation import records


def exposure(i, n=6, k=3, positions=None):
    return {"question_id": f"synthetic-{i}", "n": n, "k": k,
            "positions": list(range(1, k + 1)) if positions is None else positions}


class AnswerPatternTests(unittest.TestCase):
    def test_ac_20261229_001_through_004_repeated_count(self):
        # Reproduce count repetition only, with invented positions/IDs.
        history = [exposure(1, 5, 3, [1, 2, 3]),
                   exposure(2, positions=[2, 3, 4]),
                   exposure(3, positions=[3, 4, 5]),
                   exposure(4, positions=[1, 5, 6])]
        self.assertFalse(audit(history, exposure(5))["allowed"])
        for n, k in [(4, 2), (5, 4), (6, 5)]:
            self.assertTrue(audit(history, exposure(5, n, k))["allowed"])
        self.assertTrue(audit(history[:1], exposure(9))["allowed"])
        self.assertFalse(audit(history[:2], exposure(9))["allowed"])

    def test_all_valid_shapes_and_invalid_shapes(self):
        for n in range(4, 7):
            for k in range(2, n):
                self.assertTrue(audit([], exposure(1, n, k))["allowed"])
        for n, k in [(3, 2), (7, 2), (4, 1), (4, 4), (6, 6)]:
            with self.assertRaises(ValueError):
                audit([], exposure(1, n, k))
        for positions in [[1, 1, 2], [1, 2, 7], [1, 2], [True, 2, 3]]:
            with self.assertRaises(ValueError):
                audit([], exposure(1, positions=positions))

    def test_rolling_window_evicts_oldest_and_counts_positions(self):
        history = [exposure(0, 4, 2)] + [exposure(i) for i in range(1, 10)]
        report = audit(history, exposure(10, 5, 4, [1, 2, 4, 5]))
        self.assertEqual(report["window_size"], 10)
        self.assertEqual(report["n_counts"], {6: 9, 5: 1})
        self.assertEqual(report["k_counts"], {3: 9, 4: 1})
        self.assertEqual(report["position_exposure"][6], 9)
        self.assertEqual(report["position_correct"][5], 1)
        self.assertEqual(report["candidate_mask_repeats"], 0)
        repeated = audit(history, exposure(11))
        self.assertEqual(repeated["candidate_mask_repeats"], 9)

    def test_unknown_and_duplicate_exposure(self):
        first = exposure(1)
        unknown = {"question_id": "synthetic-unknown"}
        report = audit([first, first, unknown], exposure(2))
        self.assertTrue(report["allowed"])
        self.assertFalse(report["prior_pair_known"])
        self.assertEqual(report["unknown_counts"], 1)
        self.assertEqual(report["window_size"], 3)
        with self.assertRaises(ValueError):
            audit([first, exposure(1, 4, 2)], exposure(2))
        with self.assertRaises(ValueError):
            audit([first], first)
        count_only = {"question_id": "synthetic-count-only", "n": 6, "k": 3}
        report = audit([first, count_only], exposure(3))
        self.assertFalse(report["allowed"])
        self.assertEqual(report["position_exposure"][6], 3)
        self.assertEqual(report["position_known_exposure"][6], 2)

    def test_private_inputs_unchanged_and_scoring_isolated(self):
        history = [exposure(1), exposure(2)]
        candidate = exposure(3, 5, 4)
        snapshot = copy.deepcopy((history, candidate))
        audit(history, candidate)
        self.assertEqual((history, candidate), snapshot)
        self.assertEqual(grade_choice("multiple", list("ABCDE"),
                                      list("ABDE"), list("ABD"))["raw_score"], "3")
        self.assertEqual(grade_choice("multiple", list("ABCD"),
                                      list("CD"), list("AC"))["score_fraction"], "0")

    def test_void_exposure_counts_but_learning_does_not(self):
        # A displayed invalid ID cannot be credited; valid context at level 4.
        self.assertNotIn("LD5", COMPETENCY_IDS)
        self.assertEqual(len(COMPETENCY_IDS), 15)
        prior = {"question_id": "synthetic-prior", "attempt_id": "A1",
                 "primary_id": "LD2", "status": "independent",
                 "date": "2026-12-26", "dimensions": {"LD2": "correct"}}
        bad = {"question_id": "synthetic-invalid", "attempt_id": "A1",
               "primary_id": "LD2", "status": "void", "date": "2026-12-29",
               "dimensions": {}}
        before = replay([prior])
        self.assertEqual(before["LD2"]["difficulty"], 4)
        self.assertFalse(issue_guard(4, 3)["allowed"])
        self.assertEqual(replay([prior, bad]), before)
        rotation = [{"id": "synthetic-prior", "domain": "education",
                     "layer": "api", "lang": "csharp", "stack": "custom",
                     "status": "independent"}]
        invalid = {**rotation[0], "id": "synthetic-invalid", "status": "void"}
        for fn in (domains_from_history, history_records, records):
            self.assertEqual(fn(rotation), fn(rotation + [invalid]))
        self.assertFalse(audit([exposure(1), exposure(2)], exposure(3))["allowed"])

    def test_gate_wiring_and_canonical_ledger(self):
        root = Path(__file__).resolve().parents[1]
        doc = (root / "references/answer-pattern-diversity.md").read_text()
        for i in range(1, 9):
            self.assertIn(f"APD-{i:02}", doc)
        for path in ("SKILL.md", "references/adaptive-learning.md",
                     "references/production-grade-question-design.md"):
            self.assertIn("answer-pattern-diversity.md", (root / path).read_text())
        mapping = (root / "references/competency-map.md").read_text()
        ids = [line.split("|")[1].strip() for line in mapping.splitlines()
               if line.startswith(("| SD", "| LD", "| AR"))]
        self.assertEqual(tuple(ids), COMPETENCY_IDS)
        ledger = (root.parents[1] / "ARCHITECTURE_STUDY_HISTORY.md").read_text()
        rows = [line.split("|")[1:-1] for line in ledger.splitlines()
                if line.startswith("| AC-")]
        for suffix, status in [("003", "independent"), ("004", "void")]:
            matches = [r for r in rows if r[0].strip() == f"AC-20261229-{suffix}"]
            self.assertEqual(len(matches), 1)
            row = [c.strip() for c in matches[0]]
            self.assertEqual(len(row), 17)
            self.assertIn(row[7], COMPETENCY_IDS)
            self.assertEqual(row[9], status)
            if status == "void":
                self.assertEqual(row[10:15], ["N/A"] * 5)
            else:
                self.assertEqual(row[10:13], ["SD3=4/3", "partial", "33.3"])


if __name__ == "__main__":
    unittest.main()
