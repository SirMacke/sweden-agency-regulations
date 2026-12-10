#!/usr/bin/env python3
"""Import complete SKVFS/RSFS amendment chains from browser and archive texts, offline."""
import csv
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "incoming/SKVFS"
ARCHIVE = ROOT / "incoming/SKVFS-archive"
DEST = ROOT / "work/SKVFS"
# Complete official prints delivered after the frozen archive snapshot.
ADDITIONAL_BASES = {f"SKVFS 2025:{n}" for n in range(26, 30)}


def read(name, source=SOURCE):
    with (source / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def order(reg):
    return tuple(map(int, re.search(r"(\d{4}):(\d+)", reg).groups()))


def issue_path(reg):
    return "txt/" + reg.replace(" ", "-").replace(":", "-") + ".txt"


def title(content, reg):
    lines = [re.split(r"\s{2,}", line.strip().replace("föreskrifterom", "föreskrifter om"))[0]
             for line in content.splitlines() if line.strip()]
    for i, line in enumerate(lines):
        if re.match(r"(?:Skatteverkets|Riksskatteverkets) föreskrifter(?:\b|$)", line) and "författningssamling" not in line:
            parts = []
            for line in lines[i:]:
                if re.match(r"(?:beslutade|Skatteverket föreskriver|Riksskatteverket föreskriver)", line):
                    break
                parts.append(line)
                if line.endswith(";"):
                    break
            return " ".join(parts)
    return reg


def main():
    groups = defaultdict(list)
    for row in read("coverage.csv", ARCHIVE):
        groups[row["base_reg"] or row["reg"]].append(row)
    complete = {reg for reg, issues in groups.items()
                if all(r["status"] in {"obtained-before", "wayback-official"} for r in issues)}
    # Keep the archive snapshot fixed, extending it only with the four
    # subsequently delivered official prints included in batch 19.
    delivered_complete = {reg for reg in complete
                          if all(r["status"] == "obtained-before" for r in groups[reg])}
    complete |= ADDITIONAL_BASES
    delivered_complete |= ADDITIONAL_BASES
    docs = [d for d in read("docs.csv") if d["reg"] in delivered_complete]
    status = read("fetch-status.csv")
    printed = {(r["reg"], r["source_url"]) for r in read("pdfs.csv")}
    if {d["reg"] for d in docs} != delivered_complete:
        raise ValueError("Complete browser delivery set mismatch")
    sources = []
    (DEST / "txt").mkdir(parents=True, exist_ok=True)
    for doc in docs:
        reg = doc["reg"]
        issues = [r for r in status if r["reg"] == reg or r["base_reg"] == reg]
        issues.sort(key=lambda r: order(r["reg"]))
        if [r["reg"] for r in issues] != sorted((r["reg"] for r in groups[reg]), key=order) or any(
            r["number_in_text"] != "yes" for r in issues
        ):
            raise ValueError(f"Incomplete issue delivery: {reg}")
        if reg in ADDITIONAL_BASES and any(
            r["source"] != "printed PDF" or (r["reg"], r["pdf_url"]) not in printed for r in issues
        ):
            raise ValueError(f"Missing official print metadata: {reg}")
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
    previous = {d["reg"] for d in docs}
    delivered = {r["reg"]: r for r in status}
    archived = {r["issue"]: r for r in read("pdfs.csv", ARCHIVE)}
    for reg, issues in groups.items():
        if reg in previous or reg not in complete:
            continue
        issues.sort(key=lambda r: order(r["reg"]))
        if issues[0]["reg"] != reg:
            raise ValueError(f"Missing base issue: {reg}")
        parts = []
        for issue in issues:
            name = issue["reg"]
            is_archive = issue["status"] == "wayback-official"
            path = (ARCHIVE if is_archive else SOURCE) / issue_path(name)
            content = path.read_text(encoding="utf-8")
            if not content.strip() or re.search(r"(?m)^=== AMENDMENT", content):
                raise ValueError(f"Invalid standalone issue: {name}")
            if is_archive:
                meta = archived[name]
                if meta["reg"] != reg or meta["snapshot_url"] != issue["source_url"] or meta["text_layer"] != "yes":
                    raise ValueError(f"Archive metadata mismatch: {name}")
                extraction = "Wayback official PDF text layer"
            else:
                if delivered[name]["number_in_text"] != "yes":
                    raise ValueError(f"Incomplete issue delivery: {name}")
                extraction = delivered[name]["source"]
            sources.append(dict(reg=reg, printed_doc=name, source_url=issue["source_url"], extraction=extraction))
            parts.append(content)
        content = parts[0] + "".join(f"\n\n=== AMENDMENT {issue['reg']} ===\n\n{part}" for issue, part in zip(issues[1:], parts[1:]))
        path = issue_path(reg)
        (DEST / path).write_text(content, encoding="utf-8")
        docs.append(dict(reg=reg, title=title(parts[0], reg), text_file=path,
                         text_kind="base+amendments" if len(issues) > 1 else "base-only",
                         version_note=("1 January 2026 register; amendments: " + ", ".join(r["reg"] for r in issues[1:]) if len(issues) > 1 else "1 January 2026 register; no amendments listed"),
                         source_url=issues[0]["source_url"], retrieved="2026-12-10"))
    if {d["reg"] for d in docs} != complete:
        raise ValueError("Complete regulation set mismatch")
    for name, rows in [("docs.csv", docs), ("issues.csv", sources)]:
        with (DEST / name).open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
    print(f"SKVFS: {len(docs)} regulations; {len(sources)} issue records")


if __name__ == "__main__":
    main()
