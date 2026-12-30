"""Synthetic regression tests only; never place real learner questions or keys here."""
import copy
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from learning_state import apd, choose, reconcile, replay, score, validate, IDS


def record(n=1, competency="AF01", verdict="correct", level=3, **kwargs):
    row = {"question_id": f"AIC-20260101-{n:03}", "attempt_id": "A1",
           "date": "2026-01-01", "competency": competency, "issued_level": level,
           "override": False, "selection": "breadth", "domain": "education", "method": "calculation",
           "status": "independent", "score": {"correct": "1", "partial": "1/3", "incorrect": "0"}[verdict],
           "verdict": verdict, "minutes": None, "lesson": "Synthetic fixture"}
    row.update(kwargs)
    return row


def ledger(*rows):
    return {"schema_version": 1, "records": list(rows)}


def pending(row, before=None):
    return {"before": before, "after": row}


class TestAIState(unittest.TestCase):
    def test_start(self):
        state = replay(ledger())["states"]
        self.assertEqual(len(state), 20)
        self.assertTrue(all(state[c]["level"] == 3 for c in IDS))
        self.assertEqual(choose(ledger(), "2026-01-01")["competency"], "AF01")

    def test_score(self):
        self.assertEqual(score(5, "ACE", "ACcB"), {"score": "1/3", "verdict": "partial"})
        self.assertEqual(score(4, "AC", "ca")["verdict"], "correct")
        self.assertEqual(score(4, "AC", "BD")["score"], "0")
        self.assertEqual(score(4, "AC", [])["verdict"], "incorrect")
        with self.assertRaises(ValueError):
            score(4, "AC", "E")

    def test_track_and_spacing(self):
        l = ledger(record())
        self.assertEqual(choose(l, "2026-01-02")["competency"], "AS01")
        due = choose(l, "2026-01-08")
        self.assertEqual((due["competency"], due["level"], due["selection"]), ("AF01", 4, "due"))

    def test_remediation_one_only(self):
        a = record(verdict="incorrect")
        self.assertEqual(choose(ledger(a), "2026-01-01")["selection"], "remediation")
        b = record(2, verdict="incorrect", level=2, selection="remediation")
        self.assertEqual(choose(ledger(a, b), "2026-01-01")["selection"], "breadth")

    def test_partial_and_non_independent(self):
        a = record(verdict="partial")
        b = record(2, status="assisted")
        c = record(3, status="retry")
        state = replay(ledger(a,b,c))["states"]["AF01"]
        self.assertEqual((state["level"], state["count"], state["due"]), (3, 1, "2026-01-04"))

    def test_bounds_and_override(self):
        a = record(level=10, override=True)
        b = record(2, "AS02", "incorrect", level=1, override=True)
        s = replay(ledger(a,b))["states"]
        self.assertEqual((s["AF01"]["level"],s["AS02"]["level"],s["AS01"]["level"]), (10,1,3))

    def test_pending_and_idempotency(self):
        a,b = record(), record(2, level=4)
        merged = reconcile(ledger(), [pending(a), pending(b)])
        self.assertEqual(replay(merged)["states"]["AF01"]["level"], 5)
        self.assertEqual(reconcile(merged,[pending(a),pending(b)]), merged)

    def test_void_replay(self):
        a,b = record(level=10, override=True), record(2, level=10, verdict="incorrect")
        void = dict(a, status="void", score=None, verdict=None, lesson="Synthetic void")
        corrected = reconcile(ledger(a,b), [pending(void,a)])
        self.assertEqual(replay(corrected)["states"]["AF01"]["level"], 2)
        with self.assertRaises(ValueError):
            reconcile(corrected,[pending(a)])

    def test_conflicting_correction_no_mutation(self):
        a = record()
        l = ledger(a)
        snapshot = copy.deepcopy(l)
        revised = dict(a, lesson="Concurrent revision")
        after = dict(a, status="void", score=None, verdict=None)
        with self.assertRaises(ValueError):
            reconcile(ledger(revised), [pending(after,a)])
        self.assertEqual(l, snapshot)
        with self.assertRaises(ValueError):
            reconcile(ledger(), [pending(after,a)])

    def test_duplicate_independent_and_invalid_metadata(self):
        a=record()
        with self.assertRaises(ValueError):
            validate(ledger(a, dict(a, attempt_id="A2")))
        for bad in (dict(a, competency="AF99"),dict(a, issued_level=11),dict(a, score="2/2"), dict(a, verdict="partial"),dict(a, answer_key="ABC")):
            with self.assertRaises(ValueError):
                validate(ledger(bad))

    def test_apd_and_gaps(self):
        a={"n":4,"key":"AC"}
        b={"n":5,"key":"BD"}
        c={"n":6,"key":"ACE"}
        self.assertTrue(apd([a,b],a)["blocked"])
        self.assertFalse(apd([a,b],c)["blocked"])
        self.assertFalse(apd([a,None],b)["blocked"])
        self.assertTrue(apd([a,None],b)["avoid_known_neighbor"])
        self.assertEqual(apd([a]*12,c)["exposures"]["A"],10)
        self.assertEqual(apd([a]*12,c)["exposures"]["E"],1)
        self.assertEqual(apd([a,b],a)["repeated_masks"],1)

    def test_apd_invalid_shape(self):
        for bad in ({"n":4,"key":"A"},{"n":4,"key":"ABCD"},{"n":7,"key":"ABC"}):
            with self.assertRaises(ValueError):
                apd([],bad)


if __name__ == "__main__":
    unittest.main()
