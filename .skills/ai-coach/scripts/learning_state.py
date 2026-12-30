"""Deterministic, dependency-free AI Coach state helpers.

Use score() and apd() only privately or with synthetic inputs. Never log real keys.
This module cannot authenticate history, judge semantic correctness or persist remote writes.
"""
from collections import Counter
from datetime import date, timedelta
from fractions import Fraction
import argparse
import json
import re

IDS = tuple(f"{prefix}{n:02}" for prefix in ("AF", "AS") for n in range(1, 11))
DOMAINS = tuple("infrastructure fintech retail fnb healthcare logistics communication enterprise education manufacturing creative".split())
METHODS = tuple("concept calculation implementation-review debugging experiment-design evaluation-review architecture-review failure-analysis".split())
SELECTIONS = ("explicit", "remediation", "due", "breadth", "weakness")
STATUSES = ("independent", "assisted", "retry", "walkthrough", "skipped", "void", "unresolved")
VERDICTS = ("correct", "partial", "incorrect")
REQUIRED = set("question_id attempt_id date competency issued_level override selection domain method status score verdict lesson".split())


def require(condition, message):
    if not condition:
        raise ValueError(message)


def local_date(value):
    require(isinstance(value, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", value), "invalid local date")
    return date.fromisoformat(value)


def identity(row):
    return row["question_id"], row["attempt_id"]


def validate(ledger):
    require(isinstance(ledger, dict) and set(ledger) == {"schema_version", "records"}, "unknown ledger schema")
    require(type(ledger["schema_version"]) is int and ledger["schema_version"] == 1 and isinstance(ledger["records"], list), "invalid ledger schema")
    identities, independent_questions = set(), set()
    for row in ledger["records"]:
        require(isinstance(row, dict) and REQUIRED <= set(row) <= REQUIRED | {"minutes"}, "invalid record fields")
        require(isinstance(row["question_id"], str) and re.fullmatch(r"AIC-\d{8}-\d{3,}", row["question_id"]), "invalid question ID")
        date.fromisoformat(row["question_id"][4:8] + "-" + row["question_id"][8:10] + "-" + row["question_id"][10:12])
        require(isinstance(row["attempt_id"], str) and re.fullmatch(r"A[1-9]\d*", row["attempt_id"]), "invalid attempt ID")
        local_date(row["date"])
        require(row["competency"] in IDS and type(row["issued_level"]) is int and 1 <= row["issued_level"] <= 10, "invalid competency/level")
        require(type(row["override"]) is bool, "invalid override")
        require(row["selection"] in SELECTIONS and row["domain"] in DOMAINS and row["method"] in METHODS, "invalid rotation metadata")
        require(row["status"] in STATUSES, "invalid status")
        require(isinstance(row["lesson"], str) and 0 < len(row["lesson"]) <= 300, "lesson must be a short sanitized note")
        minutes = row.get("minutes")
        require(minutes is None or (type(minutes) is int and minutes > 0), "invalid minutes")
        require(identity(row) not in identities, "duplicate logical attempt")
        identities.add(identity(row))
        if row["status"] in ("independent", "assisted", "retry"):
            require(isinstance(row["score"], str) and re.fullmatch(r"\d+(?:/[1-9]\d*)?", row["score"]), "score must be an exact fraction")
            f = Fraction(row["score"])
            require(0 <= f <= 1 and str(f) == row["score"], "score must be canonical fraction within [0, 1]")
            expected = "correct" if f == 1 else "incorrect" if f == 0 else "partial"
            require(row["verdict"] == expected, "verdict disagrees with score")
            if row["status"] == "independent":
                require(row["question_id"] not in independent_questions, "duplicate independent question")
                independent_questions.add(row["question_id"])
        else:
            require(row["score"] is None and row["verdict"] is None, "ungraded rows cannot contain scores")
    return ledger


def score(n, key, selected):
    """Private scoring with synthetic tests; input iterable of labels."""
    require(type(n) is int and 4 <= n <= 6, "invalid option count")
    allowed = set("ABCDEF"[:n])
    correct = {x.upper() for x in key}
    chosen = {x.upper() for x in selected}
    require(correct <= allowed and 2 <= len(correct) < n, "invalid private key")
    require(chosen <= allowed, "invalid selected label")
    f = Fraction(max(0, len(chosen & correct) - len(chosen - correct)), len(correct))
    return {"score": str(f), "verdict": "correct" if chosen == correct else "partial" if f else "incorrect"}


def reconcile(committed, pending):
    """Pure merge: all conflicts fail without touching input or remote files."""
    validate(committed)
    records = list(committed["records"])
    indices = {identity(row): i for i, row in enumerate(records)}
    require(isinstance(pending, list), "pending must be a list")
    for edit in pending:
        require(isinstance(edit, dict) and set(edit) == {"before", "after"}, "invalid checkpoint")
        before, after = edit["before"], edit["after"]
        validate({"schema_version": 1, "records": [after]})
        if before is not None:
            validate({"schema_version": 1, "records": [before]})
            require(identity(before) == identity(after), "correction identity changed")
        i = indices.get(identity(after))
        if i is None:
            require(before is None, "original correction row not found")
            indices[identity(after)] = len(records)
            records.append(after)
        elif records[i] != after:
            require(before is not None and records[i] == before, "conflicting record; resolve before saving")
            records[i] = after
    return validate({"schema_version": 1, "records": records})


def replay(ledger):
    validate(ledger)
    states = {cid: {"level": 3, "count": 0, "due": None, "last_date": None,
                    "last_verdict": None, "last_five": []} for cid in IDS}
    transitions = {}
    for row in ledger["records"]:
        if row["status"] != "independent":
            continue
        cid, outcome = row["competency"], row["verdict"]
        st = states[cid]
        before = row["issued_level"] if row["override"] else st["level"]
        after = max(1, min(10, before + {"correct": 1, "partial": 0, "incorrect": -1}[outcome]))
        due = (local_date(row["date"]) + timedelta(days={"correct": 7, "partial": 3, "incorrect": 1}[outcome])).isoformat()
        st.update(level=after, count=st["count"] + 1, due=due,
                  last_date=row["date"], last_verdict=outcome,
                  last_five=(st["last_five"] + [row["score"]])[-5:])
        transitions["/".join(identity(row))] = {"before": before, "after": after, "due": due,
                                                 "issued_level": row["issued_level"]}
    return {"states": states, "transitions": transitions}


def choose(ledger, today, eligible=IDS, override=None):
    """Select primary ID, reason and displayed level; rotate artifacts afterwards."""
    day = local_date(today)
    eligible = set(eligible)
    require(eligible and eligible <= set(IDS), "invalid eligible competencies")
    require(override is None or (type(override) is int and 1 <= override <= 10), "invalid explicit difficulty")
    states = replay(ledger)["states"]
    rows = [r for r in ledger["records"] if r["status"] == "independent"]
    last = rows[-1] if rows else None
    if last and last["competency"] in eligible and last["verdict"] != "correct" and last["selection"] != "remediation":
        cid, reason = last["competency"], "remediation"
    else:
        due = [c for c in eligible if states[c]["due"] and local_date(states[c]["due"]) <= day]
        if due:
            rank = {"incorrect": 0, "partial": 1, "correct": 2}
            cid = min(due, key=lambda c: (states[c]["due"], rank[states[c]["last_verdict"]], states[c]["count"], c))
            reason = "due"
        else:
            unseen = {c for c in eligible if not states[c]["count"]}
            candidates = unseen or eligible
            tracks = {c[:2] for c in candidates}
            counts = Counter(r["competency"][:2] for r in rows[-20:])
            last_track = last["competency"][:2] if last else None
            track = min(tracks, key=lambda t: (counts[t], t == last_track, t))
            candidates = {c for c in candidates if c.startswith(track)}
            if unseen:
                cid, reason = min(candidates), "breadth"
            else:
                def weakness(c):
                    s = states[c]
                    mean = sum(map(Fraction, s["last_five"]), Fraction(0)) / len(s["last_five"])
                    return mean, s["count"], s["last_date"], c
                cid, reason = min(candidates, key=weakness), "weakness"
    return {"competency": cid, "level": override if override is not None else states[cid]["level"],
            "override": override is not None, "selection": reason}


def apd(history, candidate):
    """Private rolling shape check. None = unknown exposure; never persist live input/output."""
    def shape(entry):
        require(isinstance(entry, dict) and set(entry) == {"n", "key"}, "invalid private shape")
        n = entry["n"]
        require(type(n) is int and 4 <= n <= 6, "invalid option count")
        key = frozenset(entry["key"])
        require(key <= set("ABCDEF"[:n]) and 2 <= len(key) < n, "invalid correct shape")
        return n, key
    c = shape(candidate)
    recent = [shape(e) if e is not None else None for e in history[-9:]]
    last2 = recent[-2:]
    blocked = len(last2) == 2 and all(x is not None and len(x[1]) == len(c[1]) for x in last2)
    window = [s for s in recent + [c] if s is not None]
    exposures = Counter(letter for n, _ in window for letter in "ABCDEF"[:n])
    correct = Counter(letter for _, k in window for letter in k)
    known_neighbor = next((s for s in reversed(recent) if s is not None), None)
    gap = len(last2) < 2 or None in last2
    return {"blocked": blocked, "history_gap": gap,
            "avoid_known_neighbor": bool(gap and known_neighbor and len(known_neighbor[1]) == len(c[1])),
            "option_counts": dict(Counter(n for n, _ in window)),
            "correct_counts": dict(Counter(len(k) for _, k in window)),
            "exposures": dict(exposures), "correct_positions": dict(correct),
            "repeated_masks": sum(1 for s in recent if s is not None and s == c)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger", help="sanitized canonical ledger JSON")
    parser.add_argument("--pending", help="sanitized pending checkpoint JSON; read only")
    parser.add_argument("--today", help="local YYYY-MM-DD; enables next recommendation")
    parser.add_argument("--eligible", nargs="+", choices=IDS, default=IDS)
    parser.add_argument("--level", type=int)
    args = parser.parse_args()
    with open(args.ledger, encoding="utf-8") as handle:
        ledger = json.load(handle)
    if args.pending:
        with open(args.pending, encoding="utf-8") as handle:
            ledger = reconcile(ledger, json.load(handle))
    result = replay(ledger)
    if args.today:
        result["next"] = choose(ledger, args.today, args.eligible, args.level)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
