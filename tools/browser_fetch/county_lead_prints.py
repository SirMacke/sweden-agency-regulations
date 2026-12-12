"""Verify the frozen 24 county prints offline. --fetch is for a fresh cache only."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import sys
from urllib.error import HTTPError

from fetch_printed import Fetcher

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from county_archive_screen import ROOT, WORK, OUT, REV, git, load_texts

CACHE = WORK / "county-prints"
DOCS = ROOT / "docs/collections"


def rows(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def sources():
    path = DOCS / "county-archive-leads.csv"
    if hashlib.sha256(path.read_bytes()).hexdigest() != (
            "eb19b3e77d95369c1ca611fa1e8c0f55804f281eced5e8d6ad85b89a86f00561"):
        raise ValueError("Lead list changed")
    leads = rows(path)
    links = {(r["code"], r["line"]): r for r in rows(OUT / "links.csv")}
    manifest = json.loads(git("show", REV + ":sources/county-pdf-manifest.json"))
    regs = {r["reg"] for r in leads}
    entries = {e["number"]: e for e in manifest["entries"] if e["number"] in regs}
    files = {reg: entry["files"] for reg, entry in entries.items()}
    texts = load_texts(files, set())
    for lead in leads:
        reg, line, url = lead["reg"], lead["line"], lead["url"]
        link = links[reg[:2], line]
        original = ROOT / "incoming" / ("LST" + reg[:2]) / "candidate-links.txt"
        source, = [f for f in files[reg] if f["url"] == url]
        if not (url.startswith("https://www.lansstyrelsen.se/download/")
                and url == link["url"] == original.read_text().splitlines()[int(line)-1].split()[-1]
                and reg == link["manifest_reg"] and source["sha256"] == link["sha256"]
                and texts[url] == (OUT / link["local_text"]).read_text().strip()
                and lead["evidence"] in " ".join(texts[url].split())):
            raise ValueError(reg)
        filename = reg.replace(" ", "-").replace(":", "-") + ".pdf"
        yield lead, source, entries[reg].get("published"), CACHE / filename


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fetch", action="store_true")
    args = parser.parse_args()
    queue = list(sources())
    if args.fetch:
        CACHE.mkdir(exist_ok=False)
        fetcher = Fetcher()
    else:
        report = rows(DOCS / "county-archive-prints.csv")
        if len(report) != len(queue):
            raise ValueError("Unexpected report length")
    for i, (lead, source, published, path) in enumerate(queue):
        reg = lead["reg"]
        if args.fetch:
            try:
                data = fetcher.pdf(lead["url"])
            except HTTPError as error:
                if error.code not in (404, 410) or fetcher.blocked:
                    raise
                print(reg, error.code)
                continue
            with path.open("xb") as stream:
                stream.write(data)
        data = path.read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        if digest != source["sha256"] or len(data) != source["bytes"]:
            raise ValueError(f"{reg} differs from archive")
        if not args.fetch:
            row = report[i]
            if (any(row[k] != lead[k] for k in ("reg", "line", "subject", "scan", "url"))
                    or row["lead_extract"] != lead["evidence"] or row["scope"] != "excluded"
                    or row["sha256"] != digest or int(row["bytes"]) != len(data)
                    or (published and row["issued"] != published)
                    or not 1 <= int(row["start_page"]) <= int(row["pages"])):
                raise ValueError(reg)
        print(reg, len(data), digest, flush=True)


if __name__ == "__main__":
    main()
