#!/usr/bin/env python3
"""Export results and source pins (stdlib only; no network or Lean build).

Usage: python3 -I tools/export_results.py [--sweden-law /path/to/sweden-law]

The findings/print-check intersection is authoritative. Verification rows alone
never qualify for publication. Prefer archived scanner inputs; when only a
verification file has been archived, export its rows without scanner details.
"""
import argparse
import csv
import json
import subprocess
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results"
V = ROOT / "data" / "verified"


def checked_dirs():
    """Collection directories recorded as checked in data/checked.csv."""
    import csv
    with open(ROOT / "data" / "checked.csv", encoding="utf-8", newline="") as fh:
        return {r["dir"] for r in csv.DictReader(fh) if r["status"] == "checked"}
SITE_NAME = {"SOS": "HSLF-FS"}  # Socialstyrelsen's SOSFS and HSLF-FS
PHASE1 = {"BFS", "FFFS", "SOS"}
COLUMNS = [
    "id", "collection", "regulation", "provision", "cited_sfs", "cited_title",
    "repealed", "replaced_by", "class", "printed_doc", "printed_url", "lean_module",
]
# Two BFS typos have no per-candidate verification file; see RAPPORT.md.
BFS_TYPOS = {("BFS 2011:19", "2011:388"), ("BFS 2013:7", "2011:388")}


def read(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def key(r):
    return (r["reg"], r["cited_sfs"], r["kap"].replace(" ", ""), r["par"].replace(" ", ""))


def collection(c):
    return SITE_NAME.get(c, c)


def write_json(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
                    encoding="utf-8")


def source_commit(sweden_law):
    manifest = json.loads((ROOT / "lake-manifest.json").read_text(encoding="utf-8"))
    kernel = next(p["rev"] for p in manifest["packages"] if p["name"] == "SweLaw")
    statute = subprocess.check_output(
        ["git", "-C", str(sweden_law), "rev-parse", "HEAD"], text=True
    ).strip()
    docs = {p.name.removesuffix("-docs.csv"): p
            for p in (ROOT / "data" / "citations").glob("*-docs.csv")}
    # Archived manifests take precedence over transient work manifests.
    for p in sorted((ROOT / "work").glob("*/docs.csv")):
        docs.setdefault(p.parent.name, p)
    # Only collections recorded as checked in data/checked.csv (work in progress stays out).
    docs = {c: p for c, p in docs.items() if c in checked_dirs()}
    lines = [f"lean-swedish-law {kernel}", f"lexifina/sweden-law {statute}"]
    for coll, path in sorted(docs.items()):
        dates = sorted({r["retrieved"] for r in read(path) if r["retrieved"]})
        if dates:
            lines.append(f"retrieved {coll} {','.join(dates)}")
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sweden-law", type=Path, default=Path.home() / "src" / "sweden-law")
    args = parser.parse_args()
    pins = source_commit(args.sweden_law)

    findings = read(ROOT / "data" / "findings.csv")
    print_rows = read(V / "print_check.csv")
    prints = {r["id"]: r for r in print_rows}

    # Published findings: both conditions must hold, regardless of phase.
    pub = []
    published_ids = set()
    for f in findings:
        pc = prints.get(f["id"])
        if f["status"] != "confirmed" or not pc or pc["found"] != "yes":
            continue
        published_ids.add(f["id"])
        pub.append({
            "id": f["id"], "collection": collection(f["coll"]), "regulation": f["reg"],
            "provision": f["prov"], "cited_sfs": f["cites"], "cited_title": f["cited_title"],
            "repealed": f["repealed"], "replaced_by": f["replaced_by"], "class": f["class"],
            "printed_doc": pc["printed_doc"], "printed_url": pc["printed_url"],
            "lean_module": f"AgencyLaw.F.{f['coll'].replace('-', '')}",
        })
    pub.sort(key=lambda r: (r["collection"], r["id"].rsplit("-", 1)[0],
                            r["id"].rsplit("-", 1)[1].startswith("S"),
                            int(r["id"].rsplit("-", 1)[1].removeprefix("S"))))

    # Scanner rows and verification rows use different keys from findings.csv.
    # Match scanner quotes exactly within the collection; for verification-only
    # rows the regulation, cited act and source provision must identify a unique finding.
    by_quote = defaultdict(list)
    by_prov = defaultdict(list)
    for f in findings:
        base = (f["coll"], f["reg"], f["cites"])
        by_quote[base + (f["words"],)].append(f)
        by_prov[base + (f["prov"],)].append(f)

    scanners = {p.name.removesuffix("-candidates.csv"): read(p)
                for p in sorted(V.glob("*-candidates.csv"))}
    verified = {}
    for p in sorted(V.glob("*.csv")):
        if p.name.endswith("-candidates.csv") or p.name == "print_check.csv":
            continue
        rows = read(p)
        if rows and {"reg", "cited_sfs", "kap", "par", "status"} <= rows[0].keys():
            by_key = defaultdict(list)
            for r in rows:
                by_key[key(r)].append(r)
            verified[p.stem] = by_key

    cand_rows = []
    totals = Counter()
    excluded = Counter()
    for c in sorted((scanners.keys() | verified.keys()) & checked_dirs()):
        ver = verified.get(c, {})
        # Distinct printed provisions can cite the same act without a paragraph
        # reference. Their verification and scanner rows are archived in the
        # same occurrence order (for example TSFS 2012:67's two title typos).
        rows = []
        for r in scanners.get(c, []):
            matches = ver.get(key(r), [])
            rows.append((r, matches.pop(0) if matches else None))
        rows.extend((None, v) for matches in ver.values() for v in matches)
        totals[c] = len(rows)
        for r, v in rows:
            base = (c, (r or v)["reg"], (r or v)["cited_sfs"])
            matches = (by_quote[base + (r["words"],)] if r is not None
                       else by_prov[base + (v["prov"],)])
            if len(matches) > 1 and v:
                matches = [f for f in matches if f["prov"] == v["prov"]]
            if len(matches) == 1 and matches[0]["id"] in published_ids:
                excluded[c] += 1
                continue
            f = matches[0] if len(matches) == 1 else None
            pc = prints.get(f["id"]) if f else None
            if f:
                if f["status"] == "withdrawn":
                    status = "withdrawn_after_print_check"
                elif f["status"] == "confirmed":
                    status = "confirmed_without_positive_print_check"
                else:
                    status = f["status"]
            elif v:
                status = v["status"]
                if status == "confirmed":
                    status = "confirmed_not_in_findings"
                    # Phase 2 print checks may precede import into findings.csv.
                    # For display only: never infer publication from this match.
                    matches_pc = [p for p in print_rows if p["id"].startswith(f"P2-{c}-")
                                  and p["reg"] == v["reg"] and p["prov"] == v["prov"]]
                    if len(matches_pc) == 1:
                        pc = matches_pc[0]
                elif status == "typo":
                    pc = prints.get(f"TYPO-{v['reg']} ({v['prov']})") or prints.get("TYPO-" + v["reg"])
                    if pc and pc["found"] == "no":
                        status = "typo_consolidated_only"
                elif status == "unverified":
                    matches_pc = [p for p in print_rows
                                  if p["reg"] == v["reg"] and p["prov"] == v["prov"]
                                  and p["found"] == "unclear"]
                    if len(matches_pc) == 1:
                        pc = matches_pc[0]
            elif c == "BFS" and base[1:] in BFS_TYPOS:
                status = "typo"
            else:
                status = "no_per_candidate_record"
            row = r or v
            rec = {
                "label": "unverified candidate, not a published finding",
                "published_finding": False,
                "collection": collection(c),
                "regulation": row["reg"], "cited_sfs": row["cited_sfs"],
                "chapter": row["kap"], "paragraph": row["par"],
                "scanner_record_available": r is not None,
                "words": (r or {}).get("words", ""),
                "scanner_verdict": (r or {}).get("verdict", ""),
                "scanner_context": (r or {}).get("context", ""),
                "occurrences": int(r["occurrences"] or 1) if r else None,
                "text_kind": (r or {}).get("text_kind", ""),
                "version_note": (r or {}).get("version_note", ""),
                "sentence": (r or {}).get("sentence", ""),
                "source_url": (r or {}).get("source_url", ""),
                "verification_status": status,
                "verification_class": (v or {}).get("class", "") or (f or {}).get("class", ""),
                "verification_provision": (v or {}).get("prov", "") or (f or {}).get("prov", ""),
                "verification_note": (f["note"] if status == "withdrawn_after_review" else
                                      (v or {}).get("note", "") or (f or {}).get("note", "")),
                "finding_id": f["id"] if f else "",
                "print_check_id": pc["id"] if pc else "",
                "print_check_found": pc["found"] if pc else "",
                "print_check_document": pc["printed_doc"] if pc else "",
                "print_check_url": pc["printed_url"] if pc else "",
                "print_check_note": pc["note"] if pc else "",
            }
            cand_rows.append(rec)
    cand_rows.sort(key=lambda r: (r["collection"], r["regulation"], r["cited_sfs"],
                                  r["chapter"], r["paragraph"], r["words"]))

    summary = {
        "published_findings": len(pub),
        "published_by_class": dict(Counter(r["class"] for r in pub)),
        "published_by_collection": dict(Counter(r["collection"] for r in pub)),
        "candidates_not_published": len(cand_rows),
        "candidates_not_published_by_collection": dict(Counter(r["collection"] for r in cand_rows)),
        "candidates_not_published_by_status": dict(Counter(r["verification_status"] for r in cand_rows)),
        "candidates_total": sum(totals.values()),
        "phase1": {
            "candidates_total": sum(totals[c] for c in PHASE1),
            "published_findings": sum(f["id"] in published_ids and f["coll"] in PHASE1 for f in findings),
            "published_by_class": dict(Counter(f["class"] for f in findings
                if f["id"] in published_ids and f["coll"] in PHASE1)),
        },
    }
    assert sum(totals.values()) == len(cand_rows) + sum(excluded.values())
    OUT.mkdir(exist_ok=True)
    with (OUT / "findings.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=COLUMNS, lineterminator="\n")
        w.writeheader()
        w.writerows(pub)
    with (OUT / "candidates.jsonl").open("w", encoding="utf-8", newline="\n") as fh:
        for rec in cand_rows:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
    write_json(OUT / "summary.json", summary)
    (ROOT / "SOURCE_COMMIT").write_text(pins, encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
