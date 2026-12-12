"""Reconcile the December follow-up against archived inputs after replaying both scans.

No network. --sources also requires the local annual lists and original PDF cache.
"""
import argparse
from collections import Counter
import csv
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# Counts refer to dated list selections, not regulations currently in force.
EXPECTED = {"01": (226, 187, 355, 67), "03": (55, 4, 1, 1), "07": (15, 3, 2, 0),
            "08": (147, 2, 0, 0), "12": (59, 44, 40, 0)}


def read(path):
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def keys(rows):
    return Counter((r["reg"], r["cited_sfs"], r["kap"].strip(), r["par"].strip()) for r in rows)


def check(code, sources):
    coll = "LST" + code
    src = ROOT / "incoming" / coll
    replay = ROOT / "work/county-verify" / coll
    docs = read(src / "docs.csv")
    regs = {r["reg"] for r in docs}
    assert len(regs) == len(docs)
    assert {p.name for p in (src / "txt").glob("*.txt")} == {Path(r["text_file"]).name for r in docs}
    pdfs = read(src / "pdfs.csv")
    assert Counter(r["reg"] for r in pdfs if r["file_role"] == "base") == Counter(regs)
    archive = ROOT / "data/citations" / coll
    verified = ROOT / "data/verified" / coll
    combined = read(archive.with_name(coll + "-docs.csv"))
    assert [r for r in combined if r["reg"] in regs] == docs
    checked, = [r for r in read(ROOT / "data/checked.csv") if r["dir"] == coll]
    found = {r["reg"] for r in combined}
    assert len(found) == len(combined) == int(checked["regs_checked"])
    gaps_file = src / "unresolved.csv"
    gaps = {r["reg"] for r in read(gaps_file)} if gaps_file.exists() else set()
    assert not gaps & found and len(gaps | found) == int(checked["in_force"])
    citations = read(replay / "citations.csv")
    candidates = read(replay / "candidates.csv")
    assert (len(gaps | found), len(regs), len(citations), len(candidates)) == EXPECTED[code]
    for path, rows in [(archive.with_suffix(".csv"), citations),
                       (verified.with_name(coll + "-candidates.csv"), candidates)]:
        previous = [r for r in read(path) if r["reg"] in regs]
        # Older tables omit the optional title-match field when empty.
        assert [{"best_match": ""} | r for r in previous] == rows, path
    decisions = [r for r in read(verified.with_suffix(".csv")) if r["reg"] in regs]
    assert keys(candidates) == keys(decisions), coll
    if sources:
        listed = {r["reg"]: r for r in read(ROOT / "work" / coll / "list.csv")}
        assert found | gaps == listed.keys()
        assert Counter((r["reg"], r["file_role"]) for r in pdfs) == Counter(
            (reg, item) for reg in regs for item in ["base", *filter(None, listed[reg]["amendments"].split("; "))])
        raw = ROOT / "work/county-recovery/raw"
        by_url = {p.read_text().strip(): p.with_suffix(".pdf") for p in raw.glob("*.url")}
        for r in pdfs:
            pdf = by_url[r["source_url"]]
            assert pdf.stat().st_size == int(r["bytes"]) and sha256(pdf.read_bytes()).hexdigest() == r["sha256"]
    print(coll, len(found), "/", len(found | gaps), "with text,", len(candidates), "new candidates")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sources", action="store_true")
    parser.add_argument("codes", nargs="*", default=list(EXPECTED))
    args = parser.parse_args()
    for code in args.codes:
        check(code, args.sources)
