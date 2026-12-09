#!/usr/bin/env python3
"""Turn the confirmed rows of work/<COLL>/verified.csv into a spec for tools/add_findings.py.

Usage: python3 -I tools/import_verified.py COLL > build/spec_COLL.txt
"""
import csv, sys

coll = sys.argv[1]
n = 0
for r in csv.DictReader(open(f"work/{coll}/verified.csv", encoding="utf-8")):
    if r["status"].strip() != "confirmed":
        continue
    n += 1
    clean = lambda x: (x or "").replace("|", "/").replace("\n", " ").strip()
    filt = ",".join([r["cited_sfs"].strip(), clean(r.get("kap")), clean(r.get("par")).replace(" ", "")]).rstrip(",")
    print("|".join([f"{coll}-{n}", coll, clean(r["reg"]), clean(r["prov"]), clean(r["class"]) or "live",
                    clean(r["note"]), filt]))
