"""Synthetic ownership/propagation regressions; no real EF, SQL Server or HTTP execution.
SQLite explicitly models token guards and server rotation, not native rowversion or
concurrent provider locking. Never writes study history.
"""
import sqlite3
import unittest
from pathlib import Path

from adaptive import COMPETENCY_IDS, grade_choice, replay, transition


class TokenOwnershipTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:", isolation_level=None)
        self.addCleanup(self.db.close)
        self.db.execute("CREATE TABLE product (id INTEGER PRIMARY KEY, price INTEGER, version INTEGER)")
        self.db.execute("INSERT INTO product VALUES (1, 100, 1)")

    def load(self):
        return self.db.execute("SELECT price, version FROM product WHERE id=1").fetchone()

    def guarded_write(self, expected, price):
        # Integer rotation is a stand-in for a server-generated next token.
        return self.db.execute(
            "UPDATE product SET price=?, version=version+1 WHERE id=1 AND version=?",
            (price, expected),
        ).rowcount

    def test_connected_tracking_requires_no_client_token(self):
        _, tracked = self.load()
        self.assertEqual(self.guarded_write(tracked, 120), 1)
        self.assertEqual(self.load(), (120, 2))

    def test_connected_tracking_detects_change_after_load(self):
        _, tracked = self.load()
        self.assertEqual(self.guarded_write(tracked, 120), 1)
        self.assertEqual(self.guarded_write(tracked, 130), 0)
        self.assertEqual(self.load(), (120, 2))

    def test_original_baseline_drops_prior_client_token(self):
        _, client_observed = self.load()
        self.guarded_write(client_observed, 120)
        _, newly_tracked = self.load()
        self.assertNotEqual(client_observed, newly_tracked)
        self.assertEqual(self.guarded_write(newly_tracked, 130), 1)
        self.assertEqual(self.load(), (130, 3))

    def test_expected_original_value_rejects_stale_client(self):
        _, client_observed = self.load()
        self.guarded_write(client_observed, 120)
        self.assertEqual(self.guarded_write(client_observed, 130), 0)
        self.assertEqual(self.load(), (120, 2))

    def test_precompare_then_native_guard_is_equivalent_in_scope(self):
        _, supplied = self.load()
        _, tracked = self.load()
        self.assertEqual(supplied, tracked)
        # A competing change after the comparison is caught by the write guard.
        self.guarded_write(tracked, 120)
        self.assertEqual(self.guarded_write(tracked, 130), 0)
        self.assertEqual(self.load(), (120, 2))

    def test_server_rotates_next_token_not_client(self):
        _, observed = self.load()
        self.assertEqual(self.guarded_write(observed, 120), 1)
        _, refreshed = self.load()
        self.assertNotEqual(refreshed, observed)
        self.assertEqual(self.guarded_write(observed, 130), 0)
        self.assertEqual(self.guarded_write(refreshed, 130), 1)

    def test_application_managed_stamp_preserves_expected_and_rotates(self):
        # Represent distinct application-managed stamps with opaque strings.
        self.db.execute("CREATE TABLE stamp_edit (id INTEGER PRIMARY KEY, price INTEGER, stamp TEXT)")
        self.db.execute("INSERT INTO stamp_edit VALUES (1, 100, 'old')")
        update = "UPDATE stamp_edit SET price=?, stamp=? WHERE id=1 AND stamp=?"
        self.assertEqual(self.db.execute(update, (120, "server-next", "old")).rowcount, 1)
        self.assertEqual(self.db.execute(update, (130, "server-other", "old")).rowcount, 0)
        self.assertEqual(self.db.execute("SELECT price,stamp FROM stamp_edit").fetchone(),
                         (120, "server-next"))

    def test_bulk_bypass_without_rotation_breaks_expected_state(self):
        _, expected = self.load()
        self.db.execute("UPDATE product SET price=120 WHERE id=1")
        # Deliberately defective app-managed writer has not rotated its token.
        self.assertEqual(self.guarded_write(expected, 130), 1)

    def test_business_predicate_without_expected_token(self):
        self.db.execute("CREATE TABLE inventory (id INTEGER PRIMARY KEY, qty INTEGER)")
        self.db.execute("INSERT INTO inventory VALUES (1, 2)")
        sql = "UPDATE inventory SET qty=qty-2 WHERE id=1 AND qty>=2"
        self.assertEqual(self.db.execute(sql).rowcount, 1)
        self.assertEqual(self.db.execute(sql).rowcount, 0)

    def test_header_precheck_alone_does_not_guard_write(self):
        # Models a concrete validator already decoded/validated by HTTP layer;
        # not an RFC parser or HTTP-server test.
        _, expected = self.load()
        self.assertEqual(expected, self.load()[1])
        self.guarded_write(expected, 120)
        self.assertEqual(self.guarded_write(expected, 130), 0)
        self.assertEqual(self.db.execute("UPDATE product SET price=130 WHERE id=1").rowcount, 1)
        self.assertEqual(self.load()[0], 130)

    def test_commit_owns_success_and_new_token(self):
        self.db.execute("BEGIN")
        self.assertEqual(self.guarded_write(1, 120), 1)
        self.db.execute("ROLLBACK")
        self.assertEqual(self.load(), (100, 1))

    def test_historical_key_and_score_remain(self):
        result = grade_choice("single", list("ABCD"), ["D"], ["A"])
        self.assertEqual((result["verdict"], result["score_percent"]), ("incorrect", 0))
        t = transition(1, result["verdict"], "independent", "2026-12-27")
        self.assertEqual((t["after"], t["due_date"]), (1, "2026-12-28"))
        self.assertEqual(grade_choice("single", list("ABCD"), ["D"], ["D"])["score_percent"], 100)

    def test_no_duplicate_transition_or_other_competency_changes(self):
        row = dict(question_id="AC-20261227-009", attempt_id="1",
                   status="independent", primary_id="SD2", override=1,
                   dimensions={"SD2":"incorrect"}, date="2026-12-27")
        retry = dict(row, attempt_id="2", status="retry", dimensions={"SD2":"correct"})
        state = replay([row])
        self.assertEqual(replay([row, retry, row]), state)
        self.assertEqual((state["SD2"]["difficulty"], state["SD2"]["count"]), (1, 1))
        self.assertEqual(set(state), set(COMPETENCY_IDS))
        self.assertEqual(len(state), 15)
        self.assertTrue(all(state[c]["count"] == 0 for c in state if c != "SD2"))

    def test_gate_integration_and_previous_regressions(self):
        root = Path(__file__).resolve().parents[1]
        for name in ("SKILL.md", "references/modern-persistence-practice.md",
                     "references/problem-solution-alignment.md",
                     "references/production-grade-question-design.md",
                     "references/api-contract-design.md"):
            content = (root / name).read_text(encoding="utf-8")
            self.assertIn("Concurrency Token Ownership & Propagation Gate", content)
        for name in ("SKILL.md", "references/modern-persistence-practice.md",
                     "references/problem-solution-alignment.md",
                     "references/production-grade-question-design.md"):
            content = (root / name).read_text(encoding="utf-8")
            self.assertIn("EF Core Idiomatic Concurrency Gate", content)
            self.assertIn("Affected Rows Semantic Validation", content)
        align = (root / "references/problem-solution-alignment.md").read_text(encoding="utf-8")
        for case in ("AC-20261227-006", "AC-20261227-008", "AC-20261227-009"):
            self.assertIn(case, align)


if __name__ == "__main__":
    unittest.main()
