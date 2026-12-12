"""Read public county folder controls for years missing from the annual-list scan.

Run .venv/bin/python tools/browser_fetch/county_folders.py 01 03 07 08 12
after fetch_lst.py. Writes link captures only, under work/county-recovery/.
"""
import csv
import gzip
import hashlib
import json
import re
import sys
from fnmatch import fnmatch
from pathlib import Path
from urllib.parse import urlsplit
from urllib.robotparser import RobotFileParser

from playwright.sync_api import sync_playwright

from fetch_printed import Fetcher, UA

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "work/county-recovery"
HOST = "https://www.lansstyrelsen.se"
WIDGET = ".sv-marketplace-sitevision-file-share"


def capture(page, code, url):
    dest = OUT / code
    dest.mkdir(exist_ok=True)
    with (ROOT / f"work/LST{code}/list.csv").open(newline="") as src:
        issues = [r["reg"] + " " + r["amendments"] for r in csv.DictReader(src) if not r["pdf"]]
    years = set(re.findall(r"\b(\d{4}):", " ".join(issues)))
    page.goto(url, wait_until="networkidle", timeout=120000)
    controls = page.locator(WIDGET + " button[aria-label$=', öppna mapp']")
    controls.first.wait_for(state="attached", timeout=10000)
    names = [s.split(", öppna mapp")[0] for s in controls.evaluate_all(
        "els => els.map(el=>el.getAttribute('aria-label'))")]
    print(code, names, flush=True)
    for name in names:
        if name == "1978-1966" and code == "07":
            years.add(name)
        if name not in years and not (name == "1999 och äldre" and any(y <= "1999" for y in years)):
            continue
        path = dest / (name + ".json")
        if path.exists():
            continue
        # Skåne subdivides its large 2003 folder by issue range.
        subfolders = ["501-1000", "1501-2000"] if (code,name) == ("12","2003") else [None]
        captures = []
        for sub in subfolders:
            folders = [name, sub] if sub else [name]
            for label in folders:
                folder = page.locator(f'{WIDGET} button[aria-label="{label}, öppna mapp"]')
                folder.evaluate("el => el.click()")
                page.wait_for_timeout(1750)
                page.wait_for_load_state("networkidle")
            links = page.locator(WIDGET + " a[href]").evaluate_all(
                "els=>els.map(a=>({href:a.href,text:a.textContent.trim()}))")
            pdfs = [x for x in links if urlsplit(x["href"]).path.lower().endswith(".pdf")]
            print(code, folders, len(pdfs), flush=True)
            if not pdfs:
                print(page.locator(WIDGET).first.text_content()[:300])
            else:
                captures.append({"reg":code+"FS","url":url,"folders":[{"name":f} for f in folders],
                                 "links":pdfs})
            page.reload(wait_until="networkidle", timeout=60000)
        if captures:
            path.write_text(json.dumps(captures, ensure_ascii=False, indent=2))


def main(codes):
    cache = OUT / "cache"
    cache.mkdir(parents=True, exist_ok=True)
    fetch = Fetcher()
    robot = RobotFileParser()
    rules = fetch.request(HOST + "/robots.txt").decode("utf-8-sig")
    if "user-agent:" not in rules.lower():
        raise ValueError("unreadable robots policy")
    robot.parse(rules.splitlines())
    # RobotFileParser treats embedded wildcards literally. Also enforce
    # the wildcard restrictions for the default crawler group.
    patterns = []
    default_group = False
    for line in rules.splitlines():
        field, _, value = line.partition("#")[0].partition(":")
        value = value.strip()
        if field.strip().lower() == "user-agent":
            default_group = value == "*"
        elif default_group and field.strip().lower() == "disallow" and "*" in value:
            patterns.append(value.rstrip("$") if value.endswith("$") else value + "*")
    errors = []

    def handle(route):
        req = route.request
        url = req.url
        if (errors or req.method != "GET" or not url.startswith(HOST+"/")
                or req.resource_type not in {"document","script","xhr","fetch"}
                or not robot.can_fetch(UA, url)
                or any(fnmatch(url[len(HOST):], pat) for pat in patterns)):
            return route.abort()
        path = cache / hashlib.sha256(url.encode()).hexdigest()
        try:
            if not path.exists():
                body = fetch.request(url)
                if re.search(rb"(?i)<title>[^<]*(?:captcha|access denied|request rejected)",body):
                    raise ValueError("Access challenge")
                path.write_bytes(body)
            mime = {"script":"application/javascript","document":"text/html"}.get(req.resource_type,
                                                                                 "application/json")
            data = path.read_bytes()
            if data.startswith(b"\x1f\x8b"):
                data = gzip.decompress(data)
            return route.fulfill(body=data, content_type=mime+"; charset=utf-8")
        except Exception as exc:
            errors.append(str(exc))
            print("Stopping", url, exc, flush=True)
            route.abort()

    url_by_code = {r["prefix"][:2]:r["url"] for r in json.loads(
        (ROOT / "site/data/collections.json").read_text()) if r["kind"] == "county"}
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(user_agent=UA, service_workers="block")
        page.route("**/*", handle)
        for code in codes:
            capture(page, code, url_by_code[code])
            if errors:
                raise RuntimeError(errors)
        browser.close()


if __name__ == "__main__":
    main(sys.argv[1:])
