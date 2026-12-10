#!/usr/bin/env python3
"""Polite, cached municipal pilot downloader. Run from repository root.
discover: save current source pages and list relevant links; fetch: read reviewed
manifest (municipality, reg, title, URL, source page, decision, effective date).
"""
import csv
import hashlib
import html
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path
from urllib.parse import urljoin, urlsplit, urldefrag
from urllib.robotparser import RobotFileParser

import io
import urllib.request
import urllib.error
from pypdf import PdfReader


ROOT = Path("work/kommun")
UA = "Mozilla/5.0 (compatible; research-crawler/0.1)"
PAGES = {
    "stockholm": ["https://start.stockholm/om-stockholms-stad/politik-och-demokrati/styrdokument/kommunal-forfattningssamling/",
                  "https://start.stockholm/om-stockholms-stad/politik-och-demokrati/styrdokument/allmanna-lokala-ordningsforeskrifter-i-stockholm/"],
    "goteborg": ["https://goteborg.se/wps/portal?uri=gbglnk%3A20120630-1613",
                 "https://goteborg.se/wps/portal?uri=gbglnk%3Agbg.page.a6d4e9a6-5682-4d34-a77b-c97a48b2a484"],
    "malmo": ["https://malmo.se/Om-Malmo-stad/Demokrati-och-politik/Sa-styrs-Malmo/Forfattningssamling/Bestammelser-som-riktar-sig-till-dig-som-medborgare.html"],
    "uppsala": ["https://www.uppsala.se/kommun-och-politik/dokumentsamlingar/lokala-foreskrifter/"],
    "umea": ["https://www.umea.se/kommunochpolitik/kommunfakta/reglerochstyrandedokument/lokalaforeskrifter.4.5bc0956b1719ab0ae7f356.html",
             "https://www.umea.se/avfallsforeskrifter"],
    "arjeplog": ["https://arjeplog.se/kommun-och-politik/regler-och-styrande-dokument/"],
    "bjurholm": ["https://www.bjurholm.se/kommun-och-politik/kommun/styrande-dokument"],
    "ydre": ["https://www.ydre.se/ydre-kommun/kommun-och-politik/styrande-dokument---forfattningssamling",
             "https://www.ydre.se/ydre-kommun/bygga-bo-och-miljo/avfall-och-renhallning"],
    "dalsed": ["https://www.dalsed.se/kommun-och-politik/forfattningssamling/"],
    "gnesta": ["https://www.gnesta.se/bostadmiljo/avfallochatervinning/avfallsforeskrifterochreglerforavfall.4.7cdf2855163928939986821.html",
               "https://www.gnesta.se/kommunverksamhet/styrningochekonomi/styrdokument/reglementenocharbetsordningar.4.34b79a7b16653c9fa8491f73.html?folder=19.7b6e48b1117a61ed1458000189&sv.url=12.34b79a7b16653c9fa8492cae"],
}

def append(path, header, row):
    fresh = not path.exists()
    with path.open("a", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        if fresh:
            w.writerow(header)
        w.writerow(row)

class Fetch:
    def __init__(self, municipality):
        self.root = ROOT / municipality
        self.root.mkdir(parents=True, exist_ok=True)
        (self.root / "raw").mkdir(exist_ok=True)
        self.last = {}
        self.robots = {}


    def request(self, url):
        host = urlsplit(url).netloc
        time.sleep(max(0, 1.1 - (time.monotonic() - self.last.get(host, 0))))
        start = time.monotonic()
        status = "error"
        try:
            class NoRedirect(urllib.request.HTTPRedirectHandler):
                def redirect_request(self, *args, **kwargs):
                    return None
            try:
                r = urllib.request.build_opener(NoRedirect).open(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=24)
            except urllib.error.HTTPError as exc:
                r = exc
            status = str(r.code)
            body = r.read()
            return r.code, r.headers, body
        finally:
            self.last[host] = time.monotonic()
            append(self.root / "requests.csv", ["url", "status", "seconds"], [url, status, round(time.monotonic()-start, 3)])

    def allowed(self, url):
        p = urlsplit(url)
        origin = f"{p.scheme}://{p.netloc}"
        if origin not in self.robots:
            parser = RobotFileParser()
            code, _, body = self.request(origin + "/robots.txt")
            if code in (404, 410):
                parser.parse([])
            elif code == 200:
                parser.parse(body.decode(errors="replace").splitlines())
            else:
                raise RuntimeError(f"robots.txt HTTP {code}")
            self.robots[origin] = parser
        return self.robots[origin].can_fetch(UA, url)

    def get(self, url):
        url = urldefrag(url)[0]
        path = self.root / "raw" / hashlib.sha256(url.encode()).hexdigest()
        if path.exists():
            return path.read_bytes()
        if "offline" in sys.argv:
            raise RuntimeError("not in cache")
        fetch_url = url
        for _ in range(5):
            if not self.allowed(fetch_url):
                raise RuntimeError("robots.txt disallows " + fetch_url)
            code, headers, body = self.request(fetch_url)
            if code in (301,302,303,307,308):
                fetch_url = urljoin(fetch_url, headers["Location"])
                continue
            if code != 200:
                raise RuntimeError(f"HTTP {code}: {fetch_url}")
            path.write_bytes(body)
            return body
        raise RuntimeError("too many redirects")

def discover(f, urls):
    for url in urls:
        try:
            page = f.get(url).decode(errors="replace")
            for href, label in re.findall(r'<a\b[^>]*\bhref=["\']([^"\']+)["\'][^>]*>(.*?)</a>', page, re.S|re.I):
                title = " ".join(html.unescape(re.sub(r"<[^>]+>", " ",label)).split())
                if re.search(r"ordnings|avfall|renhåll|renhall|torghandel|hamnordning|föreskrift", title, re.I):
                    print(f.root.name, title, urljoin(url, html.unescape(href)), sep="\t", flush=True)
        except Exception as e:
            print(f.root.name, "ERROR", url, str(e), sep="\t", flush=True)

def fetch(f, rows):
    docs, pdfs = [], []
    (f.root / "txt").mkdir(exist_ok=True)
    for row in rows:
        reg, title, url = (row[k] for k in ("reg", "title", "url"))
        try:
            data = f.get(url)
            if row.get("format") == "html":
                source = data.decode(errors="replace")
                main = re.search(r"<main\b.*?</main>",source,re.S|re.I)
                if not main:
                    raise ValueError("no main content")
                content = re.sub(r"<(?:script|style)\b.*?</(?:script|style)>", "", main.group(), flags=re.S|re.I)
                content = html.unescape(re.sub(r"<[^>]*>", "\n", content))
                txt = f.root / "txt" / (reg + ".txt")
                txt.write_text("\n".join(line.strip() for line in content.splitlines() if line.strip()))
                docs.append([reg,title,str(txt.relative_to(f.root)),"consolidated",
                             f"Official HTML text; KF: {row['decision']}; effective: {row['effective']}; PDF not linked",
                             url,date.today().isoformat()])
                continue
            if not data.startswith(b"%PDF"):
                raise ValueError("not PDF")
            pdf = f.root / "raw" / (reg + ".pdf")
            txt = f.root / "txt" / (reg + ".txt")
            pdf.write_bytes(data)
            txt.write_text("\f".join(p.extract_text(extraction_mode="layout") or "" for p in PdfReader(io.BytesIO(data)).pages))
            transcription = f.root / ("transcribed-" + reg + ".txt")
            if len(txt.read_text().strip()) < 100 and transcription.exists():
                txt.write_text(transcription.read_text())
                row["effective"] += "; manually transcribed printed text, map excluded"
            if len(txt.read_text().strip()) < 100:
                raise ValueError("no native text")
            docs.append([reg,title,str(txt.relative_to(f.root)),"consolidated",
                         f"Current source: {row['source']}; KF: {row['decision']}; effective: {row['effective']}",
                         url,date.today().isoformat()])
            pdfs.append([reg,url,hashlib.sha256(data).hexdigest(),str(pdf.relative_to(f.root))])
        except Exception as e:
            print(f.root.name, "ERROR", url, str(e), sep="\t", flush=True)
    for name, header, records in [
        ("docs.csv", ["reg","title","text_file","text_kind","version_note","source_url","retrieved"], docs),
        ("pdfs.csv", ["reg","url","sha256","file"], pdfs),
    ]:
        with (f.root/name).open("w", newline="", encoding="utf-8") as out:
            w = csv.writer(out); w.writerow(header); w.writerows(records)

def run(m, mode, rows):
    start = time.monotonic()
    f = Fetch(m)
    if mode == "discover":
        discover(f, rows)
    else:
        fetch(f, rows)
    append(f.root/"time.csv", ["phase","wall_seconds"], [mode, round(time.monotonic()-start,3)])

def main():
    mode = sys.argv[1]
    if mode == "discover":
        jobs = PAGES
    elif mode == "more":
        jobs = {}
        for row in csv.DictReader(open(ROOT/"more.csv")):
            jobs.setdefault(row["municipality"], []).append(row["url"])
        mode = "discover"
    elif mode in ("fetch", "offline"):
        jobs = {m: [] for m in PAGES}
        for row in csv.DictReader(open(Path("data/kommun_pilot/manifest.csv"))):
            jobs[row["municipality"]].append(row)
    else:
        raise ValueError(mode)
    with ThreadPoolExecutor(max_workers=5) as pool:
        list(pool.map(lambda m: run(m,mode,jobs[m]), jobs))

if __name__ == "__main__":
    main()
