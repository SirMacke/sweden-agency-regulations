"""Offline publication checks. Lean itself is verified by the capped AgencyLaw build."""
import csv
from collections import Counter
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


class MunicipalRelease(unittest.TestCase):
    def test_release(self):
        with (ROOT / "results/municipal.csv").open(newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        data = json.loads((ROOT / "site/data/kommuner.json").read_text())
        records = data["records"]
        with (ROOT / "data/kommun/publication_20261225.csv").open(newline="", encoding="utf-8") as f:
            additions = list(csv.DictReader(f))
        counts = Counter(r["status"] for r in additions)
        basis = data["basis"]
        self.assertEqual(len(basis), 15 + counts["basis_clause"])
        self.assertEqual(len({r["id"] for r in records + basis}), len(records) + len(basis))
        self.assertTrue(all(r["quote"] and r["sha256"] for r in basis))
        live = {r["id"]: r for r in records if "intended" not in r}
        self.assertEqual(len(records) - len(live), 89 + counts["misprint"])
        self.assertEqual(len(live), 550 + counts["publish"])
        self.assertCountEqual([r["id"] for r in rows], list(live))
        expected = Counter()
        for r in rows:
            site = live[r["id"]]
            self.assertEqual(r["verdict_id"], site["verdict_id"])
            self.assertEqual(r["cited_sfs"], site["cited_sfs"])
            self.assertEqual(r["url"], site["url"])
            self.assertEqual(r["site_pages"], ";".join(map(str, site["pages"])))
            self.assertEqual(r["proof"], "unproved" if site.get("unproved") else "proved")
            if r["proof"] == "proved":
                self.assertTrue(r["token"])
                self.assertIn(r["token"], r["quote"])
                self.assertEqual(r["future_from"], site.get("future_from", ""))
                if r["future_from"]:
                    self.assertEqual((r["future_from"], site["chapter"], site["section"], r["missing_section"]),
                                     ("2028-01-01", "4", "8", ""))
                if r["edition_quote"]:
                    self.assertNotIn(r["cited_sfs"], r["quote"])
                    self.assertIn(r["cited_sfs"], r["edition_quote"])
                    self.assertEqual(r["page"], "3;10" if r["id"] in {"K-1382-2", "K-1382-6"} else r["site_pages"])
                if r["missing_section"] or r["future_from"]:
                    self.assertTrue(r["section_marker"])
                    self.assertIn(r["section_marker"], r["quote"])
                expected[r["module"], r["id"]] += 1
            else:
                self.assertFalse(r["module"] or r["token"])
        self.assertEqual(Counter(bool(r["missing_section"]) for r in rows if r["proof"] == "unproved"),
                         {False: 1, True: 14})
        self.assertTrue(all(live[r["id"]].get("unproved") is None
                            for r in additions if r["status"] == "publish"))
        actual = Counter()
        self.assertIn("import AgencyLaw.Municipal\n", (ROOT / "AgencyLaw.lean").read_text())
        for line in (ROOT / "AgencyLaw/Municipal.lean").read_text().splitlines():
            mod = line.removeprefix("import ")
            if mod.endswith(".Test"):
                continue
            source = (ROOT / (mod.replace(".", "/") + ".lean")).read_text()
            check = {"Dec25Context": "findings.all ContextClaim.ok",
                     "Dec25Future": "(wording.ok && findings.all FutureClaim.ok)"}
            self.assertIn(check.get(mod.split(".")[-1], "findings.all Claim.ok")
                          + " = true := by decide +kernel", source)
            for fid in re.findall(r'⟨"(K-\d{4}-\d+)"', source):
                actual[mod, fid] += 1
        self.assertEqual(actual, expected)


if __name__ == "__main__":
    unittest.main()
