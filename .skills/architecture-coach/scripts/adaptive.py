"""Read-only deterministic scoring and challenge-level transition for Architecture Coach."""
import argparse
from datetime import date, timedelta
from fractions import Fraction
import json
import sys
import unittest


def labels(values):
    if not isinstance(values, list) or not all(
        isinstance(value, str) and value.strip() for value in values
    ):
        raise ValueError("Supply a list of option labels")
    return {value.strip().upper() for value in values}


def grade_choice(kind, options, key, selected):
    offered, correct, chosen = labels(options), labels(key), labels(selected)
    if len(offered) != len(options) or not offered or not correct <= offered:
        raise ValueError("Invalid options or answer key")
    if not chosen or not chosen <= offered:
        raise ValueError("Clarify missing or unrecognized selections")
    if kind == "single":
        if len(offered) != 4 or len(correct) != 1 or len(chosen) != 1:
            raise ValueError("Single choice requires four options and exactly one selected/key option")
    elif kind == "multiple":
        if not (4 <= len(offered) <= 6 and 2 <= len(correct) < len(offered)):
            raise ValueError("Multiple choice requires 4–6 options, 2+ correct and a distractor")
    else:
        raise ValueError("Unsupported question type")
    tp, fp = len(chosen & correct), len(chosen - correct)
    fraction = max(Fraction(0), Fraction(tp - fp, len(correct)))
    verdict = ("correct" if chosen == correct else
               "partially correct" if fraction > 0 else "incorrect")
    return {"verdict": verdict, "raw_score": str(4 * fraction),
            "score_fraction": str(fraction), "score_percent": round(float(fraction * 100), 1),
            "tp": tp, "fp": fp, "required_count": len(correct),
            "selection_count": len(chosen), "count_mismatch": len(chosen) != len(correct)}


def grade_review_decision(options, key, selected, decision_key, decision):
    """Grade one structured, single-competency review after both parts are final."""
    decisions = {"approve", "request changes"}
    if not all(isinstance(v, str) and v.strip().lower() in decisions
               for v in (decision_key, decision)):
        raise ValueError("Decision must be Approve or Request Changes")
    offered, correct, chosen = labels(options), labels(key), labels(selected)
    if len(offered) != len(options) or not 6 <= len(offered) <= 10:
        raise ValueError("Review reasoning requires 6–10 distinct options")
    if len(correct) != len(key) or not correct or not correct < offered:
        raise ValueError("Review reasoning requires a nonempty key and at least one distractor")
    if not chosen <= offered:
        raise ValueError("Clarify unrecognized reasoning selections")
    # An explicitly finalized empty list is valid; a missing list is not.
    tp, fp = len(chosen & correct), len(chosen - correct)
    reasoning = max(Fraction(0), Fraction(tp - fp, len(correct)))
    decision_correct = decision.strip().lower() == decision_key.strip().lower()
    fraction = (Fraction(1, 4) if decision_correct else Fraction(0)) + Fraction(3, 4) * reasoning
    exact = decision_correct and chosen == correct
    verdict = "correct" if exact else "partially correct" if fraction > 0 else "incorrect"
    return {"verdict": verdict, "raw_score": str(4 * fraction),
            "score_fraction": str(fraction), "score_percent": round(float(fraction * 100), 1),
            "decision_correct": decision_correct, "reasoning_fraction": str(reasoning),
            "tp": tp, "fp": fp, "missed": len(correct - chosen)}


def transition(difficulty, verdict, status, local_date):
    if type(difficulty) is not int or not 1 <= difficulty <= 10:
        raise ValueError("Difficulty must be an integer in [1, 10]")
    today = date.fromisoformat(local_date)
    deltas = {"correct": (1, 7), "partially correct": (0, 3), "incorrect": (-1, 1)}
    excluded = {"assisted", "retry", "walkthrough", "skipped", "void", "unresolved"}
    if status in excluded or (status == "independent" and verdict == "N/A"):
        return {"before": difficulty, "after": difficulty, "applied": False,
                "due_date": None, "preserve_existing_due": True}
    if status != "independent" or verdict not in deltas:
        raise ValueError("Unsupported status or verdict")
    delta, days = deltas[verdict]
    return {"before": difficulty, "after": min(10, max(1, difficulty + delta)),
            "applied": True, "due_date": (today + timedelta(days=days)).isoformat(),
            "preserve_existing_due": False}


# Keep in sync with references/competency-map.md; regression checks verify the set.
COMPETENCY_IDS = tuple(
    [f"SD{i}" for i in range(1, 7)]
    + [f"LD{i}" for i in range(1, 5)]
    + [f"AR{i}" for i in range(1, 6)]
)
EXCLUDED_STATUSES = {"assisted", "retry", "walkthrough", "skipped", "void", "unresolved"}


def issue_guard(difficulty, proposed, override=None):
    """Validate the displayed level against restored state or a real explicit override."""
    for level in (difficulty, proposed, *(() if override is None else (override,))):
        if type(level) is not int or not 1 <= level <= 10:
            raise ValueError("Difficulty must be an integer in [1, 10]")
    expected = difficulty if override is None else override
    return {"allowed": proposed == expected, "expected": expected,
            "proposed": proposed, "explicit_override": override is not None}


def replay(attempts):
    """Rebuild derived state from ordered, normalized, already reconciled ledger rows."""
    if not isinstance(attempts, list):
        raise ValueError("Supply ordered attempt records")
    state = {cid: {"difficulty": 3, "count": 0, "last_result": None,
                   "last_date": None, "due_date": None} for cid in COMPETENCY_IDS}
    seen, independent_questions = {}, set()
    for row in attempts:
        if not isinstance(row, dict):
            raise ValueError("Invalid attempt record")
        question, attempt = row["question_id"], row["attempt_id"]
        if not all(isinstance(v, str) and v.strip() for v in (question, attempt)):
            raise ValueError("Question and attempt IDs are required")
        key = (question, attempt)
        if key in seen:
            if seen[key] != row:
                raise ValueError("Conflicting attempt copies; reconcile original row before replay")
            continue
        seen[key] = row
        status = row["status"]
        if status in EXCLUDED_STATUSES:
            continue
        if status != "independent":
            raise ValueError("Unsupported status")
        primary, dimensions = row["primary_id"], row["dimensions"]
        if primary not in state or not isinstance(dimensions, dict) or primary not in dimensions:
            raise ValueError("Invalid primary competency or dimensions")
        if not set(dimensions) <= set(state):
            raise ValueError("Unknown competency ID")
        override = row.get("override")
        if override is not None:
            issue_guard(state[primary]["difficulty"], override, override)
        # Calculate before updating; the primary override never changes secondary levels.
        changes = {}
        for cid, verdict in dimensions.items():
            current = state[cid]
            before = override if cid == primary and override is not None else current["difficulty"]
            t = transition(before, verdict, status, row["date"])
            if t["applied"]:
                changes[cid] = {"difficulty": t["after"], "count": current["count"] + 1,
                                "last_result": verdict, "last_date": row["date"],
                                "due_date": t["due_date"]}
        if not changes:
            continue
        if question in independent_questions:
            raise ValueError("Multiple scored independent attempts for the same question")
        independent_questions.add(question)
        state.update(changes)
    return state


class ProtocolTests(unittest.TestCase):
    def test_single(self):
        opts = ["A", "B", "C", "D"]
        self.assertEqual(grade_choice("single", opts, ["B"], ["b"])["score_percent"], 100)
        self.assertEqual(grade_choice("single", opts, ["B"], ["C"])["verdict"], "incorrect")
        with self.assertRaises(ValueError):
            grade_choice("single", opts, ["B"], ["B", "C"])

    def test_multiple(self):
        opts, key = ["A", "B", "C", "D"], ["A", "C", "D"]
        p = grade_choice("multiple", opts, key, ["a", "C", "B", "a"])
        self.assertEqual((p["raw_score"], p["score_percent"], p["verdict"]),
                         ("4/3", 33.3, "partially correct"))
        self.assertEqual(grade_choice("multiple", opts, key, ["B"])["score_percent"], 0)
        self.assertEqual(grade_choice("multiple", opts, key, key)["verdict"], "correct")
        self.assertTrue(grade_choice("multiple", opts, key, ["A"])["count_mismatch"])
        with self.assertRaises(ValueError):
            grade_choice("multiple", opts, key, ["X"])

    def test_progression(self):
        levels = {"SD3": 3, "LD2": 3}
        for verdict, expected in [("correct", 4), ("incorrect", 3), ("partially correct", 3)]:
            levels["SD3"] = transition(levels["SD3"], verdict, "independent", "2026-12-22")["after"]
            self.assertEqual(levels, {"SD3": expected, "LD2": 3})

    def test_boundary_and_due_dates(self):
        for level, verdict, result, due in [
            (10, "correct", 10, "2027-01-05"),
            (1, "incorrect", 1, "2026-12-30"),
            (5, "partially correct", 5, "2027-01-01"),
        ]:
            t = transition(level, verdict, "independent", "2026-12-29")
            self.assertEqual((t["after"], t["due_date"]), (result, due))

    def test_excluded_attempts(self):
        for status in ("assisted", "retry", "walkthrough", "skipped", "void", "unresolved"):
            t = transition(5, "correct", status, "2026-12-22")
            self.assertEqual((t["after"], t["applied"], t["preserve_existing_due"]), (5, False, True))
        self.assertFalse(transition(5, "N/A", "independent", "2026-12-22")["applied"])

    def test_independent_case_dimensions(self):
        ar1 = transition(5, "correct", "independent", "2026-12-22")
        ar3 = transition(7, "incorrect", "independent", "2026-12-22")
        self.assertEqual((ar1["after"], ar3["after"]), (6, 6))

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            transition(0, "correct", "independent", "2026-12-22")
        with self.assertRaises(ValueError):
            transition(4, "unknown", "independent", "2026-12-22")


class AlignmentRegressionTests(unittest.TestCase):
    @staticmethod
    def row(question, verdict="correct", status="independent", **extra):
        return {"question_id": question, "attempt_id": "A1", "primary_id": "SD2",
                "status": status, "date": "2026-12-25",
                "dimensions": {"SD2": verdict}, **extra}

    def test_ef_core_void_restores_prior_state_and_blocks_wrong_level(self):
        wrong = self.row("prior", "incorrect")
        misleading = self.row("AC-20261225-003", "incorrect")
        temporarily_graded = replay([wrong, misleading])
        self.assertEqual(temporarily_graded["SD2"]["difficulty"], 1)
        restored = replay([wrong, {**misleading, "status": "void"}])
        self.assertEqual(restored["SD2"],
                         {"difficulty": 2, "count": 1, "last_result": "incorrect",
                          "last_date": "2026-12-25", "due_date": "2026-12-26"})
        self.assertFalse(issue_guard(restored["SD2"]["difficulty"], 3)["allowed"])
        self.assertTrue(issue_guard(restored["SD2"]["difficulty"], 2)["allowed"])
        self.assertEqual(restored["LD2"]["difficulty"], 3)
        self.assertEqual(len(restored), 15)

    def test_void_replays_later_independent_evidence_once(self):
        prior = self.row("prior", "incorrect")
        invalid = self.row("invalid", status="void")
        later = {**self.row("later"), "date": "2026-12-27"}
        state = replay([prior, invalid, later, later])
        self.assertEqual(state["SD2"],
                         {"difficulty": 3, "count": 2, "last_result": "correct",
                          "last_date": "2026-12-27", "due_date": "2027-01-03"})

    def test_pending_batch_replay_is_stable_after_sync(self):
        saved = self.row("synthetic-saved", "incorrect")
        pending1 = {**self.row("synthetic-pending-1"), "date": "2026-12-26"}
        pending2 = {**self.row("synthetic-pending-2"), "date": "2026-12-27"}
        before_sync = replay([saved, pending1, pending2])
        self.assertEqual(before_sync["SD2"],
                         {"difficulty": 4, "count": 3, "last_result": "correct",
                          "last_date": "2026-12-27", "due_date": "2027-01-03"})
        self.assertTrue(issue_guard(before_sync["SD2"]["difficulty"], 4)["allowed"])
        # Fresh master already contains the first pending attempt; a stale local
        # checkpoint may repeat it, but it must never advance the level twice.
        self.assertEqual(replay([saved, pending1, pending1, pending2]), before_sync)
        self.assertEqual(replay([saved, pending1, pending2, pending1, pending2]), before_sync)
        self.assertEqual(len(before_sync), 15)

    def test_pending_void_requires_reconciliation_before_replay(self):
        saved = self.row("synthetic-saved", "incorrect")
        original = self.row("synthetic-pending")
        corrected = {**original, "status": "void"}
        later = self.row("synthetic-later")
        with self.assertRaises(ValueError):
            replay([saved, original, corrected, later])
        effective = replay([saved, corrected, later])
        self.assertEqual((effective["SD2"]["difficulty"], effective["SD2"]["count"]), (3, 2))
        self.assertEqual(replay([saved, corrected, later, corrected, later]), effective)

    def test_void_at_bounds_is_not_inverse_delta(self):
        for boundary, verdict in [(1, "incorrect"), (10, "correct")]:
            prior = self.row("prior", verdict, override=boundary)
            invalid = self.row("invalid", verdict, status="void")
            self.assertEqual(replay([prior, invalid]), replay([prior]))
            self.assertEqual(replay([prior, invalid])["SD2"]["difficulty"], boundary)

    def test_void_multi_dimension_and_explicit_override(self):
        prior = {**self.row("prior"), "dimensions": {"SD2": "correct", "AR1": "incorrect"},
                 "override": 6}
        invalid = {**self.row("invalid", status="void"),
                   "dimensions": {"SD2": "incorrect", "AR1": "correct"}, "override": 9}
        state = replay([prior, invalid])
        self.assertEqual(state["SD2"]["difficulty"], 7)
        self.assertEqual(state["AR1"]["difficulty"], 2)
        self.assertEqual(state["AR1"]["count"], 1)
        self.assertTrue(issue_guard(7, 4, 4)["allowed"])
        self.assertFalse(issue_guard(7, 7, 4)["allowed"])
        with self.assertRaises(ValueError):
            issue_guard(7, True)

    def test_replay_rejects_unreconciled_corrections_and_duplicate_independence(self):
        original = self.row("original")
        with self.assertRaises(ValueError):
            replay([original, {**original, "status": "void"}])
        with self.assertRaises(ValueError):
            replay([original, {**original, "attempt_id": "A2"}])

    def test_api_contract_regrade_corrects_original_attempt_and_due_date(self):
        original = {"question_id": "AC-20261226-004", "attempt_id": "A1",
                    "primary_id": "LD2", "status": "independent",
                    "date": "2026-12-26", "dimensions": {"LD2": "incorrect"}}
        corrected = {**original, "dimensions": {"LD2": "partially correct"}}
        before = replay([original])
        self.assertEqual((before["LD2"]["difficulty"], before["LD2"]["due_date"]),
                         (2, "2026-12-27"))
        after = replay([corrected, corrected])
        self.assertEqual(after["LD2"],
                         {"difficulty": 3, "count": 1, "last_result": "partially correct",
                          "last_date": "2026-12-26", "due_date": "2026-12-29"})
        self.assertTrue(issue_guard(after["LD2"]["difficulty"], 3)["allowed"])
        self.assertFalse(issue_guard(after["LD2"]["difficulty"], 2)["allowed"])
        with self.assertRaises(ValueError):
            replay([original, corrected])

    def test_api_contract_regrade_replays_later_evidence_preserving_other_ids(self):
        original = {"question_id": "AC-20261226-004", "attempt_id": "A1",
                    "primary_id": "LD2", "status": "independent",
                    "date": "2026-12-26", "dimensions": {"LD2": "incorrect"}}
        corrected = {**original, "dimensions": {"LD2": "partially correct"}}
        later = {**original, "question_id": "synthetic-later", "date": "2026-12-28",
                 "dimensions": {"LD2": "correct"}}
        unrelated = self.row("synthetic-unrelated")
        before = replay([original, unrelated, later])
        after = replay([corrected, unrelated, later])
        self.assertEqual((before["LD2"]["difficulty"], after["LD2"]["difficulty"]), (3, 4))
        self.assertEqual((after["LD2"]["count"], after["LD2"]["due_date"]),
                         (2, "2027-01-04"))
        self.assertEqual({k: v for k, v in before.items() if k != "LD2"},
                         {k: v for k, v in after.items() if k != "LD2"})
        self.assertEqual(len(after), 15)

    def test_api_contract_void_does_not_invent_a_grade(self):
        invalid = {"question_id": "AC-20261226-004", "attempt_id": "A1",
                   "primary_id": "LD2", "status": "void",
                   "date": "2026-12-26", "dimensions": {"LD2": "incorrect"}}
        self.assertEqual(replay([invalid]), replay([]))

    def test_exclusions_preserve_due_count_and_initial_level(self):
        first = self.row("first")
        excluded = [self.row(status, status=status) for status in EXCLUDED_STATUSES]
        excluded.append(self.row("na", verdict="N/A"))
        self.assertEqual(replay([first, *excluded]), replay([first]))
        self.assertEqual(replay([self.row("void-only", status="void")]), replay([]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        unittest.main(argv=[sys.argv[0]])
        return
    try:
        request = json.load(sys.stdin)
        action = request["action"]
        if action == "choice":
            result = grade_choice(request["type"], request["options"], request["key"], request["selected"])
        elif action == "review_decision":
            result = grade_review_decision(request["options"], request["key"], request["selected"],
                                           request["decision_key"], request["decision"])
        elif action == "transition":
            result = transition(request["difficulty"], request["verdict"], request["status"], request["date"])
        elif action == "replay":
            result = replay(request["attempts"])
        elif action == "issue_guard":
            result = issue_guard(request["difficulty"], request["proposed"], request.get("override"))
        else:
            raise ValueError("Unsupported action")
        print(json.dumps(result, ensure_ascii=False))
    except (ValueError, TypeError, KeyError) as exc:
        print(json.dumps({"error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
