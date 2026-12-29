"""Private, read-only answer-shape audit; no persistence or grading."""
from collections import Counter
import json
import sys


def shape(record, *, candidate=False):
    if not isinstance(record, dict):
        raise ValueError("Invalid exposure record")
    q = record.get("question_id")
    n, k, positions = (record.get(field) for field in ("n", "k", "positions"))
    if not isinstance(q, str) or not q.strip():
        raise ValueError("Question ID required")
    if n is not None and (type(n) is not int or not 4 <= n <= 6):
        raise ValueError("N must be 4–6")
    if k is not None and (type(k) is not int or not 2 <= k <= 5
                          or (n is not None and k >= n)):
        raise ValueError("K must be 2 through N−1")
    if positions is not None:
        if (n is None or k is None or not isinstance(positions, list)
                or len(positions) != k
                or any(type(p) is not int or not 1 <= p <= n for p in positions)
                or len(set(positions)) != k):
            raise ValueError("Invalid correct positions")
        positions = tuple(sorted(positions))
    if candidate and (n is None or k is None or positions is None):
        raise ValueError("Candidate needs a complete validated shape")
    return q, n, k, positions


def audit(history, candidate):
    """Input ordered issued MC exposures only; no learner/adaptive state."""
    if not isinstance(history, list):
        raise ValueError("History must be an ordered list")
    seen = {}
    for record in history:
        item = shape(record)
        if item[0] in seen and item != seen[item[0]]:
            raise ValueError("Conflicting exposure copies")
        seen.setdefault(item[0], item)
    proposed = shape(candidate, candidate=True)
    if proposed[0] in seen:
        raise ValueError("Candidate must have a new question ID")
    prior = list(seen.values())[-9:]
    window = prior + [proposed]
    _, n, k, mask = proposed
    streak = len(prior) >= 2 and all(r[2] == k for r in prior[-2:])
    n_counts = Counter(r[1] for r in window if r[1] is not None)
    k_counts = Counter(r[2] for r in window if r[2] is not None)
    exposure = Counter(p for r in window if r[1] is not None
                       for p in range(1, r[1] + 1))
    # Only known position masks contribute to the rate denominator.
    known_exposure = Counter(p for r in window if r[3] is not None
                             for p in range(1, r[1] + 1))
    correct = Counter(p for r in window if r[3] is not None for p in r[3])
    return {
        "allowed": not streak,
        "window_size": len(window),
        "unknown_counts": sum(r[2] is None for r in prior),
        "prior_pair_known": len(prior) >= 2 and all(r[2] is not None for r in prior[-2:]),
        "n_counts": dict(n_counts), "k_counts": dict(k_counts),
        "position_exposure": dict(exposure),
        "position_known_exposure": dict(known_exposure),
        "position_correct": dict(correct),
        "candidate_shape_repeats": sum(r[1:3] == (n, k) for r in prior),
        "candidate_mask_repeats": sum(r[3] == mask for r in prior),
        "known_neighbor_repeat": bool(prior and prior[-1][2] == k),
    }


def main():
    try:
        request = json.load(sys.stdin)
        print(json.dumps(audit(request["history"], request["candidate"])))
    except (ValueError, KeyError, TypeError):
        # Avoid echoing private input on failures.
        print("Invalid or conflicting private shape input", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
