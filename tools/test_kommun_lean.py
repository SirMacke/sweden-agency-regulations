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
        records = json.loads((ROOT / "site/data/kommuner.json").read_text())["records"]
        live = {r["id"]: r for r in records if "intended" not in r}
        self.assertEqual(len(records) - len(live), 88)
        self.assertEqual(len(live), 574)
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
                if r["missing_section"]:
                    self.assertTrue(r["section_marker"])
                    self.assertIn(r["section_marker"], r["quote"])
                expected[r["module"], r["id"]] += 1
            else:
                self.assertFalse(r["module"] or r["token"])
        self.assertEqual(Counter((r["proof"], bool(r["missing_section"])) for r in rows),
                         {("proved", False): 398, ("proved", True): 159,
                          ("unproved", False): 2, ("unproved", True): 15})
        actual = Counter()
        self.assertIn("import AgencyLaw.Municipal\n", (ROOT / "AgencyLaw.lean").read_text())
        for line in (ROOT / "AgencyLaw/Municipal.lean").read_text().splitlines():
            mod = line.removeprefix("import ")
            if mod.endswith(".Test"):
                continue
            source = (ROOT / (mod.replace(".", "/") + ".lean")).read_text()
            self.assertIn("findings.all Claim.ok = true := by decide +kernel", source)
            for fid in re.findall(r'⟨⟨"(K-\d{4}-\d+)"', source):
                actual[mod, fid] += 1
        self.assertEqual(actual, expected)


if __name__ == "__main__":
    unittest.main()
