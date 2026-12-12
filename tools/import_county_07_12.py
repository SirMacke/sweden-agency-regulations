"""Replay the reviewed Kronoberg and Skåne increment offline into work/county-verify."""
import argparse
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "build/sfs_index.json"
LAWS = Path.home() / "src/sweden-law/laws.csv"
REDIRECTS = Path.home() / "src/lean-swedish-law/results/redirects.csv"
VERIFIED = "reg,cited_sfs,kap,par,status,class,prov,replaced_by,note\n"


def read(path):
    with path.open(encoding="utf-8", newline="") as src:
        return list(csv.DictReader(src))


def stem(reg):
    return reg.replace(" ", "-").replace(":", "-")


def check_sources(county, bases, parts):
    # Optional local audit. Exclude this batch if the parent has already imported it.
    listed = {r["reg"]: r for r in read(ROOT / "work" / county / "list.csv")}
    previous = {r["reg"] for r in read(ROOT / f"data/citations/{county}-docs.csv")
                if not r["version_note"].startswith("County follow-up")}
    assert previous <= listed.keys() and bases == listed.keys() - previous, county
    expected = [(reg, issue) for reg in bases
                for issue in ["base", *filter(None, listed[reg]["amendments"].split("; "))]]
    assert sorted(expected) == sorted((p["reg"], p["file_role"]) for p in parts)
    for p in parts:
        issue = p["reg"] if p["file_role"] == "base" else p["file_role"]
        pdf = ROOT / "work/county-recovery/raw" / (stem(issue) + ".pdf")
        assert pdf.with_suffix(".url").read_text().strip() == p["source_url"], issue
        assert pdf.stat().st_size == int(p["bytes"]), issue
        assert hashlib.sha256(pdf.read_bytes()).hexdigest() == p["sha256"], issue


def replay(county, audit):
    src = ROOT / "incoming" / county
    docs, parts = read(src / "docs.csv"), read(src / "pdfs.csv")
    bases = {r["reg"] for r in docs}
    assert len(bases) == len(docs) == (3 if county == "LST07" else 44)
    assert len(parts) == len({p["sha256"] for p in parts}) == (3 if county == "LST07" else 48)
    assert {p["reg"] for p in parts} == bases
    if audit:
        check_sources(county, bases, parts)
    for row in docs:
        reg = row["reg"]
        files = [p for p in parts if p["reg"] == reg]
        assert files[0]["file_role"] == "base" and files[0]["source_url"] == row["source_url"]
        assert row["text_file"] == "txt/" + stem(reg) + ".txt"
        body = (src / row["text_file"]).read_text(encoding="utf-8")
        assert reg in body[:500] and "\x00" not in body, reg
        assert re.findall(r"(?m)^=== AMENDMENT (.*?) ===$", body) == [
            p["file_role"] for p in files[1:]], reg
        if county == "LST07":
            # scan.py skips the amendment qualifier and unnumbered titles.
            assert "terrängtrafikkungörelsen" in body and "57 §" in body
            if reg.startswith("07FS 1977"):
                assert "(1972:594, ändrad 1975:1315)" in body

    dest = ROOT / "work/county-verify" / county
    dest.mkdir(parents=True, exist_ok=True)
    for name, tool, args in [
        ("citations", "scan.py", [INDEX, src / "docs.csv", LAWS]),
        ("candidates", "candidates.py", [dest / "citations.csv", REDIRECTS]),
    ]:
        with (dest / f"{name}.csv").open("wb") as out:
            subprocess.run([sys.executable, "-I", ROOT / "tools" / tool, *args], stdout=out, check=True)
    hits = read(dest / "citations.csv")
    expected = ({"1975:1313": 2} if county == "LST07" else
                {"1986:300": 38, "1993:1053": 1, "2004:487": 1})
    if (read(dest / "candidates.csv") or any(r["verdict"] != "ok" for r in hits)
            or Counter(r["cited_sfs"] for r in hits) != expected):
        raise ValueError(f"{county}: scan changed, review before importing")
    verified = dest / "verified.csv"
    if verified.exists() and verified.read_text() != VERIFIED:
        raise ValueError(f"{county}: unexpected verification data, leaving it untouched")
    verified.write_text(VERIFIED, encoding="utf-8")
    print(county, len(docs), "bases,", len(parts), "PDFs,", len(hits), "citations")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-sources", action="store_true", help="also check local lists and raw PDFs")
    args = parser.parse_args()
    # Check chapter and paragraph references that the scanner only partly captures.
    index = json.loads(INDEX.read_text())
    assert index["sfs-1972-594"]["status"] == "repealed"
    for key, ids in {"1986-300": {"2:2", "2:2a", "2:6", "5:1"}, "1975-1313": {"2"},
                     "1993-1053": {"3"}, "2004-487": {"3"}}.items():
        act = index["sfs-" + key]
        assert act["status"] == "inForce"
        assert ids <= {a["id"] for a in act["arts"] if a["status"] == "inForce"}, key
    del index
    for code in ("LST07", "LST12"):
        replay(code, args.check_sources)
