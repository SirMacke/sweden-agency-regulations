#!/usr/bin/env python3
"""Append verified findings to data/findings.csv from a small spec file (one finding per line):

  id|coll|reg|prov|class|note|citations.csv row filter: cited_sfs[,kap,par]

The words, version, url, verdict and act key are copied from the scanner row (first live match), so the record
matches what the scanner read. `class` is one of: live (wording error in a provision that still applies),
legacy (the regulation itself serves a scheme or act that has ended), ingress (only in the closing or authority
clause). Replaced-by comes from lexifina/sweden-law laws.csv.

Usage: python3 -I tools/add_findings.py SPEC LAWS_CSV
"""
import csv, sys
from pathlib import Path

laws = {r["sfs"]: r for r in csv.DictReader(open(sys.argv[2], encoding="utf-8"))}
out = Path("data/findings.csv")
cols = ["id", "coll", "reg", "prov", "class", "status", "verdict", "words", "cites", "act_key", "ai_or_des",
        "cited_title", "repealed", "replaced_by", "version", "text_kind", "url", "note"]
have = list(csv.DictReader(open(out, encoding="utf-8"))) if out.exists() else []
ids = {r["id"] for r in have}
cache = {}
for line in open(sys.argv[1], encoding="utf-8"):
    if not line.strip() or line.startswith("#"):
        continue
    fid, coll, reg, prov, cls, note, filt = [x.strip() for x in line.rstrip("\n").split("|")]
    if fid in ids:
        continue
    # Phase 2 specs preserve all three fields, including empty chapter/paragraph.
    # Historical hand-written specs may use empty fields as wildcards.
    exact = fid.startswith("P2-")
    f = filt.split(",") + ["", ""]
    sfs, kap, par = f[0], f[1], f[2]
    if coll not in cache:
        cache[coll] = list(csv.DictReader(open(f"data/citations/{coll}.csv", encoding="utf-8")))
    m = [r for r in cache[coll] if r["reg"] == reg and r["cited_sfs"] == sfs and ((not exact and not kap) or r["kap"].replace(" ", "") == kap)
         and ((not exact and not par) or r["par"].replace(" ", "") == par) and r["verdict"] != "ok"]
    if exact:
        m = [r for r in m if r["context"] == "live"]
    m.sort(key=lambda r: r["context"] != "live")
    if not m:
        raise SystemExit(f"{fid}: no scanner row for {reg} {filt}")
    r = m[0]
    lw = laws.get(sfs, {})
    ids.add(fid)
    have.append(dict(id=fid, coll=coll, reg=reg, prov=prov, **{"class": cls}, status="confirmed",
                     verdict=r["verdict"], words=r["words"], cites=sfs, act_key=r["act_key"],
                     ai_or_des=r["ai_or_des"], cited_title=lw.get("title", ""), repealed=lw.get("repealed", ""),
                     replaced_by=lw.get("repealed_by", ""), version=r["version_note"], text_kind=r["text_kind"],
                     url=r["source_url"], note=note))
w = csv.DictWriter(open(out, "w", encoding="utf-8", newline=""), fieldnames=cols)
w.writeheader()
w.writerows(have)
print(f"{len(have)} findings in {out}")
