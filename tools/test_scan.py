"""Regression tests for the scanner's CSV interface."""
import csv
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCAN = Path(__file__).with_name("scan.py")


class ScanTest(unittest.TestCase):
    def scan(self, text):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)
            (path / "text.txt").write_text(text, encoding="utf-8")
            (path / "index.json").write_text(json.dumps({
                "sfs-2010-1011": {"status": "inForce", "arts": [
                    {"id": "2:18", "status": "inForce", "ai": 0},
                    {"id": "2:36", "status": "inForce", "ai": 1},
                ]},
            }), encoding="utf-8")
            (path / "docs.csv").write_text(
                "reg,title,text_file,text_kind,version_note,source_url,retrieved\n"
                "TSFS 2020:1,,text.txt,base-only,,,\n", encoding="utf-8")
            output = subprocess.check_output([sys.executable, "-I", str(SCAN),
                                              str(path / "index.json"), str(path / "docs.csv")],
                                             text=True)
            return list(csv.DictReader(io.StringIO(output)))

    def test_chapter_and_range_start(self):
        for dash in ("–", "-", "—"):
            with self.subTest(dash=dash):
                row, = self.scan(f"1 § Bestämmelserna i 2 kap. 18{dash}36 §§ lagen (2010:1011) gäller.")
                self.assertEqual(row["kap"].strip(), "2")
                self.assertEqual(row["par"].strip(), "18")
                self.assertEqual(row["verdict"], "ok")
                self.assertIn(f"18{dash}36 §§", row["words"])

    def test_ingress_is_historical_but_provision_is_live(self):
        for ingress in (
            "Transportstyrelsen föreskriver följande med stöd av 2 kap. 18 § lagen (2010:1011).",
            "Med stöd av 2 kap. 18 § lagen (2010:1011) föreskriver Transportstyrelsen följande.",
            "Transportstyrelsen föreskriver följande med stöd av\n1 § lagen (2010:1011).",
        ):
            with self.subTest(ingress=ingress):
                rows = self.scan(ingress + "\n\n1 § Bestämmelserna i 2 kap. 18 § lagen (2010:1011) gäller.")
                self.assertEqual([row["context"] for row in rows], ["hist", "live"])


if __name__ == "__main__":
    unittest.main()
