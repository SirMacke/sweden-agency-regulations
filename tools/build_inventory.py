#!/usr/bin/env python3
"""Merge the collection list (1976:725 annex 1, county and Riksdag collections), lagrummet URLs, the
listing-page probe and hand-checked overrides into data/inventory.csv.

Usage: python3 -I tools/build_inventory.py > data/inventory.csv
"""
import csv, sys
from pathlib import Path

D = Path(__file__).resolve().parent.parent / "data"
central = list(csv.DictReader(open(D / "central_collections_1976_725.csv", encoding="utf-8")))
lag = {r["prefix"]: r for r in csv.DictReader(open(D / "lagrummet_sources.csv", encoding="utf-8")) if r["prefix"]}
probe = {r["prefix"]: r for r in csv.DictReader(open(D / "probe.csv", encoding="utf-8"))}
over = {r["prefix"]: r for r in csv.DictReader(open(D / "overrides.csv", encoding="utf-8"))}

rows = []
for c in central:
    rows.append(dict(prefix=c["prefix"], agency=c["agency"], kind="central (1976:725 bilaga 1)",
                     also_used_by=c["also_used_by"], note=c["note"]))
for p, r in lag.items():
    if p.endswith("FS") and p[:2].isdigit():
        rows.append(dict(prefix=p, agency="Länsstyrelsen i " + r["lagrummet_name"].split(" läns")[0] + " län",
                         kind="county (1976:725)", also_used_by="", note=""))
rows.append(dict(prefix="RFS", agency="Riksdagsförvaltningen", kind="Riksdag agency", also_used_by="", note=""))

cols = ["prefix", "agency", "kind", "also_used_by", "url", "publishes_as", "consolidated", "in_force",
        "in_force_method", "listing_designations", "listing_pdf_links", "http", "difficulty", "note"]
w = csv.DictWriter(sys.stdout, fieldnames=cols)
w.writeheader()
for r in rows:
    p = r["prefix"]
    pr = probe.get(p, {})
    r["url"] = lag.get(p, {}).get("url", "")
    r["http"] = pr.get("http", "not probed")
    r["listing_designations"] = pr.get("designations", "")
    r["listing_pdf_links"] = pr.get("pdf_links", "")
    # Heuristic default; overrides.csv holds what was checked by hand.
    if not pr:
        r["difficulty"], r["publishes_as"] = "", "unknown (not probed)"
    elif pr["http"] != "200":
        r["difficulty"], r["publishes_as"] = "3", "listing page not reachable from this VM"
    elif int(pr["designations"] or 0) == 0 and int(pr["pdf_links"] or 0) == 0:
        r["difficulty"], r["publishes_as"] = "3?", "list not in static HTML (JavaScript or sub-pages); unverified"
    else:
        r["difficulty"], r["publishes_as"] = "2?", "HTML list with PDFs (heuristic)"
    r["consolidated"] = ""
    r["in_force"] = ""
    r["in_force_method"] = ""
    o = over.get(p)
    if o:
        for k in ("publishes_as", "consolidated", "in_force", "in_force_method", "difficulty"):
            if o.get(k):
                r[k] = o[k]
        if o.get("note"):
            r["note"] = "; ".join(x for x in (r["note"], o["note"]) if x)
    w.writerow(r)
