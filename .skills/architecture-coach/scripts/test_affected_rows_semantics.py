"""Synthetic regression fixtures for the affected-rows quality gate.

SQLite illustrates predicate/count ambiguity and ordered observations only.
No PostgreSQL isolation/concurrency, ORM, or production integration claim.
Run directly from the skill directory; never writes the learner ledger.
"""
import sqlite3
import unittest

from adaptive import grade_choice, transition, COMPETENCY_IDS


class AffectedRowsSemanticsTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:", isolation_level=None)
        self.addCleanup(self.db.close)
        self.db.execute(
            "CREATE TABLE products (id INTEGER PRIMARY KEY, price INTEGER NOT NULL, "
            "version INTEGER NOT NULL, stock INTEGER NOT NULL CHECK(stock >= 0))"
        )
        self.db.execute("INSERT INTO products VALUES (1, 100000, 5, 2)")

    def update(self, product_id=1, version=5, price=120000, minimum_stock=0):
        return self.db.execute(
            "UPDATE products SET price = ?, version = version + 1 "
            "WHERE id = ? AND version = ? AND stock >= ?",
            (price, product_id, version, minimum_stock),
        ).rowcount

    def read(self, product_id=1):
        return self.db.execute(
            "SELECT price, version, stock FROM products WHERE id = ?", (product_id,)
        ).fetchone()

    def test_original_scoped_version_guard(self):
        self.assertEqual(self.update(), 1)
        self.assertEqual(self.update(price=130000), 0)
        self.assertEqual(self.read(), (120000, 6, 2))

    def test_unknown_identity_same_zero(self):
        self.assertEqual(self.update(product_id=999), 0)
        self.assertIsNone(self.read(999))

    def test_business_guard_same_zero_with_matching_version(self):
        self.assertEqual(self.update(minimum_stock=3), 0)
        self.assertEqual(self.read(), (100000, 5, 2))

    def test_multiple_predicates_can_fail(self):
        self.assertEqual(self.update(version=4, minimum_stock=3), 0)
        self.assertEqual(self.read(), (100000, 5, 2))

    def test_ordered_delete_between_update_and_lookup(self):
        # Model the observations, not real concurrent PostgreSQL execution.
        self.assertEqual(self.update(version=4), 0)
        self.assertIsNotNone(self.read())
        self.db.execute("DELETE FROM products WHERE id = 1")
        self.assertIsNone(self.read())

    def test_ordered_recreate_between_update_and_lookup(self):
        self.db.execute("DELETE FROM products WHERE id = 1")
        self.assertEqual(self.update(), 0)
        self.assertIsNone(self.read())
        self.db.execute("INSERT INTO products VALUES (1, 90000, 5, 2)")
        self.assertEqual(self.read(), (90000, 5, 2))

    def test_count_does_not_prove_commit(self):
        self.db.execute("BEGIN")
        self.assertEqual(self.update(), 1)
        self.db.execute("ROLLBACK")
        self.assertEqual(self.read(), (100000, 5, 2))

    def test_original_key_and_adaptive_transition_preserved(self):
        result = grade_choice("single", list("ABCD"), ["C"], ["B"])
        self.assertEqual(result["verdict"], "incorrect")
        self.assertEqual(result["score_percent"], 0)
        self.assertEqual(
            transition(2, result["verdict"], "independent", "2026-12-27")["after"], 1
        )
        self.assertEqual(len(COMPETENCY_IDS), 15)
        self.assertEqual(grade_choice("single", list("ABCD"), ["C"], ["C"])["score_percent"], 100)


if __name__ == "__main__":
    unittest.main()
