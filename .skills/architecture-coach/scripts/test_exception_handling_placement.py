"""Synthetic EH placement/atomicity checks, not EF/provider/HTTP integration tests.

SQLite models a relational unique marker and rollback in an ordered losing
delivery; typed Python failures model the classification boundary. No network,
actual parallel EF contexts, or study history writes.
"""
import sqlite3
import unittest
from pathlib import Path

from adaptive import COMPETENCY_IDS, grade_choice, replay, transition


class DuplicateEvent(Exception):
    pass


class TechnicalFailure(Exception):
    pass


def classify(error, *, same_constraint, winner_durably_applied):
    # The two booleans stand in for provider/operation-specific inspected facts.
    if same_constraint and winner_durably_applied:
        raise DuplicateEvent from error
    raise TechnicalFailure from error


def endpoint(save, *, catch_duplicate_at_service):
    def service():
        if not catch_duplicate_at_service:
            save()
            return
        try:
            save()
        except DuplicateEvent:
            return

    try:
        service()
        return 200
    except DuplicateEvent:
        return 200
    except TechnicalFailure:
        return 500


class ExceptionPlacementTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:", isolation_level=None)
        self.addCleanup(self.db.close)
        self.db.executescript("""
            CREATE TABLE orders (id INTEGER PRIMARY KEY, paid INTEGER NOT NULL CHECK(paid >= 0));
            CREATE TABLE processed_events (event_id TEXT PRIMARY KEY NOT NULL);
            INSERT INTO orders VALUES (1, 0);
        """)

    def state(self):
        return (self.db.execute("SELECT paid FROM orders WHERE id=1").fetchone()[0],
                self.db.execute("SELECT event_id FROM processed_events ORDER BY event_id").fetchall())

    def apply_event(self, event_id, amount):
        # Treat both deliveries as having passed their initial pre-check.
        self.db.execute("BEGIN")
        inserting_marker = False
        try:
            self.db.execute("UPDATE orders SET paid=paid+? WHERE id=1", (amount,))
            inserting_marker = True
            self.db.execute("INSERT INTO processed_events VALUES (?)", (event_id,))
            self.db.execute("COMMIT")
        except sqlite3.IntegrityError as error:
            self.db.execute("ROLLBACK")
            same_constraint = (inserting_marker and
                               error.sqlite_errorcode == sqlite3.SQLITE_CONSTRAINT_PRIMARYKEY)
            winner = bool(self.db.execute("SELECT 1 FROM processed_events WHERE event_id=?",
                                          (event_id,)).fetchone())
            classify(error, same_constraint=same_constraint, winner_durably_applied=winner)

    def test_ordinary_success_no_local_catch(self):
        self.assertEqual(endpoint(lambda: self.apply_event("x", 10),
                                  catch_duplicate_at_service=False), 200)
        self.assertEqual(self.state(), (10, [("x",)]))

    def test_duplicate_race_ordered_loser_atomic_rollback_both_placements(self):
        self.apply_event("x", 10)
        for placement in (False, True):
            with self.subTest(local_catch=placement):
                self.assertEqual(endpoint(lambda: self.apply_event("x", 10),
                                          catch_duplicate_at_service=placement), 200)
                self.assertEqual(self.state(), (10, [("x",)]))

    def test_unrelated_constraint_not_acknowledged_both_placements(self):
        for placement in (False, True):
            with self.subTest(local_catch=placement):
                self.assertEqual(endpoint(lambda: self.apply_event("x", -1),
                                          catch_duplicate_at_service=placement), 500)
                self.assertEqual(self.state(), (0, []))

    def test_unconfirmed_winner_is_not_success(self):
        def save():
            classify(RuntimeError("synthetic duplicate"), same_constraint=True,
                     winner_durably_applied=False)
        self.assertEqual(endpoint(save, catch_duplicate_at_service=False), 500)

    def test_other_unique_constraint_is_not_success(self):
        def save():
            classify(RuntimeError("synthetic unrelated unique violation"),
                     same_constraint=False, winner_durably_applied=True)
        self.assertEqual(endpoint(save, catch_duplicate_at_service=True), 500)

    def test_catch_all_success_is_not_equivalent(self):
        def broken_service():
            try:
                self.apply_event("x", -1)
            except (DuplicateEvent, TechnicalFailure):
                return 200
        self.assertEqual(broken_service(), 200)
        self.assertEqual(self.state(), (0, []))  # false ACK: no effect

    def test_without_unique_guard_duplicate_effect(self):
        self.db.executescript("DROP TABLE processed_events; CREATE TABLE processed_events(event_id TEXT)")
        self.apply_event("x", 10)
        self.apply_event("x", 10)
        self.assertEqual(self.state(), (20, [("x",), ("x",)]))

    def test_split_transaction_violates_atomicity(self):
        self.apply_event("x", 10)
        # Deliberate bug: first statement commits independently.
        self.db.execute("UPDATE orders SET paid=paid+10 WHERE id=1")
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO processed_events VALUES ('x')")
        self.assertEqual(self.state(), (20, [("x",)]))

    def test_explicit_commit_failure_is_not_save_success(self):
        # A deferred FK constraint makes a successful statement fail on commit.
        self.db.execute("PRAGMA foreign_keys=ON")
        self.db.execute("CREATE TABLE child (order_id INTEGER REFERENCES orders(id) DEFERRABLE INITIALLY DEFERRED)")
        def save_and_commit():
            self.db.execute("BEGIN")
            try:
                self.db.execute("UPDATE orders SET paid=10 WHERE id=1")
                self.db.execute("INSERT INTO child VALUES (999)")
                self.db.execute("COMMIT")
            except sqlite3.IntegrityError as error:
                self.db.execute("ROLLBACK")
                raise TechnicalFailure from error
        self.assertEqual(endpoint(save_and_commit, catch_duplicate_at_service=False), 500)
        self.assertEqual(self.state(), (0, []))


class HistoricalScoringTests(unittest.TestCase):
    def test_partial_score_and_single_replay(self):
        # Synthetic equivalent of the historical option classes, not a new attempt.
        result = grade_choice("multiple", list("ABCDEF"), list("BDE"), list("BDF"))
        self.assertEqual(result["raw_score"], "4/3")
        self.assertEqual(result["score_percent"], 33.3)
        self.assertEqual(result["verdict"], "partially correct")
        t = transition(4, result["verdict"], "independent", "2026-12-29")
        self.assertEqual((t["after"], t["due_date"]), (4, "2027-01-01"))
        first = dict(question_id="synthetic-prior", attempt_id="A1", primary_id="SD3",
                     status="independent", date="2026-12-26", dimensions={"SD3": "correct"})
        second = dict(question_id="synthetic-placement", attempt_id="A1", primary_id="SD3",
                      status="independent", date="2026-12-29", dimensions={"SD3": result["verdict"]})
        state = replay([first, second, second])
        self.assertEqual(len(COMPETENCY_IDS), 15)
        self.assertEqual((state["SD3"]["difficulty"], state["SD3"]["count"],
                          state["SD3"]["due_date"]), (4, 2, "2027-01-01"))
        self.assertEqual(state["LD4"]["difficulty"], 3)

    def test_gate_integrated_and_fixture_present(self):
        root = Path(__file__).resolve().parents[1]
        docs = {p: (root / p).read_text(encoding="utf-8") for p in (
            "SKILL.md", "references/production-grade-question-design.md",
            "references/problem-solution-alignment.md", "references/assessment.md",
            "references/modern-persistence-practice.md", "references/repository-evidence-catalog.md")}
        for key in docs:
            self.assertIn("exception", docs[key].lower())
        for n in range(1, 9):
            self.assertIn(f"EH-{n:02d}", docs["references/modern-persistence-practice.md"])
        for key in ("SKILL.md", "references/problem-solution-alignment.md",
                    "references/assessment.md", "references/production-grade-question-design.md"):
            self.assertIn("Exception Handling Placement Gate", docs[key])
        self.assertIn("AC-20261229-002", docs["references/problem-solution-alignment.md"])


if __name__ == "__main__":
    unittest.main()
