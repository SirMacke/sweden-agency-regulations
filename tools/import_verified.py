#!/usr/bin/env python3
"""Turn positively print-checked Phase 2 verification rows into an add_findings.py spec.

Usage: python3 -I tools/import_verified.py COLL > build/spec_COLL.txt
Phase 1 uses the historical specs in data/specs/ instead.
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from audit_data import checked, matching_print_check, print_checks, read_csv, registry

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("coll")
args = parser.parse_args()
coll = args.coll
if coll not in {r["dir"] for r in checked(registry()) if r["phase"] != "1"}:
    parser.error(f"not a checked Phase 2 or later collection: {coll}")
prints = print_checks()
seen = set()
lines = []
for r in read_csv(f"data/verified/{coll}.csv"):
    if r["status"].strip() != "confirmed":
        continue
    pc = matching_print_check(coll, r, prints)
    fid = pc["id"]
    if fid in seen:
        raise ValueError(f"Print check {fid} matches multiple verified rows")
    seen.add(fid)
    if pc["found"] != "yes":
        continue
    clean = lambda x: (x or "").replace("|", "/").replace("\n", " ").strip()
    filt = ",".join([r["cited_sfs"].strip(), clean(r.get("kap")), clean(r.get("par")).replace(" ", "")])
    lines.append("|".join([fid, coll, clean(r["reg"]), clean(r["prov"]), clean(r["class"]) or "live",
                           clean(r["note"]), filt]))
for line in lines:
    print(line)
