#!/usr/bin/env python3
"""Find SFS citations in agency-regulation text and look up each cited act's status.

Status source: laws.csv from lexifina/sweden-law (Riksdagen open data, in force on 2026-10-28), the same
source lean-swedish-law (GustavFredrikson) is built from.

Matches "(YYYY:N)" not preceded by a collection prefix (so "(BFS 2011:6)" is skipped) and "SFS YYYY:N".
Also counts chapter/paragraph pointers ("3 kap. 5 §") per document. Act level only: paragraph-level
checks against lean-swedish-law's structure are Phase 1 work.

Usage: python3 -I tools/sfs_refscan.py LAWS_CSV TEXTFILE... > refs.csv
"""
import csv, re, sys

laws = {r["sfs"]: r for r in csv.DictReader(open(sys.argv[1], encoding="utf-8"))}
CITE = re.compile(r"(?<![A-ZÅÄÖ-] )(?<![A-ZÅÄÖ])\((\d{4}):(\d{1,4})\)|SFS\s+(\d{4}):(\d{1,4})")
PARA = re.compile(r"\d+\s*[a-z]?\s*kap\.\s*\d+\s*[a-z]?\s*§|\b\d+\s*[a-z]?\s*§")
w = csv.writer(sys.stdout)
w.writerow(["doc", "sfs", "status", "repealed", "repealed_by", "title", "context"])
summary = []
for path in sys.argv[2:]:
    text = re.sub(r"\s+", " ", open(path, encoding="utf-8", errors="replace").read())
    text = re.sub(r"(\w)- (\w)", r"\1\2", text)  # undo PDF hyphenation
    n = 0
    for m in CITE.finditer(text):
        y, num = (m.group(1), m.group(2)) if m.group(1) else (m.group(3), m.group(4))
        sfs = f"{y}:{num}"
        r = laws.get(sfs)
        status = r["status"] if r else "not in laws.csv"
        ctx = text[max(0, m.start() - 90): m.end() + 10]
        w.writerow([path.rsplit("/", 1)[-1], sfs, status, r["repealed"] if r else "", r["repealed_by"] if r else "",
                    r["title"][:90] if r else "", ctx])
        n += 1
    summary.append((path.rsplit("/", 1)[-1], n, len(PARA.findall(text)), len(text)))
for doc, n, p, ln in summary:
    print(f"# {doc}: {n} SFS citations, {p} paragraph pointers, {ln} chars", file=sys.stderr)
