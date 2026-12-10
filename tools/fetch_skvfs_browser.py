#!/usr/bin/env python3
"""Import the supplied SKVFS/RSFS browser texts, offline (January 2026 register)."""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "incoming/SKVFS"
DEST = ROOT / "work/SKVFS"


def read(name):
    with (SOURCE / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def order(reg):
    return tuple(map(int, re.search(r"(\d{4}):(\d+)", reg).groups()))


def main():
    docs = read("docs.csv")
    status = read("fetch-status.csv")
    sources = []
    (DEST / "txt").mkdir(parents=True, exist_ok=True)
    for doc in docs:
        reg = doc["reg"]
        issues = [r for r in status if r["reg"] == reg or r["base_reg"] == reg]
        issues.sort(key=lambda r: order(r["reg"]))
        if not issues or issues[0]["reg"] != reg or any(
            r["number_in_text"] != "yes" for r in issues
        ):
            raise ValueError(f"Incomplete issue delivery: {reg}")
        # Incoming base files already contain exactly the appended amendments.
        # Validate the boundaries; do not append the standalone copies again.
        path = SOURCE / doc["text_file"]
        content = path.read_text(encoding="utf-8")
        markers = re.findall(r"(?m)^=== AMENDMENT (.+) ===$", content)
        if markers != [r["reg"] for r in issues[1:]]:
            raise ValueError(f"Amendment list mismatch: {reg}")
        parts = re.split(r"(?m)^=== AMENDMENT .+ ===$", content)
        if any(not part.strip() for part in parts):
            raise ValueError(f"Empty issue: {reg}")
        for issue in issues:
            sources.append(dict(reg=reg, printed_doc=issue["reg"],
                                source_url=issue["pdf_url"] or issue["detail_url"],
                                extraction=issue["source"]))
        (DEST / doc["text_file"]).write_text(content, encoding="utf-8")
    for name, rows in [("docs.csv", docs), ("issues.csv", sources)]:
        with (DEST / name).open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
    print(f"SKVFS: {len(docs)} regulations; {len(sources)} issue records")


if __name__ == "__main__":
    main()
