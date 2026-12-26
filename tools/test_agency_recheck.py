#!/usr/bin/env python3
"""Check the December 25 agency import and the boundaries of its literal citation support."""
import argparse
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from audit_data import matching_print_check, print_token
from import_agency_recheck import SOURCE, publication_id, read


def test_tokens():
    for sfs, text in [
        ("1961:568", "1961 (nr 508)"),
        ("1961:568", "1961 (nr 588)"),
        ("1961:568", "1961:5680"),
        ("1961:568", "1961 nr 5680"),
        ("1961:568", "1961 nr 568a"),
        ("1961:568", "förordningen om brandfarliga och explosiva varor"),
        ("1975:69", "lagen om brandfarliga och explosiva varor"),
        ("1989:364", "miljöskyddsförordningen"),
        ("1981:574", "1981: 5740"),
    ]:
        assert print_token(sfs, text) is None, (sfs, text)
    assert print_token("1961:568", "1961 (nr. 568)") == "1961 (nr. 568)"
    assert not print_token("1961:568", "1961 (nr. 568)", literal_only=True)


def check(data, omit):
    rows = read(SOURCE)
    assert Counter(r["status"] for r in rows) == {"confirmed": 297, "typo": 27}
    assert omit <= {r["review_id"] for r in rows}
    assert len({publication_id(r) for r in rows}) == len(rows)
    assert len({r["sha256"] for r in rows}) == 251
    findings = {r["id"]: r for r in read(data / "findings.csv")}
    checks = read(data / "verified/print_check.csv")
    prints = {r["id"]: r for r in checks}
    assert len(checks) == len(prints)
    verified = {}
    totals = Counter()
    for r in rows:
        fid = publication_id(r)
        if r["review_id"] in omit:
            assert fid not in findings
            continue
        coll = r["coll"]
        if coll not in verified:
            verified[coll] = read(data / f"verified/{coll}.csv")
            docs = read(data / f"citations/{coll}-docs.csv")
            coverage, = (c for c in read(data / "checked.csv") if c["dir"] == coll)
            assert coverage["status"] == "checked"
            assert len(docs) == len({x["reg"] for x in docs}) == int(coverage["regs_checked"]), coll
        pc = prints[fid]
        assert pc["found"] == "yes" and pc["printed_url"] == r["printed_url"], fid
        assert pc["reg"] == r["reg"] and pc["printed_doc"] == r["printed_doc"], fid
        v, = (v for v in verified[coll] if v["reg"] == r["reg"] and v["prov"] == pc["prov"]
              and v["cited_sfs"] == r["cited_sfs"])
        assert v["status"] == r["status"], fid
        typo = v["status"] == "typo"
        assert matching_print_check(coll, v, prints, typo=typo)["id"] == fid
        if typo:
            assert fid not in findings
        else:
            f = findings[fid]
            assert f["status"] == "confirmed" and f["verdict"] == "actInactive", fid
            assert f["cites"] == r["cited_sfs"] and f["words"] == r["words"]
            assert f["act_key"] == "sfs-" + f["cites"].replace(":", "-")
            assert f["prov"] == pc["prov"] and f["url"] == pc["printed_url"]
            assert print_token(f["cites"], f["words"]) in f["words"]
        totals[r["status"]] += 1
    print(f"Matched {totals['confirmed']} findings and {totals['typo']} misprints across {len(verified)} collections.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=Path("data"))
    parser.add_argument("--exclude", action="append", default=[])
    args = parser.parse_args()
    test_tokens()
    check(args.data_dir, set(args.exclude))
