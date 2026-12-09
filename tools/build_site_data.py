#!/usr/bin/env python3
"""Generate the static pilot site's JSON from the repository's audit data."""
import csv
import json
import statistics
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "site/data"
COLLECTIONS = {"BFS": "BFS", "FFFS": "FFFS", "SOS": "HSLF-FS"}
CHECKED = {"BFS": 50, "FFFS": 69, "HSLF-FS": 101}


def read_csv(path):
    with (ROOT / path).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write_json(name, value):
    (OUT / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                            encoding="utf-8")


def report_table(heading):
    """Return the rows of a named Markdown table, preserving its Swedish wording."""
    report = (ROOT / "RAPPORT.md").read_text(encoding="utf-8")
    section = report.split("### " + heading + "\n", 1)[1].split("\n### ", 1)[0]
    lines = [line for line in section.splitlines() if line.startswith("|")]
    return [[cell.strip() for cell in line.strip("|").split("|")] for line in lines[2:]]


def main():
    inventory = read_csv("data/inventory.csv")
    findings = read_csv("data/findings.csv")
    print_checks = {r["id"]: r for r in read_csv("data/verified/print_check.csv")}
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
        print_check = print_checks.get(r["id"])
        if not print_check or print_check["found"] != "yes":
            raise ValueError(f"Confirmed finding lacks a positive print check: {r['id']}")
        date, by = repeal_details.get(r["id"], (r["repealed"], r["replaced_by"]))
        public.append({
            "id": r["id"], "collection": COLLECTIONS[r["coll"]], "reg": r["reg"],
            "provision": r["prov"], "words": r["words"], "cited_act": r["cited_title"],
            "repealed": date, "repealed_by": "SFS " + by if by else "",
            "class": r["class"], "note_sv": r["note"],
            "printed_doc": print_check["printed_doc"], "lean_module": f"AgencyLaw.F.{r['coll']}",
        })

    # The report distinguishes typos that survived the print check
    # from differences in the online consolidated version.
    verified_typos = {
        r["reg"]: r
        for coll in ("FFFS", "SOS")
        for r in read_csv(f"data/verified/{coll}.csv")
        if r["status"] == "typo"
    }
    typos = []
    for coll, reg, prov, note in report_table("Felskrivna SFS-nummer (inte bevisade i Lean)"):
        if coll != "BFS":
            assert verified_typos[reg]["note"] == note
            assert print_checks[f"TYPO-{reg}"]["found"] == "yes"
        typos.append({"collection": COLLECTIONS[coll], "reg": reg, "provision": prov, "note_sv": note})
    diffs = []
    for id_, reg, printed_doc, note in report_table("Konsoliderad version avviker från tryckt text (inte bevisade i Lean)"):
        assert print_checks[id_]["found"] == "no"
        coll = "FFFS" if reg.startswith("FFFS ") else "SOS"
        diffs.append({"id": id_, "collection": COLLECTIONS[coll], "reg": reg,
                      "provision": print_checks[id_]["prov"], "printed_doc": printed_doc, "note_sv": note})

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
        if prefix == "BFS":
            count = 53
        elif prefix == "FFFS":
            count = 132
        elif prefix in ("DMYFS", "MTTAFS"):
            method = "Planerad samling från januari 2027; antas ha 0 gällande författningar i december 2026."
        elif kind == "county":
            count, method = 200, "Schablon: 200 författningar per län."
        elif int(r["listing_designations"] or 0) > 0:
            count = int(r["listing_designations"])
            method = "Antal beteckningar på listsidan (kan omfatta ändringar och upphävda författningar)."
            if prefix == "HSLF-FS":
                method += " Avser den gemensamma listasidan; 101 är Socialstyrelsens granskade del (inkl. SOSFS)."
        else:
            count = median
            method = f"Medianen ({median}) av positiva antal beteckningar på centrala listsidor."
        scope = {
            "BFS": "50 av 53 grundförfattningar; 3 rena upphävanden utelämnade.",
            "FFFS": "69 av 132 grundförfattningar; 49 rena upphävanden och 14 rena allmänna råd utelämnade.",
            "HSLF-FS": "Socialstyrelsens egna föreskrifter (101 i SOSFS och HSLF-FS); övriga myndigheter i den gemensamma samlingen ej granskade.",
        }.get(prefix, "")
        name = "Gemensamma författningssamlingen" if prefix == "HSLF-FS" else f"Författningssamling – {agency}"
        collections.append({
            "prefix": prefix, "name": name, "agency": agency, "kind": kind,
            "in_force": count, "in_force_is_estimate": bool(method), "estimate_method": method,
            "status": "findings" if finding_counts[prefix] else "checked_clean" if prefix in CHECKED else "not_checked",
            "checked_scope": scope, "findings": finding_counts[prefix], "url": r["url"],
        })

    classes = Counter(r["class"] for r in public)
    summary = {
        "collections": len(collections),
        "checked": len(CHECKED),
        "regulations_checked": sum(CHECKED.values()),
        "citations_read": sum(len(read_csv(f"data/citations/{c}.csv")) for c in COLLECTIONS),
        "candidates": sum(len(read_csv(f"data/verified/{c}-candidates.csv")) for c in COLLECTIONS),
        "findings_live": classes["live"], "findings_legacy": classes["legacy"],
        "typos": len(typos), "consolidation_diffs": len(diffs),
        "withdrawn_after_print_check": sum(r["status"] == "withdrawn" for r in findings),
        "date": "2026-12-09",
        "links": {
            "lean-swedish-law": "https://github.com/GustavFredrikson/lean-swedish-law",
            "lexifina/sweden-law": "https://github.com/lexifina/sweden-law",
            "harald_schilly_map": "https://dev.harald.schil.ly/austrian-law-lean/karte.html",
        },
    }
    assert len(collections) == len({r["prefix"] for r in collections}) == 91
    assert set(r["kind"] for r in collections) == {"central", "county", "riksdag"}
    assert len(public) == sum(r["findings"] for r in collections)
    OUT.mkdir(parents=True, exist_ok=True)
    write_json("collections.json", collections)
    write_json("findings.json", {"findings": public, "typos": typos, "consolidation_diffs": diffs})
    write_json("summary.json", summary)


if __name__ == "__main__":
    main()
