"""Read-only scenario rotation; independent of competency selection and scoring."""
import argparse
from collections import Counter
import json
import sys
import unittest

WEIGHTS = {
    "infrastructure": 15, "fintech": 15, "ecommerce": 10, "fnb": 10,
    "healthcare": 10, "logistics": 10, "social": 10, "enterprise": 10,
    "education": 5, "iot": 5,
}
UNKNOWN = "unknown"


def domains_from_history(history):
    if not isinstance(history, list):
        raise ValueError("history must be a list of ordered question records")
    by_id = {}
    for row in history:
        if not isinstance(row, dict):
            raise ValueError("invalid history record")
        # Match the documented non-void issue sequence and other rotation helpers.
        if row.get("status") in ("void", "retry", "walkthrough"):
            continue
        qid, domain = row.get("id"), row.get("domain", UNKNOWN)
        if not isinstance(qid, str) or not qid.strip():
            raise ValueError("question ID required")
        if not isinstance(domain, str) or domain not in (*WEIGHTS, UNKNOWN):
            raise ValueError("invalid domain")
        if qid not in by_id or by_id[qid] == UNKNOWN:
            by_id[qid] = domain
        elif domain != UNKNOWN and by_id[qid] != domain:
            raise ValueError("conflicting domains for question ID")
    return list(by_id.values())


def choose_domain(history, candidates=None, review_domain=None, explicit_domain=None):
    sequence = domains_from_history(history)
    if candidates is None:
        candidates = list(WEIGHTS)
    if not isinstance(candidates, list) or any(
        not isinstance(d, str) or d not in WEIGHTS for d in candidates
    ):
        raise ValueError("candidates must be a list of known domain IDs")
    eligible = set(candidates)
    if review_domain is not None and review_domain not in (*WEIGHTS, UNKNOWN):
        raise ValueError("invalid review domain")
    if explicit_domain is not None and explicit_domain not in WEIGHTS:
        raise ValueError("invalid explicit domain")

    counts = Counter(d for d in sequence if d != UNKNOWN)
    known = sum(counts.values())
    window = sequence[-9:]
    distinct = set(window) - {UNKNOWN}

    def outcome(selected, reason):
        projected = distinct | ({selected} if selected else set())
        return {
            "domain": selected, "reason": reason,
            "known_count": known, "unknown_count": sequence.count(UNKNOWN),
            "known_counts": {d: counts[d] for d in sorted(WEIGHTS)},
            "projected_rolling_known_breadth": len(projected),
            "rolling_window_size": len(window) + int(selected is not None),
        }

    if explicit_domain is not None:
        if explicit_domain not in eligible:
            return outcome(None, "explicit_domain_infeasible")
        return outcome(explicit_domain, "explicit_override")
    if sequence:
        eligible.discard(sequence[-1])
    # Integer arithmetic avoids floating point boundary errors.
    if "fnb" in window or 10 * (counts["fnb"] + 1) > known + 1:
        eligible.discard("fnb")
    if not eligible:
        return outcome(None, "expand_candidates")
    reason = "weighted_deficit"
    if len(distinct) < 6 and eligible - distinct:
        eligible -= distinct
        reason = "rolling_breadth"
    if review_domain in eligible and eligible - {review_domain}:
        eligible.remove(review_domain)
        reason += "+review_variation"
    selected = min(eligible, key=lambda d: (
        -(WEIGHTS[d] * (known + 1) - 100 * counts[d]), d
    ))
    return outcome(selected, reason)


class RotationTests(unittest.TestCase):
    def test_weights(self):
        self.assertEqual(len(WEIGHTS), 10)
        self.assertEqual(sum(WEIGHTS.values()), 100)

    def test_unrestricted_long_run(self):
        history = []
        for i in range(500):
            d = choose_domain(history)["domain"]
            self.assertIsNotNone(d)
            if history:
                self.assertNotEqual(d, history[-1]["domain"])
            history.append({"id": str(i), "domain": d})
            if len(history) >= 10:
                recent = [x["domain"] for x in history[-10:]]
                self.assertGreaterEqual(len(set(recent)), 6)
                self.assertLessEqual(recent.count("fnb"), 1)
        counts = Counter(x["domain"] for x in history)
        for d, weight in WEIGHTS.items():
            self.assertLessEqual(abs(counts[d] / 5 - weight), 2)

    def test_legacy_and_duplicates(self):
        history = [{"id": "a"}, {"id": "b", "domain": "fnb"},
                   {"id": "a", "domain": "fintech"},
                   {"id": "b", "domain": "fnb"}, {"id": "c"}]
        result = choose_domain(history)
        self.assertEqual((result["known_count"], result["unknown_count"]), (2, 1))
        self.assertNotEqual(result["domain"], "fnb")
        with self.assertRaises(ValueError):
            domains_from_history([{"id": "x", "domain": "iot"},
                                  {"id": "x", "domain": "social"}])

    def test_explicit_and_infeasible(self):
        h = [{"id": "a", "domain": "fnb"}]
        self.assertEqual(choose_domain(h, explicit_domain="fnb")["domain"], "fnb")
        self.assertIsNone(choose_domain(h, ["fnb"])["domain"])
        self.assertIsNone(choose_domain(h, ["iot"], explicit_domain="fnb")["domain"])
        self.assertIsNone(choose_domain([], [])["domain"])

    def test_review_breadth_and_override_recovery(self):
        h = [{"id": "a", "domain": "fintech"}]
        self.assertEqual(choose_domain(h, ["infrastructure", "education"],
                                       review_domain="infrastructure")["domain"], "education")
        h = [{"id": str(i), "domain": "fnb"} for i in range(3)]
        self.assertNotEqual(choose_domain(h)["domain"], "fnb")
        self.assertEqual(choose_domain([], ["fintech", "infrastructure"])["domain"], "fintech")

    def test_invalid(self):
        with self.assertRaises(ValueError):
            choose_domain([], ["not-a-domain"])
        with self.assertRaises(ValueError):
            choose_domain([{"domain": "iot"}])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        unittest.main(argv=[sys.argv[0]])
        return
    try:
        request = json.load(sys.stdin)
        print(json.dumps(choose_domain(**request), ensure_ascii=False))
    except (ValueError, TypeError, KeyError) as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
