"""Read-only layer/stack rotation and descriptive coverage; no mastery or ledger writes.

stdin examples:
{"action":"select","history":[],"layers":["db","backend"]}
{"action":"pair","history":[],"layer":"backend","pairs":[["java","java-react"],["python","python-react"]]}
{"action":"progress","history":[{"id":"q1","layer":"db","lang":"sql","stack":"java-react","status":"independent","score":75,"difficulty":3}]}
"""
import argparse
from collections import Counter
import json
import math
import sys
import unittest

WEIGHTS = {"db": 20, "backend": 25, "frontend": 20, "api": 15, "e2e": 15, "infrastructure": 5}
LANGS = {"sql", "java", "csharp", "python", "typescript", "javascript", "none", "unknown"}
STACKS = {"dotnet-angular", "java-react", "python-react", "node-angular", "neutral", "custom", "unknown"}
UNKNOWN = "unknown"


def history_records(history):
    """Input is chronological, original issue rows plus active context, without void."""
    by_id = {}
    for row in history:
        if not isinstance(row, dict) or not isinstance(row.get("id"), str) or not row["id"].strip():
            raise ValueError("question ID required")
        if row.get("status") in ("void", "retry", "walkthrough"):
            continue
        record = dict(row)
        for field, allowed in (("layer", set(WEIGHTS) | {UNKNOWN}), ("lang", LANGS), ("stack", STACKS)):
            record.setdefault(field, UNKNOWN)
            if record[field] not in allowed:
                raise ValueError("invalid " + field)
        old = by_id.get(record["id"])
        if old is None:
            by_id[record["id"]] = record
            continue
        for field in ("layer", "lang", "stack", "seq", "phase"):
            before, after = old.get(field, UNKNOWN), record.get(field, UNKNOWN)
            if before != UNKNOWN and after != UNKNOWN and before != after:
                raise ValueError("conflicting " + field + " for question ID")
            if before == UNKNOWN and after != UNKNOWN:
                old[field] = after
        # Allow active/ungraded issue to acquire its final evidence; never overwrite
        # a scored independent attempt with a duplicate, retry or assisted row.
        if record.get("status") == "independent" and "score" in record:
            if old.get("status") == "independent" and "score" in old:
                if (old["score"], old.get("difficulty")) != (record["score"], record.get("difficulty")):
                    raise ValueError("conflicting independent evidence; reconcile regrade first")
            else:
                for field in ("status", "score", "difficulty"):
                    if field in record:
                        old[field] = record[field]
    return list(by_id.values())


def choose_layer(rows, layers=None, explicit_layer=None):
    allowed = set(WEIGHTS if layers is None else layers)
    if not allowed <= WEIGHTS.keys():
        raise ValueError("invalid candidate layer")
    if explicit_layer is not None:
        if explicit_layer not in allowed:
            raise ValueError("explicit layer not feasible")
        return explicit_layer
    if not allowed:
        return None
    known = [r["layer"] for r in rows if r["layer"] != UNKNOWN]
    if known and len(allowed) > 1:
        allowed.discard(known[-1])
    counts = Counter(known)
    return min(allowed, key=lambda layer: (100 * counts[layer] - WEIGHTS[layer] * (len(known) + 1), layer))


def choose_pair(rows, layer, pairs):
    if layer not in WEIGHTS:
        raise ValueError("invalid layer")
    candidates = set()
    for pair in pairs:
        if not isinstance(pair, list) or len(pair) != 2 or pair[0] not in LANGS or pair[1] not in STACKS:
            raise ValueError("invalid language/stack pair")
        candidates.add(tuple(pair))
    if not candidates:
        return None
    relevant = [r for r in rows if r["layer"] == layer]
    known_langs = [r["lang"] for r in relevant if r["lang"] not in ("none", UNKNOWN)]
    # Caller passes feasible concrete pairs only if a language is assessed.
    if known_langs and any(p[0] != known_langs[-1] for p in candidates):
        candidates = {p for p in candidates if p[0] != known_langs[-1]}
    languages = Counter(known_langs)
    stacks = Counter(r["stack"] for r in relevant if r["stack"] != UNKNOWN)
    return list(min(candidates, key=lambda p: (languages[p[0]], stacks[p[1]], p)))


def summary(rows):
    graded = [r for r in rows if r.get("status") == "independent" and "score" in r]
    for r in graded:
        score, level = r["score"], r.get("difficulty")
        if (isinstance(score, bool) or not isinstance(score, (int, float)) or
                not math.isfinite(score) or not 0 <= score <= 100 or
                isinstance(level, bool) or not isinstance(level, int) or not 1 <= level <= 10):
            raise ValueError("invalid independent score or difficulty")
    last = graded[-5:]
    return {"issued": len(rows), "independent": len(graded),
            "recent_mean": round(sum(r["score"] for r in last) / len(last), 1) if last else None,
            "difficulty_range": [min(r["difficulty"] for r in graded), max(r["difficulty"] for r in graded)] if graded else None}


def groups(rows, field, values):
    return {v: summary([r for r in rows if r[field] == v]) for v in sorted(values)}


def progress(rows):
    layers = groups(rows, "layer", set(WEIGHTS) | {UNKNOWN})
    total_known = sum(layers[k]["issued"] for k in WEIGHTS)
    for k, weight in WEIGHTS.items():
        layers[k]["target_percent"] = weight
        layers[k]["actual_percent"] = round(100 * layers[k]["issued"] / total_known, 1) if total_known else None
        layer_rows = [r for r in rows if r["layer"] == k]
        layers[k]["languages"] = groups(layer_rows, "lang", LANGS)
        layers[k]["stacks"] = groups(layer_rows, "stack", STACKS)
    sequences = {}
    for r in rows:
        if r.get("seq") and r.get("phase"):
            sequences.setdefault(r["seq"], {}).setdefault(str(r["phase"]), []).append(
                {"id": r["id"], "status": r.get("status", UNKNOWN)})
    return {"layers": layers, "languages": groups(rows, "lang", LANGS),
            "stacks": groups(rows, "stack", STACKS), "sequences": sequences,
            "known_layer_count": total_known, "unknown_layer_count": layers[UNKNOWN]["issued"]}


def run(request):
    rows = history_records(request.get("history", []))
    action = request.get("action")
    if action == "select":
        return {"layer": choose_layer(rows, request.get("layers"), request.get("explicit_layer"))}
    if action == "pair":
        return {"pair": choose_pair(rows, request["layer"], request["pairs"])}
    if action == "progress":
        return progress(rows)
    raise ValueError("unknown action")


class Tests(unittest.TestCase):
    def test_layer_deficit_and_bounds(self):
        self.assertEqual(choose_layer([]), "backend")
        rows = history_records([{"id": "1", "layer": "backend"}, {"id": "2"}])
        self.assertEqual(choose_layer(rows), "db")
        self.assertEqual(choose_layer(rows, ["backend"]), "backend")
        self.assertIsNone(choose_layer(rows, []))
        self.assertEqual(choose_layer(rows, explicit_layer="frontend"), "frontend")

    def test_rotation_long_run(self):
        rows = []
        for i in range(100):
            layer = choose_layer(rows)
            rows.append({"id": str(i), "layer": layer})
        counts = Counter(r["layer"] for r in rows)
        self.assertEqual(counts, WEIGHTS)
        self.assertTrue(all(a["layer"] != b["layer"] for a, b in zip(rows, rows[1:])))

    def test_language_and_stack(self):
        rows = history_records([{"id": "1", "layer": "backend", "lang": "java", "stack": "java-react"}])
        self.assertEqual(choose_pair(rows, "backend", [["java", "java-react"], ["python", "python-react"]]), ["python", "python-react"])
        self.assertEqual(choose_pair(rows, "backend", [["java", "java-react"]]), ["java", "java-react"])
        self.assertIsNone(choose_pair(rows, "backend", []))

    def test_dedup_and_legacy(self):
        rows = history_records([{"id": "1"}, {"id": "2", "layer": "db"},
                                {"id": "2", "layer": "db", "status": "independent", "score": 75, "difficulty": 3},
                                {"id": "2", "status": "retry", "score": 100}, {"id": "3", "status": "void"}])
        p = progress(rows)
        self.assertEqual(p["unknown_layer_count"], 1)
        self.assertEqual(p["layers"]["db"]["issued"], 1)
        self.assertEqual(p["layers"]["db"]["recent_mean"], 75)
        self.assertEqual(p["layers"]["db"]["actual_percent"], 100)
        self.assertIsNone(p["layers"]["frontend"]["recent_mean"])

    def test_conflicting_metadata(self):
        with self.assertRaises(ValueError):
            history_records([{"id": "1", "layer": "db"}, {"id": "1", "layer": "api"}])
        with self.assertRaises(ValueError):
            choose_layer([], ["db"], "api")

    def test_assisted_skip_and_rolling(self):
        rows = history_records([{"id": str(i), "layer": "api", "status": "independent", "score": i * 10, "difficulty": 3} for i in range(6)] +
                               [{"id": "a", "layer": "api", "status": "assisted", "score": 100},
                                {"id": "s", "layer": "api", "status": "skipped", "seq": "FS-example", "phase": 3}])
        p = progress(rows)
        self.assertEqual(p["layers"]["api"]["issued"], 8)
        self.assertEqual(p["layers"]["api"]["independent"], 6)
        self.assertEqual(p["layers"]["api"]["recent_mean"], 30)
        self.assertEqual(p["sequences"]["FS-example"]["3"][0]["status"], "skipped")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        unittest.main(argv=[sys.argv[0]])
    else:
        try:
            print(json.dumps(run(json.load(sys.stdin)), ensure_ascii=False))
        except (ValueError, TypeError, KeyError) as error:
            print(json.dumps({"error": str(error)}))
            sys.exit(1)
