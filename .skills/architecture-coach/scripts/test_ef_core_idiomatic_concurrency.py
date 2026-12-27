"""Synthetic ordered-observation/score tests; not EF Core/PostgreSQL integration.
Run from the skill directory. No learner-history writes.
"""
import sqlite3
import unittest
from pathlib import Path

from adaptive import COMPETENCY_IDS, grade_choice, transition, replay


class IdiomaticConcurrencyTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:", isolation_level=None)
        self.addCleanup(self.db.close)
        self.db.execute("CREATE TABLE product (id INTEGER PRIMARY KEY, price INTEGER, version INTEGER)")
        self.db.execute("INSERT INTO product VALUES (1, 100, 5)")

    def read(self, identity=1):
        return self.db.execute("SELECT price, version FROM product WHERE id = ?", (identity,)).fetchone()

    def guarded_write(self, expected, price=120, identity=1):
        # Model the database predicate, not EF tracking or PostgreSQL locking.
        return self.db.execute(
            "UPDATE product SET price = ?, version = version + 1 WHERE id = ? AND version = ?",
            (price, identity, expected),
        ).rowcount

    def test_native_equivalent_expected_version_guard(self):
        initial = self.read()
        self.assertEqual(initial, (100, 5))
        self.assertEqual(self.guarded_write(initial[1]), 1)
        self.assertEqual(self.guarded_write(initial[1], price=130), 0)
        self.assertEqual(self.read(), (120, 6))

    def test_disconnected_expected_version_must_not_be_replaced(self):
        self.assertEqual(self.guarded_write(5), 1)
        self.assertEqual(self.guarded_write(5, price=130), 0)
        self.assertEqual(self.read(), (120, 6))
        # Counterfactual: current database version is not the stale client's version.
        self.assertEqual(self.guarded_write(self.read()[1], price=130), 1)

    def test_ordinary_contract_initial_absence(self):
        self.assertIsNone(self.read(999))
        self.assertEqual(self.guarded_write(5, identity=999), 0)

    def test_ordinary_contract_delete_after_load_is_conflict(self):
        original = self.read()[1]
        self.db.execute("DELETE FROM product WHERE id = 1")
        self.assertEqual(self.guarded_write(original), 0)
        self.assertIsNone(self.read())
        # Under ordinary contract, failed token-checked save is Conflict;
        # the count does not imply statement-time presence.

    def test_strict_contract_post_read_race(self):
        self.assertEqual(self.guarded_write(4), 0)
        self.assertEqual(self.read(), (100, 5))
        self.db.execute("DELETE FROM product WHERE id = 1")
        self.assertIsNone(self.read())

    def test_strict_contract_pre_read_race(self):
        self.assertIsNotNone(self.read())
        self.db.execute("DELETE FROM product WHERE id = 1")
        self.assertEqual(self.guarded_write(5), 0)
        self.assertIsNone(self.read())

    def test_equal_price_command_still_checks_token_when_version_rotated(self):
        self.assertEqual(self.guarded_write(5, price=100), 1)
        self.assertEqual(self.guarded_write(5, price=100), 0)
        self.assertEqual(self.read(), (100, 6))

    def test_success_requires_commit(self):
        self.db.execute("BEGIN")
        self.assertEqual(self.guarded_write(5), 1)
        self.db.execute("ROLLBACK")
        self.assertEqual(self.read(), (100, 5))

    def test_original_ac_20261227_008_grade_and_review_date(self):
        result = grade_choice("single", list("ABCD"), ["B"], ["C"])
        self.assertEqual((result["verdict"], result["score_percent"]), ("incorrect", 0))
        change = transition(2, result["verdict"], "independent", "2026-12-27")
        self.assertEqual((change["after"], change["due_date"]), (1, "2026-12-28"))
        self.assertEqual(grade_choice("single", list("ABCD"), ["B"], ["B"])["score_percent"], 100)

    def test_fixture_retry_does_not_change_replay_or_other_ids(self):
        original = dict(question_id="AC-20261227-008", attempt_id="1",
                        status="independent", primary_id="SD2",
                        dimensions={"SD2": "incorrect"}, override=2, date="2026-12-27")
        retry = dict(original, attempt_id="2", status="retry", dimensions={"SD2": "correct"})
        baseline = replay([original])
        self.assertEqual(replay([original, retry, original]), baseline)
        self.assertEqual((baseline["SD2"]["difficulty"], baseline["SD2"]["count"]), (1, 1))
        self.assertEqual(set(baseline), set(COMPETENCY_IDS))
        self.assertEqual(len(baseline), 15)
        self.assertTrue(all(baseline[c]["count"] == 0 for c in baseline if c != "SD2"))

    def test_gate_wired_without_replacing_affected_rows(self):
        skill = Path(__file__).resolve().parents[1]
        for path in ("SKILL.md", "references/modern-persistence-practice.md",
                     "references/problem-solution-alignment.md",
                     "references/production-grade-question-design.md"):
            content = (skill / path).read_text(encoding="utf-8")
            self.assertIn("EF Core Idiomatic Concurrency Gate", content)
            self.assertIn("Affected Rows Semantic Validation", content)
        align = (skill / "references/problem-solution-alignment.md").read_text(encoding="utf-8")
        self.assertIn("AC-20261227-006", align)
        self.assertIn("AC-20261227-008", align)


if __name__ == "__main__":
    unittest.main()
