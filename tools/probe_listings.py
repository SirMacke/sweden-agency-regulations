#!/usr/bin/env python3
"""Polite one-page probe of each collection's listing page (from data/lagrummet_sources.csv).

For each URL: check robots.txt, fetch the page once (>= 1.1 s between requests), save it, and count
distinct "<PREFIX> YYYY:N" designations, PDF links and words like "upphävd". The counts are only a
first hint at size; JavaScript-rendered or paginated lists show few or none.

Usage: python3 -I tools/probe_listings.py data/lagrummet_sources.csv OUTDIR > data/probe.csv
"""
import csv, os, re, sys, time, urllib.parse, urllib.request, urllib.robotparser

UA = "Mozilla/5.0 (compatible; research-crawler/0.1)"
rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8")))
out = sys.argv[2]
os.makedirs(out, exist_ok=True)
robots = {}
w = csv.writer(sys.stdout)
w.writerow(["prefix", "url", "http", "bytes", "robots_ok", "designations", "pdf_links", "upphavd_words", "file"])
last = 0.0
for r in rows:
    url, prefix = r["url"], r["prefix"]
    if prefix in ("SFS",) or not prefix or " " in prefix:
        continue
    host = urllib.parse.urlsplit(url).netloc
    if host not in robots:
        rp = urllib.robotparser.RobotFileParser()
        try:
            req = urllib.request.Request(f"https://{host}/robots.txt", headers={"User-Agent": UA})
            txt = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", "replace")
            rp.parse(txt.splitlines())
        except Exception:
            rp.parse([])
        robots[host] = rp
        time.sleep(1.1)
    ok = robots[host].can_fetch(UA, url)
    status, body = "", b""
    if ok:
        time.sleep(max(0, 1.1 - (time.time() - last)))
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "sv"})
            resp = urllib.request.urlopen(req, timeout=30)
            status, body = resp.status, resp.read()
        except Exception as e:
            status = getattr(e, "code", type(e).__name__)
        last = time.time()
    text = body.decode("utf-8", "replace")
    fn = re.sub(r"[^A-Za-z0-9]+", "_", prefix) + ".html"
    open(os.path.join(out, fn), "w", encoding="utf-8").write(text)
    p = re.escape(prefix).replace(r"\-", "[- ]?")
    des = set(re.findall(rf"{p}\s*(\d{{4}}\s*:\s*\d+)", text, re.I))
    pdfs = len(set(re.findall(r'href="([^"]+\.pdf)', text, re.I)))
    upp = len(re.findall(r"upphävd|upphävs|upphört", text, re.I))
    w.writerow([prefix, url, status, len(body), ok, len(des), pdfs, upp, fn])
    sys.stdout.flush()
