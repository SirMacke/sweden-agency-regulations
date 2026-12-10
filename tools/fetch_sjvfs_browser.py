#!/usr/bin/env python3
"""Build the SJVFS screening corpus from the supplied browser extracts, offline."""
import csv
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "incoming/SJVFS"
DEST = ROOT / "work/SJVFS"

# DFS 2004:22 was explicitly repealed by SJVFS 2019:31. LSFS 1980:8
# is marked repealed in the exact-base query. 2008:61 is absent from
# the June register and the current school programme is SJVFS 2025:8.
EXCLUDED = {"SJVFS 2008:26", "SJVFS 2009:19", "SJVFS 2009:28",
            "LSFS 1980:8", "SJVFS 2008:61", "SJVFS 2021:49", "SJVFS 2022:35"}


def read(name):
    with (SOURCE / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def order(reg):
    return tuple(map(int, re.search(r"(\d{4}):(\d+)", reg).groups()))


def filename(reg):
    return reg.replace(" ", "-").replace(":", "-") + ".txt"


def main():
    groups = defaultdict(list)
    for row in read("catalog.csv") + read("supporting-catalog.csv"):
        if row["scope"] in {"candidate", "supporting original"} and row["base_reg"] not in EXCLUDED:
            groups[row["base_reg"]].append(row)
    ocr = {row["reg"]: row["text_file"] for row in read("ocr.csv")}
    outputs, sources = [], []
    (DEST / "txt").mkdir(parents=True, exist_ok=True)
    for reg, rows in sorted(groups.items(), key=lambda item: (order(item[0]), item[0])):
        def issue(row):
            return row["actual_printed_reg"] or row["printed_reg"]

        def full(row):
            return row["download_status"] in ("base text", "printed reprint") or (
                row["download_status"] == "image-only" and issue(row) == reg)

        base = max((row for row in rows if full(row)), key=lambda row: order(issue(row)))
        selected = [base] + sorted(
            (row for row in rows if row is not base and (
                order(issue(row)) > order(issue(base)) or row["download_status"].startswith("annex"))),
            key=lambda row: order(issue(row)))
        parts = []
        for row in selected:
            printed = issue(row)
            is_ocr = row["download_status"] == "image-only"
            if is_ocr:
                key = printed
                if printed == "LSFS 1986:18":
                    key += f" [base {reg}]"
                path = SOURCE / ocr[key]
            else:
                label = row["printed_reg"].replace(" ", "-").replace(":", "-")
                path = SOURCE / "issues" / (label + ".txt")
            content = path.read_text(encoding="utf-8")
            if not content.strip():
                raise ValueError(f"Empty issue: {path}")
            parts.append(content)
            sources.append(dict(reg=reg, printed_doc=printed, path=str(path.relative_to(ROOT)),
                                source_url=row["source_url"], extraction="ocr" if is_ocr else "text"))
        text_file = "txt/" + filename(reg)
        (DEST / text_file).write_text("\n\n".join(parts), encoding="utf-8")
        version = "printed " + issue(base)
        if len(selected) > 1:
            version += "; followed by " + ", ".join(issue(row) for row in selected[1:])
        if any(row["download_status"] == "image-only" for row in selected):
            version += "; unverified OCR"
        kind = "base+amendments" if len(selected) > 1 else (
            "consolidated" if base["download_status"] == "printed reprint" else "base-only")
        outputs.append(dict(reg=reg, title=base["title"], text_file=text_file, text_kind=kind,
                            version_note=version, source_url=base["source_url"], retrieved="2026-12-10"))
    for name, rows in [("docs.csv", outputs), ("issues.csv", sources)]:
        with (DEST / name).open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
    print(f"SJVFS: {len(outputs)} regulations; {len(sources)} issue records")


if __name__ == "__main__":
    main()
