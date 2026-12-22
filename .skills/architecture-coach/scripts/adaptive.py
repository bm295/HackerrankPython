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
        elif action == "transition":
            result = transition(request["difficulty"], request["verdict"], request["status"], request["date"])
        else:
            raise ValueError("Unsupported action")
        print(json.dumps(result, ensure_ascii=False))
    except (ValueError, TypeError, KeyError) as exc:
        print(json.dumps({"error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
