"""Prepare browser jobs and extraction manifests from the checked-in registers.

All network access stays in browser_pages.mjs; this helper only reads local
checklists, browser capture results and download filenames.
"""
import argparse
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LISTING_SKVFS = "https://www4.skatteverket.se/rattsligvagledning/115.html?year=Alla"
LISTING_SKOLFS = "https://www.skolverket.se/styrning-och-ansvar/regler-och-ansvar/sok-forordningar-och-foreskrifter-skolfs#/"


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def key(reg):
    prefix, number = reg.split()
    year, issue = number.split(":")
    return int(year), int(issue), prefix


def pdfname(reg):
    return reg.replace(" ", "-").replace(":", "-") + ".pdf"


def save_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def skvfs_map(capture):
    pages = json.loads(capture.read_text(encoding="utf-8-sig"))
    page = next(p for p in pages if p["url"] == LISTING_SKVFS)
    mapping = {}
    for link in page["links"]:
        match = re.match(r"\s*(RSFS|SKVFS)\s+(\d{4})[:_]\s*(\d+)", link["context"], re.I)
        if match:
            reg = f"{match[1].upper()} {match[2]}:{int(match[3])}"
            mapping.setdefault(reg, []).append(link["href"])
    return mapping


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("collection", choices=("SKOLFS", "SKVFS"))
    parser.add_argument("staging", type=Path)
    parser.add_argument("--listing-capture", type=Path)
    parser.add_argument("--detail-results", type=Path, nargs="*", default=[])
    parser.add_argument("--make-jobs", action="store_true")
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--limit", type=int, default=100)
    args = parser.parse_args()
    stage = args.staging.resolve()
    if args.collection == "SKOLFS":
        rows = read_csv(ROOT / "docs/collections/skolfs-urls.csv")
        register = (ROOT / "incoming/SKOLFS/register-search.txt").read_text(encoding="utf-8")
        titles = dict(re.findall(r"=== (SKOLFS \d{4}:\d+) .*?===\nSökt SKOLFS-nummer\n([^\n]+)", register))
        for row in rows:
            if row["kind"] == "base":
                row["title"] = titles[row["reg"]]
        listing = LISTING_SKOLFS
        basis = "11 bases confirmed Gällande in agency register; all 50 listed amendments in checklist."
        urls = {row["reg"]: row["url"] for row in rows}
        if args.make_jobs:
            links = [{"href": row["url"], "knownPublic": True, "name": pdfname(row["reg"])}
                     for row in rows if not (stage / pdfname(row["reg"])).exists()]
            save_json(stage / "SKOLFS-jobs.json", [{"url": "https://skolfs.skolverket.se/", "downloadLinks": links}])
            return
    else:
        rows = read_csv(ROOT / "docs/collections/skvfs-register-2026.csv")
        listing = LISTING_SKVFS
        basis = "Official 1 Jan 2026 register; 58 physical pages in the regulations PDF, independently re-extracted. Not a claim of current validity at year-end."
        mapping = skvfs_map(args.listing_capture)
        if args.make_jobs:
            jobs = [{"url": mapping[row["reg"]][0], "reg": row["reg"], "downloadPrinted": pdfname(row["reg"])}
                    for row in sorted(rows, key=lambda r: key(r["reg"])) if row["reg"] in mapping]
            save_json(stage / f"SKVFS-jobs-{args.start}.json", jobs[args.start:args.start + args.limit])
            print(f"Matched {len(jobs)} of {len(rows)} issue numbers to all-years listing")
            return
        urls = {}
        for result_file in args.detail_results:
            for result in json.loads(result_file.read_text(encoding="utf-8-sig")):
                if result.get("downloads"):
                    urls[result["reg"]] = result["downloads"][0]["href"]

    def part(row):
        reg = row["reg"]
        path = stage / pdfname(reg)
        return {"reg": reg, "url": urls.get(reg, ""), "local": str(path) if path.exists() else ""}

    docs = []
    for row in rows:
        if row["kind"] != "base":
            continue
        related = sorted([item for item in rows if item["base_reg"] == row["reg"]], key=lambda r: key(r["reg"]))
        docs.append({**part(row), "title": row.get("title", ""), "amendments": [part(item) for item in related]})
    save_json(stage / f"{args.collection}-manifest.json", {"collection": args.collection, "listing": listing,
              "basis": basis, "documents": docs})


if __name__ == "__main__":
    main()
