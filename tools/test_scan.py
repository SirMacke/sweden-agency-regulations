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
    def test_candidate_header_stays_unique_even_when_first_row_is_flagged_or_missing(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)
            (path / "redirects.csv").write_text("old_act\n")
            fields = "reg,cited_sfs,kap,par,verdict,context"
            for body in ("", "A,1980:100,,,actInactive,live\n"):
                (path / "in.csv").write_text(fields + "\n" + body)
                out = subprocess.check_output(
                    [sys.executable, "-I", SCAN.with_name("candidates.py"),
                     path / "in.csv", path / "redirects.csv"], text=True)
                rows = list(csv.reader(io.StringIO(out)))
                self.assertEqual(rows[0], fields.split(",") + ["redirect", "occurrences"])
                self.assertEqual(len(rows), 1 + bool(body))

    def scan(self, text):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)
            (path / "text.txt").write_text(text, encoding="utf-8")
            (path / "index.json").write_text(json.dumps({
                "sfs-2010-1011": {"status": "inForce", "arts": [
                    {"id": "2:18", "status": "inForce", "ai": 0},
                    {"id": "2:36", "status": "inForce", "ai": 1},
                    {"id": "2:37", "status": "inForce", "ai": 2, "future_from": "2028-01-01"},
                ]},
                "sfs-2011-1553": {"status": "inForce", "arts": []},
                "sfs-2011-1533": {"status": "inForce", "arts": []},
                "sfs-2009-400": {"status": "inForce", "arts": []},
                "sfs-1980-100": {"status": "repealed", "arts": []},
                "sfs-1999-716": {"status": "inForce", "arts": []},
                "sfs-1995-1179": {"status": "repealed", "arts": []},
            }), encoding="utf-8")
            (path / "laws.csv").write_text(
                "sfs,title\n"
                "2011:1553,Förordning (2011:1553) om administrativt samarbete\n"
                "2011:1533,Förordning (2011:1533) om behörigheter för sjöpersonal\n"
                "2010:1011,Lag (2010:1011) om ett ämne\n",
                encoding="utf-8")
            with (path / "laws.csv").open("a", encoding="utf-8") as f:
                f.write("2009:400,Offentlighets- och sekretesslag (2009:400)\n"
                        "1980:100,Sekretesslag (1980:100)\n"
                        '1999:716,"Förordning (1999:716) om mätning, beräkning och rapportering av överförd el"\n'
                        "1995:1179,Förordning (1995:1179) om mätning och rapportering av överförd el\n")
            (path / "docs.csv").write_text(
                "reg,title,text_file,text_kind,version_note,source_url,retrieved\n"
                "TSFS 2020:1,,text.txt,base-only,,,\n", encoding="utf-8")
            output = subprocess.check_output([sys.executable, "-I", str(SCAN),
                                              str(path / "index.json"), str(path / "docs.csv"),
                                              str(path / "laws.csv")],
                                             text=True)
            return list(csv.DictReader(io.StringIO(output)))

    def test_only_future_wording_requires_review(self):
        row, = self.scan("Enligt 2 kap. 37 § lagen (2010:1011).")
        self.assertEqual(row["verdict"], "futureWording")
        self.assertEqual(row["ai_or_des"], "2")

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

    def test_long_table_does_not_inherit_context_from_document_start(self):
        row, = self.scan("Äldre bestämmelser gäller.\n" + "Tabellrad med villkor\n" * 100
                         + "Uppgiften utförs enligt lagen (1992:1119) om teknisk kontroll.")
        self.assertEqual(row["context"], "live")
        self.assertIn("Uppgiften", row["sentence"])
        self.assertNotIn("Äldre bestämmelser", row["sentence"])

    def test_number_with_another_acts_title(self):
        row, = self.scan("1 a § Enligt förordningen (2011:1553) om behörigheter för sjö-\npersonal, gäller 1 §.")
        self.assertEqual(row["verdict"], "title_mismatch")
        self.assertEqual(row["best_match"], "2011:1533")

    def test_correct_or_shortened_title_is_not_a_mismatch(self):
        for citation in ("förordningen (2011:1533) om behörigheter för sjöpersonal",
                         "förordningen (2011:1533) om behörigheter",
                         "förordningen (2011:1533)"):
            with self.subTest(citation=citation):
                row, = self.scan(f"Enligt {citation} gäller detta.")
                self.assertEqual(row["verdict"], "ok")

    def test_sfs_list_excludes_agency_designations(self):
        rows = self.scan("SFS 1976:725, 1980:50 och 1995:1038. "
                         "TSFS 2012:67, RFS 1983:1, 22FS 1991:5 och SOSFS 2011:2.")
        self.assertEqual([row["cited_sfs"] for row in rows], ["1976:725", "1980:50", "1995:1038"])

    def test_compound_and_older_title_forms_are_not_mismatches(self):
        for citation in ("offentlighets- och sekretesslagen (2009:400)",
                         "förordningen (1999:716) om mätning och rapportering av överförd el"):
            with self.subTest(citation=citation):
                row, = self.scan(f"Enligt {citation} gäller detta.")
                self.assertEqual(row["verdict"], "ok")

    def test_government_regulation_appendix_with_bare_numbers(self):
        rows = self.scan("De i bilagan upptagna av regeringen utfärdade författningarna äger tillämpning.\n"
                         "Bilaga\n1953:666 Reglemente angående förrättningar\n"
                         "1959:419 KK med övergångsbestämmelser\n"
                         "1976:35 F om flexibel arbetstid\n"
                         "22FS 1991:5 Föreskrifter\n")
        self.assertEqual([row["cited_sfs"] for row in rows], ["1953:666", "1959:419", "1976:35"])
        self.assertTrue(all(row["context"] == "live" for row in rows))

    def test_sfs_column_heading(self):
        rows = self.scan("SFS-nr\n1976:725 Lag om något\n1980:50 Förordning\nTSFS 2012:67\n")
        self.assertEqual([row["cited_sfs"] for row in rows], ["1976:725", "1980:50"])


if __name__ == "__main__":
    unittest.main()
