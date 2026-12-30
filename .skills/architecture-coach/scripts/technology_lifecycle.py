"""Offline ranking of coach-verified version tuples, not a live policy checker."""
from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Candidate:
    name: str
    version: tuple[int, ...]
    channel: str  # lts, stable, sts, preview
    phase: str  # active, maintenance, security, eol, unknown
    verified_on: date
    ga: bool
    compatible: bool
    sources: tuple[str, ...]
    # The caller normalizes the vendor's support boundary and current-patch policy.
    current_patch: bool


def select(candidates, *, as_of, policy, pinned=None, purpose="greenfield"):
    """Return a compatible verified tuple or None; never guess from a version.

    All candidates describe the same already-selected platform and relevant
    dependency tuple. Date/phase/compatibility are normalized official evidence
    supplied by caller; dates are not fetched or inferred here. For legacy,
    current_patch means the applicable known patch baseline (not support).
    Explicit supported pins can override ranking; EOL requires a legacy purpose.
    """
    if policy not in ("lts", "stable"):
        raise ValueError("unknown lifecycle policy")
    if purpose not in ("greenfield", "maintenance", "migration", "modernization",
                       "experimental", "review", "sequence"):
        raise ValueError("unknown purpose")
    candidates = tuple(candidates)
    if len({c.name for c in candidates}) != len(candidates):
        raise ValueError("duplicate candidate names")

    def verified(c):
        return (c.verified_on == as_of and c.compatible and c.current_patch
                and bool(c.sources) and all(s.strip() for s in c.sources)
                and c.phase in ("active", "maintenance", "security", "eol"))

    def supported(c):
        return (verified(c) and c.ga and c.channel in ("lts", "stable", "sts")
                and c.phase != "eol")

    if pinned is not None:
        c = next((c for c in candidates if c.name == pinned), None)
        if c is None or not verified(c):
            return None
        if supported(c):
            return c
        if (c.ga and c.channel in ("lts", "stable", "sts") and c.phase == "eol"
                and purpose in ("maintenance", "migration", "modernization")):
            return c
        if (not c.ga and c.channel == "preview" and c.phase == "active"
                and purpose == "experimental"):
            return c
        return None

    eligible = [c for c in candidates if supported(c)]
    if policy == "lts":
        # A platform with an LTS policy must not silently switch to STS.
        eligible = [c for c in eligible if c.channel == "lts"]
        return max(eligible, key=lambda c: (c.version, c.name), default=None)
    # Ordinary maintained stable releases; no fabricated LTS classification.
    rank = {"active": 2, "maintenance": 1, "security": 0}
    return max(eligible, key=lambda c: (rank[c.phase], c.version, c.name), default=None)
