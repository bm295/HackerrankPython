"""Read-only DB topic/engine rotation and descriptive coverage.

JSON stdin examples:
{"action":"select-topic","history":[],"topics":["migration","execution-plan"]}
{"action":"select-engine","history":[],"engines":["sqlserver","postgresql"]}
{"action":"parse","cell":"domain=fintech; layer=db; lang=sql; stack=java-react; method=design; dbtopic=statistics; dbengine=postgresql; query estimates"}
{"action":"progress","history":[{"id":"q1","layer":"db","dbtopic":"migration","dbengine":"sqlserver","status":"independent","score":75,"difficulty":3}]}
"""
from collections import Counter
import argparse
import json
import sys
import unittest

from stack_rotation import WEIGHTS as LAYERS, history_records, summary

WEIGHTS = {"migration": 15, "tuning": 15, "execution-plan": 15, "indexing": 10,
           "statistics": 10, "concurrency": 10, "deadlock": 5,
           "infrastructure": 10, "schema": 5, "query": 5}
ENGINES = {"postgresql": 50, "sqlserver": 50}
UNKNOWN = "unknown"
TOPICS = set(WEIGHTS) | {UNKNOWN}
ENGINE_IDS = set(ENGINES) | {"neutral", UNKNOWN}


def parse_cell(cell):
    """Read only the canonical metadata prefix; never infer from free text."""
    if not isinstance(cell, str):
        raise ValueError("scenario cell must be a string")
    parts = cell.strip().split(";")
    result = {"layer": UNKNOWN, "dbtopic": UNKNOWN, "dbengine": UNKNOWN}
    if not parts[0].strip().startswith("domain="):
        return result
    fields = ("domain", "layer", "lang", "stack", "method", "dbtopic", "dbengine", "seq", "phase")
    last = -1
    for part in parts[:-1]:
        key, sep, value = part.strip().partition("=")
        if not sep or key not in fields or fields.index(key) <= last:
            break
        last = fields.index(key)
        if key in result:
            result[key] = value
    validate(result)
    return result


def validate(row):
    layer = row.get("layer", UNKNOWN)
    topic, engine = row.get("dbtopic", UNKNOWN), row.get("dbengine", UNKNOWN)
    if layer not in set(LAYERS) | {UNKNOWN} or topic not in TOPICS or engine not in ENGINE_IDS:
        raise ValueError("invalid DB metadata")
    if layer != "db" and (topic != UNKNOWN or engine != UNKNOWN):
        raise ValueError("DB topic/engine require primary db layer")


def records(history):
    """Retain issue order; reconcile known tags only from original records."""
    if not isinstance(history, list):
        raise ValueError("history must be a list")
    cleaned, tags = [], {}
    for original in history:
        if not isinstance(original, dict):
            raise ValueError("invalid record")
        if original.get("status") in ("void", "retry", "walkthrough"):
            continue
        row = dict(original)
        validate(row)
        qid = row.get("id")
        if not isinstance(qid, str) or not qid.strip():
            raise ValueError("question ID required")
        db_tags = tags.setdefault(qid, {"dbtopic": UNKNOWN, "dbengine": UNKNOWN})
        for field in db_tags:
            value = row.get(field, UNKNOWN)
            if value != UNKNOWN:
                if db_tags[field] not in (UNKNOWN, value):
                    raise ValueError("conflicting " + field + " for question ID")
                db_tags[field] = value
        cleaned.append(row)
    deduped = history_records(cleaned)
    for row in deduped:
        row.update(tags[row["id"]])
        validate(row)
    return deduped


def choose(rows, field, weights, candidates=None, explicit=None, *, neutral=False):
    allowed_ids = set(weights) | ({"neutral"} if neutral else set())
    candidates = allowed_ids if candidates is None else set(candidates)
    if not candidates <= allowed_ids:
        raise ValueError("invalid candidate")
    if explicit is not None:
        if explicit not in candidates:
            raise ValueError("explicit scope not feasible")
        return explicit
    # Neutral is fallback only; pass only neutral when the exercise is engine-neutral.
    feasible = candidates & set(weights)
    if not feasible:
        return "neutral" if "neutral" in candidates else None
    known = [r[field] for r in rows if r["layer"] == "db" and r[field] in weights]
    if known and len(feasible) > 1:
        feasible.discard(known[-1])
    counts = Counter(known)
    return min(feasible, key=lambda key: (100 * counts[key] - weights[key] * (len(known) + 1), key))


def progress(rows):
    db = [r for r in rows if r["layer"] == "db"]
    topics = Counter(r["dbtopic"] for r in db)
    engines = Counter(r["dbengine"] for r in db)
    known_topics = sum(topics[k] for k in WEIGHTS)
    concrete = sum(engines[k] for k in ENGINES)
    by_topic = {}
    for key in sorted(TOPICS):
        bucket = [r for r in db if r["dbtopic"] == key]
        data = summary(bucket)
        if key != UNKNOWN:
            data.update(target_percent=WEIGHTS[key],
                        actual_percent=round(100 * topics[key] / known_topics, 1) if known_topics else None)
        data["engines"] = {e: summary([r for r in bucket if r["dbengine"] == e]) for e in sorted(ENGINE_IDS)}
        by_topic[key] = data
    by_engine = {}
    for key in sorted(ENGINE_IDS):
        data = summary([r for r in db if r["dbengine"] == key])
        if key in ENGINES:
            data.update(target_percent=ENGINES[key],
                        actual_percent=round(100 * engines[key] / concrete, 1) if concrete else None)
        by_engine[key] = data
    return {"database": summary(db), "unknown_layer_count": sum(r["layer"] == UNKNOWN for r in rows),
            "known_topic_count": known_topics, "unknown_topic_count": topics[UNKNOWN],
            "concrete_engine_count": concrete, "unknown_engine_count": engines[UNKNOWN],
            "topics": by_topic, "engines": by_engine}


def run(request):
    action = request.get("action")
    if action == "parse":
        return parse_cell(request["cell"])
    rows = records(request.get("history", []))
    if action == "select-topic":
        return {"dbtopic": choose(rows, "dbtopic", WEIGHTS, request.get("topics"), request.get("explicit_topic"))}
    if action == "select-engine":
        return {"dbengine": choose(rows, "dbengine", ENGINES, request.get("engines"), request.get("explicit_engine"), neutral=True)}
    if action == "progress":
        return progress(rows)
    raise ValueError("unknown action")


class Tests(unittest.TestCase):
    def test_targets_and_no_immediate_repeat(self):
        rows = []
        for i in range(100):
            topic = choose(rows, "dbtopic", WEIGHTS)
            rows.append({"id": str(i), "layer": "db", "dbtopic": topic})
        self.assertEqual(Counter(r["dbtopic"] for r in rows), WEIGHTS)
        self.assertTrue(all(a["dbtopic"] != b["dbtopic"] for a, b in zip(rows, rows[1:])))

    def test_feasibility_explicit_and_non_db(self):
        rows = records([{"id": "x", "layer": "frontend"}, {"id": "a", "layer": "db", "dbtopic": "migration"}])
        self.assertEqual(choose(rows, "dbtopic", WEIGHTS, ["migration", "tuning"]), "tuning")
        self.assertEqual(choose(rows, "dbtopic", WEIGHTS, ["migration"], "migration"), "migration")
        self.assertIsNone(choose(rows, "dbtopic", WEIGHTS, []))
        with self.assertRaises(ValueError):
            choose(rows, "dbtopic", WEIGHTS, ["query"], "migration")

    def test_engine_balance_and_neutral(self):
        rows = []
        for i in range(20):
            engine = choose(rows, "dbengine", ENGINES, neutral=True)
            rows.append({"id": str(i), "layer": "db", "dbengine": engine})
        self.assertEqual(Counter(r["dbengine"] for r in rows), {"postgresql": 10, "sqlserver": 10})
        self.assertEqual(choose(rows, "dbengine", ENGINES, ["neutral"], neutral=True), "neutral")
        self.assertEqual(choose(rows, "dbengine", ENGINES, ["sqlserver"], "sqlserver", neutral=True), "sqlserver")

    def test_parse_new_and_legacy(self):
        self.assertEqual(parse_cell("Capacity planning")["layer"], UNKNOWN)
        self.assertEqual(parse_cell("domain=fintech; transfer")["dbtopic"], UNKNOWN)
        self.assertEqual(parse_cell("domain=fintech; layer=db; lang=sql; stack=java-react; method=design; transfer")["dbengine"], UNKNOWN)
        parsed = parse_cell("domain=fintech; layer=db; lang=sql; stack=java-react; method=design; dbtopic=statistics; dbengine=postgresql; seq=FS-1; phase=1; transfer")
        self.assertEqual(parsed, {"layer":"db", "dbtopic":"statistics", "dbengine":"postgresql"})
        self.assertEqual(parse_cell("domain=fintech; layer=db; query; dbtopic=statistics; dbengine=postgresql; other")["dbtopic"], UNKNOWN)

    def test_dedup_and_progress(self):
        rows = records([{"id": "unknown"}, {"id": "old", "layer": "db"},
                        {"id": "q", "layer": "db", "dbtopic": "migration"},
                        {"id": "q", "layer": "db", "dbtopic": "migration", "dbengine": "sqlserver",
                         "status": "independent", "score": 75, "difficulty": 4},
                        {"id": "q", "layer": "db", "status": "retry", "score": 100},
                        {"id": "x", "layer": "db", "dbtopic": "query", "dbengine": "neutral", "status": "skipped"},
                        {"id": "a", "layer": "db", "dbtopic": "query", "dbengine": "postgresql", "status": "assisted"},
                        {"id": "v", "layer": "db", "dbtopic": "query", "status": "void"}])
        p = progress(rows)
        self.assertEqual(p["database"]["issued"], 4)
        self.assertEqual(p["database"]["independent"], 1)
        self.assertEqual(p["unknown_layer_count"], 1)
        self.assertEqual(p["unknown_topic_count"], 1)
        self.assertEqual(p["topics"]["migration"]["recent_mean"], 75)
        self.assertEqual(p["topics"]["migration"]["engines"]["sqlserver"]["difficulty_range"], [4, 4])
        self.assertEqual(p["engines"]["sqlserver"]["actual_percent"], 50)
        self.assertIsNone(p["topics"]["query"]["recent_mean"])

    def test_conflicts_and_invalid_metadata(self):
        with self.assertRaises(ValueError):
            records([{"id":"q","layer":"db","dbtopic":"query"},{"id":"q","layer":"db","dbtopic":"tuning"}])
        with self.assertRaises(ValueError):
            records([{"id":"q","layer":"backend","dbtopic":"query"}])
        with self.assertRaises(ValueError):
            records([{"id":"q","layer":"db","dbengine":"invalid"}])

    def test_empty_coverage(self):
        p = progress([])
        self.assertIsNone(p["topics"]["migration"]["actual_percent"])
        self.assertIsNone(p["engines"]["sqlserver"]["actual_percent"])
        self.assertIsNone(p["database"]["recent_mean"])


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
