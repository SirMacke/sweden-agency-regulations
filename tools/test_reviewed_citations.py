"""Check the December selection and its separation from the other site data."""
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_site_data as site


class ReviewedCitations(unittest.TestCase):
    def setUp(self):
        self.rows = site.read_csv("results/reviewed-citations.csv")

    def test_published_selection(self):
        data = json.loads((site.OUT / "reviewed-citations.json").read_text(encoding="utf-8"))
        self.assertEqual(data, self.rows)
        self.assertEqual(data, site.reviewed_citations())
        decisions = [r for r in data if r["category"] == "bemyndigande"]
        self.assertEqual(len({r["decision"] for r in decisions}), 27)
        self.assertEqual(len({r["base"] for r in decisions}), 26)
        self.assertEqual([(r["id"], r["decision"]) for r in data if r["category"] == "eu_artikel"],
                         [("F01", "HVMFS 2017:14"), ("F02", "HVMFS 2014:19")])
        eu = {r["id"]: r for r in data if r["category"] == "eu_upphavd"}
        self.assertEqual(set(eu), {f"EU-{n:02}" for n in range(1, 11)} | {"EU-13"})
        self.assertIn("166.3", eu["EU-09"]["observation_sv"])
        self.assertIn("10 januari 2026", eu["EU-09"]["observation_sv"])
        report = (site.ROOT / "docs/hanvisningsfel.md").read_text(encoding="utf-8")
        for r in data:
            self.assertIn(f"{r['source_url']}#page={r['page']}", report)
            self.assertIn(r["comparison_url"], report)
            self.assertEqual(r["lean_proof"], "no")

    def test_fail_closed(self):
        for changed in ({"id": "B28"}, {"category": "held"}, {"lean_proof": "yes"},
                        {"source_url": "file:///missing"}, {"page": "0"}, {"sha256": ""}):
            with self.subTest(changed=changed), patch.object(site, "read_csv", return_value=[
                    {**self.rows[0], **changed}, *self.rows[1:]]):
                with self.assertRaises(ValueError):
                    site.reviewed_citations()
        for rows in (self.rows[:-1], self.rows + self.rows[:1]):
            with patch.object(site, "read_csv", return_value=rows), self.assertRaises(ValueError):
                site.reviewed_citations()


if __name__ == "__main__":
    unittest.main()
