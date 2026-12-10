#!/usr/bin/env python3
"""Build the separate municipal data preview from final, second-reviewed batches."""
import argparse
import csv
import json
import re
import unicodedata
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/kommun"
PILOT = ROOT / "data/kommun_pilot"

FIELDS = [
    "id", "verdict_id", "municipality", "kommunkod", "document_title",
    "document_type", "reg", "decision_date", "in_force_date", "decision_note",
    "in_force_note", "provision", "cited_sfs", "cited_title", "cited_chapter",
    "cited_section", "repealed", "repealed_by", "class", "list_only",
    "printed_pdf_url", "page", "quote", "note_sv", "note_en",
]
TYPO_FIELDS = [f for f in FIELDS if f not in ("class", "repealed", "repealed_by")] + ["correct_sfs"]


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path, fields, rows):
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


def slug(name):
    ascii_name = unicodedata.normalize("NFKD", name.casefold())
    return re.sub(r"[^a-z0-9]", "", ascii_name)


def unique(rows, label):
    if len(rows) != 1:
        raise ValueError(f"{label}: expected one match, got {len(rows)}")
    return rows[0]


def indexed(rows, key):
    result = {}
    for row in rows:
        value = row[key]
        if value in result:
            raise ValueError(f"Duplicate {key}: {value}")
        result[value] = row
    return result


def norm_section(value):
    return re.sub(r"\s+", "", value)


def date_from(text):
    # Do not mistake a rollout date, web update or filename hint for commencement.
    match = re.match(r"(?:issued )?(\d{4}-\d{2}-\d{2})\b", text)
    return match[1] if match else ""


def key_order(value):
    return tuple(map(int, re.fullmatch(r"M(\d+)-(\d+)", value).groups()))


def sfs_details(sfs, verification, publication, laws, amendments, index):
    law = laws[sfs]
    entry = index["sfs-" + sfs.replace(":", "-")]
    if entry["status"] == "repealed":
        if not law["repealed"] or not law["repealed_by"]:
            raise ValueError(f"Missing repeal metadata: {sfs}")
        return law["title"], law["repealed"], law["repealed_by"]

    # A removed/missing provision of a still-current act is not an act repeal.
    # Use the reviewed amending instrument, not the 'replaced by' current act.
    instruments = [a.strip() for a in (publication.get("repealed_by") or verification["replaced_by"]).split(";")
                   if a.strip() and a.strip() != sfs]
    if not instruments:
        return law["title"], "", ""  # e.g. a section that never existed
    by = unique(instruments, f"{sfs}: provision repeal instrument")
    amendment = unique([a for a in amendments if a["law"] == sfs and a["amending_sfs"] == by],
                       f"{sfs}: amendment {by}")
    date = date_from(amendment["in_force"])
    if not date:
        raise ValueError(f"Missing amendment commencement: {by}")
    return law["title"], date, by


def new_finding_id(verdict_id, code, ids, counters):
    if verdict_id in ids:
        value = ids[verdict_id]
        if not value.startswith(f"K-{code}-"):
            raise ValueError(f"{verdict_id}: municipality changed for {value}")
        return value
    counters[code] += 1
    value = f"K-{code}-{counters[code]}"
    ids[verdict_id] = value
    return value


def batch_path(batch, stem):
    return PILOT / f"{stem}.csv" if batch == "M0" else DATA / f"{stem}_{batch}.csv"


def coverage(batch, municipalities, documents):
    metrics_path = batch_path(batch, "metrics")
    metrics = {slug(r["municipality"]): r for r in read_csv(metrics_path)} if metrics_path.exists() else {}
    counts = Counter(slug(d["municipality"]) for d in documents)
    queue = (ROOT / "docs/browser-queue.md").read_text(encoding="utf-8")
    result = {}
    for m in municipalities:
        name = slug(m["name"])
        count = counts[name]
        if name in metrics:
            metric = metrics[name]
            if int(metric["documents"]) != count:
                raise ValueError(f"{batch}/{name}: document count mismatch")
            citations = int(metric["citations"])
        elif count:
            citations = len(read_csv(ROOT / "work/kommun" / name / "citations.csv"))
        else:
            citations = 0
        # Retain municipalities unavailable in this reviewed batch; never interpret
        # a blocked site as a clean scan. A partial block can coexist with documents.
        if batch == "M0":
            # Frozen pilot coverage (municipal-pilot-summary.md). Browser
            # retrieval later does not change the already reviewed M0 sample.
            blocked = name in {"goteborg", "arjeplog"}
        elif name in metrics and "blocked" in metrics[name]:
            blocked = metrics[name]["blocked"] == "yes"
        else:
            blocked = any(f"incoming/kommun/{name}/" in line and (not count or "| open |" in line)
                          for line in queue.splitlines())
        result[name] = {
            "municipality": m["name"], "kommunkod": m["kommunkod"], "county": m["county"],
            "batch": batch, "documents": count, "citations": citations,
            "checked": bool(count), "blocked": blocked,
            "findings": 0, "live": 0, "list_only": 0, "operative_live": 0,
            "typos": 0, "held": 0, "historical": 0,
        }
    if counts.keys() - result.keys():
        raise ValueError(f"{batch}: documents outside batch")
    return result


def build(laws_path):
    municipalities = read_csv(ROOT / "docs/collections/kommuner.csv")
    laws = indexed(read_csv(laws_path), "sfs")
    amendments = read_csv(laws_path.parent / "data/amendments.csv")
    index = json.loads((ROOT / "build/sfs_index.json").read_text(encoding="utf-8"))
    ids_path = DATA / "ids.csv"
    ids = ({k: r["id"] for k, r in indexed(read_csv(ids_path), "verdict_id").items()}
           if ids_path.exists() else {})
    if len(set(ids.values())) != len(ids):
        raise ValueError("Duplicate finding ID in ids.csv")
    counters = Counter()
    for value in ids.values():
        match = re.fullmatch(r"K-(\d{4})-([1-9]\d*)", value)
        if not match:
            raise ValueError(f"Invalid finding ID: {value}")
        code, number = match.groups()
        counters[code] = max(counters[code], int(number))

    batches = sorted(DATA.glob("final_verdicts_M*.csv"),
                     key=lambda p: int(p.stem.rsplit("M", 1)[1]))
    if not batches:
        raise ValueError("No final municipal verdicts")
    findings, typos, places = [], [], {}
    seen = set()
    for path in batches:
        batch = path.stem.split("_")[-1]
        documents = read_csv(batch_path(batch, "documents"))
        manifest = read_csv(batch_path(batch, "manifest"))
        prints = read_csv(batch_path(batch, "print_check"))
        publication = indexed(read_csv(DATA / f"publication_{batch}.csv"), "id")
        local = coverage(batch, [m for m in municipalities if m["batch"] == batch], documents)
        if not local or places.keys() & local.keys():
            raise ValueError(f"{batch}: missing or repeated municipality registry entries")
        places.update(local)
        verified_dir = (PILOT if batch == "M0" else DATA) / "verified"

        for v in sorted(read_csv(path), key=lambda r: key_order(r["id"])):
            vid, name = v["id"], slug(v["coll"])
            if vid in seen or vid.split("-")[0] != batch:
                raise ValueError(f"Unexpected or repeated verdict id: {vid}")
            seen.add(vid)
            place = local[name]
            if v["status"] == "historical":
                place["historical"] += 1
            if (v["status"] in ("unverified", "held") or v["verdict"] == "hold"
                    or v.get("opus", "").lower().startswith("held:")):
                place["held"] += 1
                if v["verdict"] == "keep" and v["status"] in ("confirmed", "typo"):
                    raise ValueError(f"{vid}: conflicting held and keep verdict")
            if v["verdict"] != "keep" or v["status"] not in ("confirmed", "typo"):
                continue
            if not place["checked"]:
                raise ValueError(f"{vid}: municipality has no checked documents")
            pub = publication[vid]
            if pub["list_only"] not in ("yes", "no"):
                raise ValueError(f"{vid}: missing information-list classification")
            ver = unique([r for r in read_csv(verified_dir / f"{name}.csv")
                          if (r["reg"], r["prov"], r["cited_sfs"]) == (v["reg"], v["prov"], v["cited_sfs"])
                          and all(norm_section(r[k]) == norm_section(pub[k]) for k in ("kap", "par"))],
                         f"{vid}: verified row")
            print_check = unique([r for r in prints
                                  if slug(r["municipality"]) == name and r["reg"] == v["reg"]
                                  and r["cited_sfs"] == v["cited_sfs"]
                                  and all(norm_section(r[k]) == norm_section(ver[k]) for k in ("kap", "par"))
                                  and (not r.get("id", "").startswith("M") or r["id"] == vid)
                                  and (not r.get("prov") or r["prov"] == v["prov"])],
                                 f"{vid}: print check")
            if (print_check.get("result") not in ("matches printed PDF", "yes")
                    and print_check.get("found") != "yes"):
                raise ValueError(f"{vid}: no positive print check")
            url = print_check["source_url"]
            doc = unique([r for r in documents if slug(r["municipality"]) == name
                          and r["reg"] == v["reg"] and r["source_url"] == url], f"{vid}: checked document")
            meta = unique([r for r in manifest if slug(r["municipality"]) == name
                           and r["reg"] == v["reg"] and r["url"] == url], f"{vid}: manifest entry")
            quote = pub.get("quote") or print_check.get("quote") or print_check.get("printed_quote", "")
            if (not quote or v["cited_sfs"] not in quote or not print_check["page"]
                    or not print_check["sha256"] or not url or meta["format"] != "pdf"):
                raise ValueError(f"{vid}: incomplete printed PDF evidence")

            row = {
                "id": vid, "verdict_id": vid, "municipality": place["municipality"],
                "kommunkod": place["kommunkod"], "document_title": doc["title"],
                "document_type": re.sub(r"[-_]\d+$", "", v["reg"]), "reg": v["reg"],
                "decision_date": date_from(meta["decision"]), "in_force_date": date_from(meta["effective"]),
                "decision_note": meta["decision"], "in_force_note": meta["effective"],
                "provision": v["prov"], "cited_sfs": v["cited_sfs"],
                "cited_chapter": ver["kap"], "cited_section": ver["par"],
                "list_only": pub["list_only"], "printed_pdf_url": url,
                "page": print_check["page"], "quote": quote,
            }
            if v["status"] == "typo":
                correct = ver["replaced_by"]
                row.update(correct_sfs=correct, cited_title=laws[correct]["title"],
                           note_sv=f"Tryckt: {v['cited_sfs']}. Rätt SFS-nummer: {correct}.",
                           note_en=f"Printed: {v['cited_sfs']}. Correct SFS number: {correct}.")
                typos.append(row)
                place["typos"] += 1
                continue
            if v["class"] != "live":
                raise ValueError(f"{vid}: unexpected municipal finding class {v['class']}")
            title, date, by = sfs_details(v["cited_sfs"], ver, pub, laws, amendments, index)
            if not pub["note_sv"] or not pub["note_en"]:
                raise ValueError(f"{vid}: bilingual publication notes required")
            row.update(id=new_finding_id(vid, place["kommunkod"], ids, counters),
                       cited_title=title, repealed=date, repealed_by=by, **{"class": v["class"]},
                       note_sv=pub["note_sv"], note_en=pub["note_en"])
            findings.append(row)
            place["findings"] += 1
            place["live"] += 1
            place["list_only" if pub["list_only"] == "yes" else "operative_live"] += 1

    rows = sorted(places.values(), key=lambda r: r["kommunkod"])
    for r in rows:
        r["status"] = ("findings" if r["findings"] else "checked_no_findings" if r["checked"]
                       else "blocked" if r["blocked"] else "not_checked")
    summary = {
        "municipalities_checked": sum(r["checked"] for r in rows),
        **{key: sum(r[key] for r in rows) for key in (
            "documents", "citations", "findings", "live", "list_only", "operative_live",
            "typos", "held", "historical")},
        "blocked_sites": sum(r["blocked"] for r in rows),
    }
    assert summary["findings"] == len(findings) == summary["live"]
    assert summary["live"] == summary["operative_live"] + summary["list_only"]
    assert summary["typos"] == len(typos)
    write_csv(ids_path, ["verdict_id", "id"],
              [{"verdict_id": k, "id": ids[k]} for k in sorted(ids, key=key_order)])
    write_csv(DATA / "findings.csv", FIELDS, findings)
    write_csv(DATA / "typos.csv", TYPO_FIELDS, typos)
    out = ROOT / "build/kommun.json"
    out.write_text(json.dumps({"summary": summary, "municipalities": rows,
                               "findings": findings, "typos": typos},
                              ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--laws", type=Path, default=Path.home() / "src/sweden-law/laws.csv",
                        help="sweden-law laws.csv (with data/amendments.csv alongside)")
    build(parser.parse_args().laws)


if __name__ == "__main__":
    main()
