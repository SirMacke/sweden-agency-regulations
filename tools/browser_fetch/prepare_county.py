"""Match captured county archive links to existing gap lists and fetch public PDFs.

Only observed links (or the exact URLs already recorded in the gap CSV) are
used. Direct requests are governed by fetch_printed.Fetcher and robots.txt.
The temporary local files can be handed to fetch_printed.py --local-only.
"""
import argparse
import csv
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

from fetch_printed import Fetcher

ROOT = Path(__file__).resolve().parents[2]


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def write_csv(path, fields, rows):
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def issue_key(designation):
    found = re.search(r"\b(\d{4}):\s*(\d+)\b", designation)
    return (int(found[1]), int(found[2])) if found else None


def link_key(value):
    # Only a leading issue identifier, not a year/number occurring in a title.
    found = re.match(r"\s*(?:(?:\d{2}[\s_-]*FS|[A-Z]+\s*LK)[\s_-]*)?(\d{4})[\s_:.-]+0*(\d+)(?!\d)", value, re.I)
    return (int(found[1]), int(found[2])) if found else None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("collection")
    parser.add_argument("staging", type=Path)
    parser.add_argument("captures", type=Path, nargs="+")
    parser.add_argument("--download", action="store_true")
    parser.add_argument("--make-browser-jobs", action="store_true")
    args = parser.parse_args()
    code = args.collection.removeprefix("LST")
    prefix = code + "FS"
    stage = args.staging.resolve() / args.collection
    stage.mkdir(exist_ok=True)
    out = ROOT / "incoming" / args.collection
    out.mkdir(exist_ok=True)
    rows = read_csv(ROOT / "docs/collections" / f"gaps-{args.collection}.csv")
    source = next(row["url"] for row in read_csv(ROOT / "data/lagrummet_sources.csv") if row["prefix"] == prefix)
    links = {}
    locations = {}
    pages = []
    for capture in args.captures:
        for p in json.loads(capture.read_text(encoding="utf-8-sig")):
            if p.get("reg") != prefix:
                continue
            pages.append(p)
            for link in p.get("links", []):
                url = link["href"]
                if urlsplit(url).hostname != "www.lansstyrelsen.se" or not urlsplit(url).path.lower().endswith(".pdf"):
                    continue
                filename = unquote(urlsplit(url).path.rsplit("/", 1)[-1])
                ident = link_key(filename) or link_key(link["text"])
                if ident:
                    links.setdefault(ident, {})[url] = filename
                    locations.setdefault(url, (p["url"], tuple(f["name"] for f in p.get("folders", []))))
    status, manifest = [], []
    jobs = {}
    fetch = Fetcher()
    for row in rows:
        reg = row["reg"]
        candidates = dict(links.get(issue_key(reg), {}))
        if len(candidates) > 1:
            # An explicitly named information sheet is not the printed issue.
            without_info = {url: name for url, name in candidates.items() if not re.search(r"information|informationsblad|kar[t]?bilaga|kartbilagor|\bBilaga\s+\d+\s+till\b", name, re.I)}
            if without_info:
                candidates = without_info
        known = row["url_or_title"] if row["url_or_title"].startswith("https://") else ""
        chosen = ""
        if len(candidates) == 1:
            chosen = next(iter(candidates))
        elif known and known in candidates:
            chosen = known
        elif known and not candidates:
            chosen = known
        elif candidates and len(set(candidates.values())) == 1:
            # The same named issue appears twice in the public folder.
            chosen = next(iter(candidates))
        elif candidates:
            named = [url for url, name in candidates.items() if re.search(r"länsstyrelsens", name, re.I)]
            if len(named) == 1:
                chosen = named[0]
        state = "ambiguous links" if candidates else "URL not located"
        local = stage / (re.sub(r"[^\w.-]+", "-", reg) + ".pdf")
        if chosen:
            state = "link located"
            if local.exists() and local.read_bytes().startswith(b"%PDF-"):
                state = "PDF downloaded"
            elif args.download:
                try:
                    if not local.exists():
                        local.write_bytes(fetch.pdf(chosen))
                    state = "PDF downloaded"
                except Exception as error:
                    state = str(error)
            if args.make_browser_jobs and not local.exists() and chosen in locations:
                page_url, folders = locations[chosen]
                job = jobs.setdefault((page_url, folders), {"url": page_url, "reg": prefix, "downloadLinks": []})
                if folders:
                    job["openFolders"] = list(folders)
                job["downloadLinks"].append({"href": chosen, "name": local.name})
        status.append({"reg": reg, "url": chosen, "status": state,
                       "alternatives": " | ".join(url for url in candidates if url != chosen)})
        part = {"reg": reg, "title": candidates.get(chosen, unquote(urlsplit(chosen).path.rsplit("/", 1)[-1])),
                "url": chosen, "local": str(local) if local.exists() else "", "version_note": "Gap-fill base only; amendment status not reassessed"}
        manifest.append(part)
    write_csv(out / "gap-status.csv", ["reg", "url", "status", "alternatives"], status)
    # Preserve the actual observed register-like PDF link names for the newer-list check.
    registers = {}
    for page in pages:
        for link in page.get("links", []):
            if re.search(r"förteckning|sammanställning|gällande föreskrifter", link["text"], re.I) and urlsplit(link["href"]).path.lower().endswith(".pdf"):
                registers[link["href"]] = link["text"].splitlines()[0]
    write_csv(out / "register-candidates.csv", ["title", "url"], [{"title": title, "url": url} for url, title in registers.items()])
    basis = f"Exact issue matches against docs/collections/gaps-{args.collection}.csv only; list dates and existing scope unchanged. {len(pages)} archive page/folder captures reviewed. See gap-status.csv and register-candidates.csv."
    (stage / "manifest.json").write_text(json.dumps({"collection": args.collection, "listing": source, "basis": basis,
        "documents": manifest}, ensure_ascii=False, indent=2), encoding="utf-8")
    if args.make_browser_jobs:
        (stage / "browser-jobs.json").write_text(json.dumps(list(jobs.values()), ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"{args.collection}: {len(rows)} gaps, {sum(bool(r['url']) for r in status)} mapped, {sum(r['status']=='PDF downloaded' for r in status)} downloaded")


if __name__ == "__main__":
    main()
