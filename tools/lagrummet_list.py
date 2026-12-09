#!/usr/bin/env python3
"""Extract agency författningssamlingar and their URLs from a saved copy of
https://www.lagrummet.se/rattskalla/ (Domstolsverket's list of legal sources).

Usage: python3 -I tools/lagrummet_list.py rattskalla.html > data/lagrummet_sources.csv
"""
import csv, html, re, sys

src = open(sys.argv[1], encoding="utf-8").read()
seen = set()
w = csv.writer(sys.stdout)
w.writerow(["lagrummet_name", "prefix", "url"])
for m in re.finditer(r'<a[^>]*href="([^"]+)"[^>]*>(.*?)</a>', src, re.S):
    text = html.unescape(re.sub(r"<[^>]+>", " ", m.group(2)))
    text = re.sub(r"\s+", " ", text).strip()
    # The link text is "<name> <description>"; the name ends at the first ")" when a prefix is given.
    name = text.split(")")[0] + ")" if ")" in text[:160] else text[:120]
    if not re.search(r"författningssamling|föreskrifter", name, re.I):
        continue
    pm = re.search(r"\(([^()]*?FS|[^()]*?-FS)\)", name)
    key = (name, m.group(1))
    if key in seen:
        continue
    seen.add(key)
    w.writerow([name, pm.group(1) if pm else "", html.unescape(m.group(1))])
