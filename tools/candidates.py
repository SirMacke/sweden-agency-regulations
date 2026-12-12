#!/usr/bin/env python3
"""Pick the candidates from a scanner output: live citations whose verdict is not ok, one row per
(regulation, cited act, chapter, paragraph). Adds the redirect rule, if lean-swedish-law found one for the cited
act, with its words (many such rules cover only laws and government ordinances, not agency regulations).

Usage: python3 -I tools/candidates.py work/FFFS/citations.csv ../lean-swedish-law/results/redirects.csv > work/FFFS/candidates.csv
"""
import csv, sys
from collections import Counter

red = {}
for r in csv.DictReader(open(sys.argv[2], encoding="utf-8")):
    red.setdefault(r["old_act"], r)
with open(sys.argv[1], encoding="utf-8", newline="") as src:
    reader = csv.DictReader(src)
    cols = (reader.fieldnames or []) + ["redirect", "occurrences"]
    rows = list(reader)
seen, out = Counter(), []
for r in rows:
    if r["verdict"] in ("ok", "future") or r["context"] != "live":
        continue
    k = (r["reg"], r["cited_sfs"], r["kap"], r["par"])
    seen[k] += 1
    if seen[k] > 1:
        continue
    rr = red.get(r["cited_sfs"])
    r["redirect"] = f"{rr['rule_act']} ({rr['rule_file']}): {rr['words'][:300]}" if rr else ""
    out.append(r)
for r in out:
    r["occurrences"] = seen[(r["reg"], r["cited_sfs"], r["kap"], r["par"])]
w = csv.DictWriter(sys.stdout, fieldnames=cols)
w.writeheader()
w.writerows(out)
print(f"{len(out)} candidates from {len(rows)} citations", file=sys.stderr)
