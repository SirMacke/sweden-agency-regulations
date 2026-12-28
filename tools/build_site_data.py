#!/usr/bin/env python3
"""Generate the static pilot site's JSON from the repository's audit data."""
import argparse
import sys
import json
import statistics
import re
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from audit_data import ROOT, checked, consolidation_diffs, print_checks, read_csv, registry, verified_typos

OUT = ROOT / "site/data"


def write_json(name, value):
    (OUT / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                            encoding="utf-8")


def reviewed_citations():
    """Only the separately reviewed December selection, never the scanner queues."""
    rows = read_csv("results/reviewed-citations.csv")
    expected = {f"B{i:02}": "bemyndigande" for i in range(1, 28)}
    expected.update({"F01": "eu_artikel", "F02": "eu_artikel"})
    expected.update({f"EU-{n:02}": "eu_upphavd" for n in [*range(1, 11), 13]})
    if len(rows) != len(expected) or {r["id"]: r["category"] for r in rows} != expected:
        raise ValueError("Unexpected reviewed citation IDs or categories")
    for row in rows:
        if (row["lean_proof"] != "no" or row["reviewed"] != ("2026-12-25" if row["category"] == "eu_upphavd" else "2026-12-24")
                or not re.fullmatch(r"[1-9][0-9]*", row["page"])
                or not re.fullmatch(r"[0-9a-f]{64}", row["sha256"])
                or not all(row[k].startswith("https://") for k in ("source_url", "comparison_url"))
                or not all(row[k].strip() for k in ("decision", "base", "provision", "excerpt_sv", "observation_sv"))):
            raise ValueError(f"Invalid reviewed citation {row['id']}")
    return sorted(rows, key=lambda r: r["id"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--phase1", action="store_true", help="reproduce the original Phase 1 JSON schema and data")
    args = parser.parse_args()
    rows = registry(args.phase1)
    selected = checked(rows)
    collections_by_dir = {r["dir"]: r["prefix"] for r in selected}
    by_prefix = {r["prefix"]: r for r in rows}
    inventory = read_csv("data/inventory.csv")
    findings = read_csv("data/findings.csv")
    if args.phase1:
        findings = [r for r in findings if r["coll"] in collections_by_dir]
    elif unknown := {r["coll"] for r in findings} - collections_by_dir.keys():
        raise ValueError(f"Findings outside checked registry: {sorted(unknown)}")
    prints = print_checks()
    # The report identifies the date / repealing instrument in its note for
    # these rows even though the dedicated CSV columns are empty.
    repeal_details = {
        "BFS-3": ("2017-02-28", ""),  # expired at the end of this day
        "FFFS-5": ("2016-07-01", "2016:121"),
        "FFFS-7": ("2016-07-01", "2016:121"),
        **{f"SOS-{n}": ("2023-01-01", "2022:915") for n in (9, 10, 12, 16, 17)},
    }
    public = []
    for r in findings:
        if r["status"] != "confirmed":
            continue
        print_check = prints.get(r["id"])
        if not print_check or print_check["found"] != "yes":
            raise ValueError(f"Confirmed finding lacks a positive print check: {r['id']}")
        date, by = repeal_details.get(r["id"], (r["repealed"], r["replaced_by"]))
        public.append({
            "id": r["id"], "collection": collections_by_dir[r["coll"]], "reg": r["reg"],
            "provision": r["prov"], "words": r["words"], "cited_act": r["cited_title"],
            "repealed": date, "repealed_by": "SFS " + by if by else "",
            "class": r["class"], "note_sv": r["note"],
            "printed_doc": print_check["printed_doc"], "lean_module": f"AgencyLaw.F.{r['coll']}",
        })

    typos = [{"collection": collections_by_dir[c], "reg": r["reg"], "provision": r["prov"], "note_sv": r["note"]}
             for c, r in verified_typos(selected, prints)]
    diffs = [{"id": r["id"], "collection": collections_by_dir[c], "reg": r["reg"],
              "provision": r["prov"], "printed_doc": r["printed_doc"].replace("|", "/"), "note_sv": r["note"]}
             for c, r in consolidation_diffs(selected, prints)]

    # English notes (data/notes_en.csv: id,note_en) are optional; the page falls back to note_sv.
    notes_en = {}
    if (ROOT / "data/notes_en.csv").exists():
        notes_en = {r["id"]: r["note_en"] for r in read_csv("data/notes_en.csv") if r["note_en"].strip()}
    for item in public + diffs:
        if item["id"] in notes_en:
            item["note_en"] = notes_en[item["id"]]
    for item in typos:
        key = "TYPO-" + item["reg"]
        if key in notes_en:
            item["note_en"] = notes_en[key]

    sample = [int(r["listing_designations"]) for r in inventory
              if r["kind"].startswith("central") and int(r["listing_designations"] or 0) > 0]
    median = int(statistics.median(sample))
    finding_counts = Counter(r["collection"] for r in public)
    collections = []
    for r in inventory:
        prefix = r["prefix"]
        kind = r["kind"].split()[0].lower()
        agency = r["agency"].replace(" (joint collection)", " (gemensam samling)")
        count, method = 0, ""
        record = by_prefix.get(prefix, {})
        if record.get("in_force"):
            count = int(record["in_force"])
        elif prefix in ("DMYFS", "MTTAFS"):
            method = "Planerad samling från januari 2027; antas ha 0 gällande författningar i december 2026."
        elif kind == "county":
            count, method = 200, "Schablon: 200 författningar per län."
        elif int(r["listing_designations"] or 0) > 0:
            count = int(r["listing_designations"])
            method = "Antal beteckningar på listsidan (kan omfatta ändringar och upphävda författningar)."
        else:
            count = median
            method = f"Medianen ({median}) av positiva antal beteckningar på centrala listsidor."
        if record.get("estimate_note"):
            method = (method + " " + record["estimate_note"]).strip()
        scope = record.get("scope_sv", "")
        if record.get("status") == "skipped":
            reason = "Ej granskad: " + record["skip_reason"]
            scope = reason
            method = (method + " " + reason).strip()
        name = "Gemensamma författningssamlingen" if prefix == "HSLF-FS" else f"Författningssamling – {agency}"
        collections.append({
            "prefix": prefix, "name": name, "agency": agency, "kind": kind,
            "in_force": count, "in_force_is_estimate": bool(method), "estimate_method": method,
            "status": "findings" if finding_counts[prefix] else "checked_clean" if record.get("status") == "checked" else "not_checked",
            "checked_scope": scope, "findings": finding_counts[prefix], "url": r["url"],
        })

    classes = Counter(r["class"] for r in public)
    dates = sorted(r["fetched"] for r in selected if r["fetched"])
    summary = {
        "collections": len(collections),
        "checked": len(selected),
        "regulations_checked": sum(int(r["regs_checked"]) for r in selected),
        "citations_read": sum(len(read_csv(f"data/citations/{c}.csv")) for c in collections_by_dir),
        "candidates": sum(len(read_csv(f"data/verified/{c}-candidates.csv")) for c in collections_by_dir),
        "findings_live": classes["live"], "findings_legacy": classes["legacy"],
        "typos": len(typos), "consolidation_diffs": len(diffs),
        "withdrawn_after_print_check": sum(r["status"] == "withdrawn" for r in findings),
        "date": dates[-1],
        **({} if args.phase1 else {"date_first": dates[0], "date_last": dates[-1]}),
        "links": {
            "lean-swedish-law": "https://github.com/GustavFredrikson/lean-swedish-law",
            "lexifina/sweden-law": "https://github.com/lexifina/sweden-law",
            "harald_schilly_map": "https://dev.harald.schil.ly/austrian-law-lean/karte.html",
        },
    }
    assert len(collections) == len({r["prefix"] for r in collections})
    assert by_prefix.keys() <= {r["prefix"] for r in collections}
    assert set(r["kind"] for r in collections) == {"central", "county", "riksdag"}
    assert len(public) == sum(r["findings"] for r in collections)
    OUT.mkdir(parents=True, exist_ok=True)
    write_json("collections.json", collections)
    write_json("findings.json", {"findings": public, "typos": typos, "consolidation_diffs": diffs})
    write_json("summary.json", summary)
    if not args.phase1:
        write_json("reviewed-citations.json", reviewed_citations())


if __name__ == "__main__":
    main()
