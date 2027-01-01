"""Structural checks for this repository skill, not an exam-accuracy test."""
from pathlib import Path
import hashlib
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]

class SkillStructureTests(unittest.TestCase):
    def setUp(self):
        self.core = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.routing = (ROOT / "references/credential-routing.md").read_text(encoding="utf-8")
        self.practice = (ROOT / "references/study-and-practice.md").read_text(encoding="utf-8")
        self.mindset = (ROOT / "references/mindset-coach.md").read_text(encoding="utf-8")

    def test_frontmatter_and_legacy_name(self):
        front = self.core.split("---", 2)[1]
        self.assertIn("name: pmp-question-solver", front)
        self.assertIn("description:", front)
        self.assertLess(len(self.core.splitlines()), 500)

    def test_preserved_pmp_content(self):
        data = (ROOT / "PMP_COMPATIBILITY.md").read_bytes()
        # Preserve the original migration blob byte-for-byte; the reviewed
        # Team Charter lesson is appended, not rewritten.
        marker = b"\n\n## Problem\xe2\x80\x93artifact alignment: team conduct versus communication logistics"
        self.assertEqual(data.count(marker), 1)
        original, appendix = data.split(marker, 1)
        self.assertIn(b"PMM-11", appendix)
        sha = hashlib.sha1(b"blob " + str(len(original)).encode() + b"\0" + original).hexdigest()
        self.assertEqual(sha, "f209331c0395fd423046292c42bb6e59d8f27e6e")

    def test_internal_links(self):
        for path in [ROOT/"SKILL.md", ROOT/"references/study-and-practice.md", ROOT/"references/mindset-coach.md", ROOT/"references/leadership-and-artifacts.md", ROOT/"PMP_COMPATIBILITY.md"]:
            content = path.read_text(encoding="utf-8")
            for dest in re.findall(r"\]\(([^)]+)\)", content):
                if dest.startswith(("http", "#")):
                    continue
                if dest.startswith("../../"):
                    # Root-level PMP notes are checked on repository master;
                    # local isolated skill validation need not contain them.
                    continue
                self.assertTrue((path.parent / dest.split("#")[0]).is_file(), dest)

    def test_registry_and_unknown_route(self):
        for cert in ["PMP", "CAPM", "PgMP", "PfMP", "APL", "PMI-ACP", "PMI-RMP",
                     "PMI-PBA", "PMI-SP", "PMI-CP", "PMI-PMOCP", "PMI-CPMAI", "CSPP",
                     "PMI Project Management Ready"]:
            self.assertRegex(self.routing, r"\| "+re.escape(cert)+r" /")
        self.assertIn("Dynamic discovery protocol", self.routing)
        self.assertIn("Never silently replace", self.routing)
        self.assertIn("§3.4.5", self.routing)

    def test_learning_and_privacy_guards(self):
        self.assertEqual(set(re.findall(r"PMM-\d\d", self.mindset)),
                         {f"PMM-{n:02}" for n in range(1,12)})
        self.assertIn("A quiz selection alone does not establish Level 2 or 3", self.mindset)
        self.assertIn("Wait for explicit learner confirmation", self.practice)
        self.assertIn("public", self.practice)
        self.assertIn("Exclude retries", self.practice)
        self.assertIn("qu pmp", self.core)
        self.assertIn("qu pgmp", self.core)
        self.assertIn("no bolded options", self.core)

    def test_regression_inventory(self):
        cases = (ROOT / "tests/regression-cases.md").read_text(encoding="utf-8")
        ids = re.findall(r"^\| (R\d\d) \|", cases, flags=re.M)
        self.assertEqual(ids, [f"R{n:02}" for n in range(1, 33)])

    def test_psychological_safety_inventory_and_wiring(self):
        gates = (ROOT / "references/leadership-and-artifacts.md").read_text(encoding="utf-8")
        cases = (ROOT / "tests/regression-cases.md").read_text(encoding="utf-8")
        self.assertEqual(re.findall(r"^\| (PAA-\d\d) \|", gates, re.M),
                         [f"PAA-{n:02}" for n in range(1, 6)])
        self.assertEqual(re.findall(r"^\| (PS-\d\d) \|", self.mindset, re.M),
                         [f"PS-{n:02}" for n in range(1, 9)])
        self.assertEqual(re.findall(r"^\| (PS-T\d\d) \|", cases, re.M),
                         [f"PS-T{n:02}" for n in range(1, 8)])
        self.assertEqual(re.findall(r"^\| (PMM-\d\d) \|", self.mindset, re.M),
                         [f"PMM-{n:02}" for n in range(1, 12)])
        for token in ("PAA-01", "PAA-05", "Leadership Intervention Gate",
                      "PMM-11", "references/leadership-and-artifacts.md"):
            self.assertIn(token, self.core)
        for token in ("PS-01", "PS-08", "PMM-11", "explicit permission"):
            self.assertIn(token, self.practice)

    def test_psychological_safety_boundaries(self):
        gates = (ROOT / "references/leadership-and-artifacts.md").read_text(encoding="utf-8")
        for token in ("not PMI exam rules", "not a rigid sequence", "mandatory reporting",
                      "direct page open was unavailable", "Exact eighth-edition locators"):
            self.assertIn(token, gates)
        for token in ("No evidence = unassessed", "a correct option alone is not Level 2/3",
                      "More reports may reflect improved candor", "confounders",
                      "do not store identifiable speak-up reports"):
            self.assertIn(token, self.mindset)

if __name__ == "__main__":
    unittest.main(verbosity=2)
