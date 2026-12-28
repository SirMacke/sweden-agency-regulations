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
EXPECTED = {"01": (226, 189, 368, 70), "03": (55, 4, 1, 1), "07": (15, 3, 2, 0),
            "08": (147, 2, 0, 0), "12": (59, 44, 40, 0)}


def read(path):
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def key(r):
    return r["reg"], r["cited_sfs"], r["kap"].strip(), r["par"].strip()


def keys(rows):
    return Counter(map(key, rows))


def check_reviews(decisions):
    pending = ROOT / "data/pending"
    first = read(pending / "first_county_01.csv")
    final = read(pending / "final_verdicts_county_01.csv")
    assert len(first) == len(final) == 70 and keys(first) == keys(decisions)
    by_key = {key(r): r for r in decisions}
    assert len(by_key) == len(decisions)
    assert {int(v["id"]) for v in final} == set(range(1, 71))
    for v in final:
        original = first[int(v["id"]) - 1]
        assert all(v[k] == original[k] for k in ("reg", "cited_sfs", "prov"))
        match = by_key[key(original)]
        assert (v["status"], v["class"]) == (match["status"], match["class"])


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
    # The frozen follow-up predates December 25. Some of its gaps were
    # subsequently filled by reading the register copies of these decisions.
    recovered = {r["reg"] for r in combined if r["version_note"].startswith("Eftergranskning 2026-12-25.")}
    assert gaps & found == recovered and len(gaps | found) == int(checked["in_force"])
    citations = read(replay / "citations.csv")
    candidates = read(replay / "candidates.csv")
    assert (len(gaps | found), len(regs), len(citations), len(candidates)) == EXPECTED[code]
    # Late print readings for the same bases are additional to the original scan.
    followup = set()
    for path, rows in [(archive.with_suffix(".csv"), citations),
                       (verified.with_name(coll + "-candidates.csv"), candidates)]:
        previous = [r for r in read(path) if r["reg"] in regs]
        additions = [r for r in previous if r["version_note"].startswith("Eftergranskning 2026-12-25.")]
        previous = [r for r in previous if r not in additions]
        if additions:
            assert all(r["text_kind"] == "printed" and r["cited_sfs"] == "1961:568" for r in additions)
            if followup:
                assert followup == set(map(key, additions))
            followup = set(map(key, additions))
        # Older tables omit the optional title-match field when empty.
        assert [{"best_match": ""} | r for r in previous] == rows, path
    decisions = [r for r in read(verified.with_suffix(".csv")) if r["reg"] in regs]
    assert keys(candidates) + Counter(followup) == keys(decisions), coll
    decisions = [r for r in decisions if key(r) not in followup]
    if code == "01":
        check_reviews(decisions)
    if sources:
        listed = {r["reg"]: r for r in read(ROOT / "work" / coll / "list.csv")}
        assert found | gaps == listed.keys()
        roles = Counter((reg, item) for reg in regs
                        for item in ["base", *filter(None, listed[reg]["amendments"].split("; "))])
        if code == "01":
            # Register continuation lines. 2015:35 uses the county's consolidation.
            roles.update([("01FS 2001:74", "01FS 2016:39"), ("01FS 2001:138", "01FS 2016:12"),
                          ("01FS 2001:138", "01FS 2022:11")])
            assert roles.pop(("01FS 2015:35", "01FS 2022:34")) == 1
            assert any(r["reg"] == "01FS 2015:35" and r["text_kind"] == "consolidated" for r in docs)
        assert Counter((r["reg"], r["file_role"]) for r in pdfs) == roles
        raw = ROOT / "work/county-recovery/raw"
        by_url = {p.read_text().strip(): p.with_suffix(".pdf") for p in raw.glob("*.url")}
        if code == "01":
            for r in read(src / "supplement.csv"):
                assert sha256(by_url[r["url"]].read_bytes()).hexdigest() == r["sha256"]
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
