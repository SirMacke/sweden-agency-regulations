#!/usr/bin/env python3
"""Import the reviewed Dec 25 agency and county additions once onto corrected D1 data.

From the repo root, before generating proofs, exports and the website data:
python3 -I tools/import_agency_recheck.py /path/to/sweden-law/laws.csv build/sfs_index.json

An optional --exclude REVIEW_ID can be repeated after the final currency check.
Always replay on the pre-import data. The review IDs determine the publication IDs,
so excluding one record never changes another record's ID.
"""
import argparse
import csv
import io
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from audit_data import print_token

SOURCE = Path(__file__).resolve().parents[1] / "data/recheck/agency-additions.csv"


def read(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


# These three dormant print checks exactly match the re-read citations.
PRIOR = {"G2:G2-67": "P2-LST13-5", "G2:G2-69": "P2-LST13-6", "G3:G3-70": "P2-LST04-3"}


def publication_id(row):
    if row["review_id"] in PRIOR:
        return PRIOR[row["review_id"]]
    group, number = row["review_id"].rsplit("-", 1)
    group_number = 7 if group == "L" else int(group[-1])
    number = group_number * 1000 + int(number)
    return f"P2-{row['coll']}-{'S' if row['status'] == 'typo' else ''}{number}"


def coverage(record, additions):
    """Count newly documented designations once, never unseen archive entries."""
    count = len({r["reg"] for r in additions if r["additional_reg"] == "1"})
    if not count:
        return
    record["fetched"] = "2026-12-25"
    record["regs_checked"] = str(int(record["regs_checked"]) + count)
    if record["status"] == "skipped":
        record.update(status="checked", skip_reason="")
        src = ("Äldre förteckning per 31 december 2018." if record["dir"] == "LST23"
               else "Ingen samlad aktuell regelförteckning hittades.")
        record["scope_sv"] = (f"Urval av {count} beteckningar med belagda hänvisningar. {src} "
                              "Bedömningen bygger på länets publiceringar och Naturvårdsregistret. "
                              "Senare ändringar kan saknas.")
    elif record["dir"] == "NFS":
        record["scope_sv"] = f"57 av 61 i den tidigare textinsamlingen och {count} ytterligare beteckningar i tryck."
    else:
        record["scope_sv"] = (f"Tidigare granskning: {record['scope_sv']} "
                              f"Tillägg 25 december: {count} tidigare inte räknade beteckningar med kontrollerade "
                              "hänvisningar. Urvalet kan även omfatta beslut utanför förteckningen.")
        if record["estimate_note"]:
            record["estimate_note"] = "Uppskattning utifrån länets förteckning. " + record["scope_sv"]


def prepare(path, rows, template=None, *, append=False):
    """Stage bytes in memory first. Keep mixed line endings in the old print log."""
    existing = path.exists()
    with (path if existing else template).open(encoding="utf-8", newline="") as f:
        fields = next(csv.reader(f))
    previous = path.read_bytes() if existing else b""
    newline = "\r\n" if previous.startswith((",".join(fields) + "\r\n").encode()) else "\n"
    buf = io.StringIO(newline="")
    writer = csv.DictWriter(buf, fields, lineterminator=newline)
    if not append or not existing:
        writer.writeheader()
    for row in rows:
        writer.writerow({k: row[k] for k in fields})
    return (previous if append else b"") + buf.getvalue().encode()


def add_collection(data, coll, batch, idx, laws, findings, checks, prior):
    """Update old unverified records in place. New rows come from page readings."""
    paths = [data / name for name in (f"verified/{coll}.csv", f"verified/{coll}-candidates.csv",
                                     f"citations/{coll}.csv")]
    verified, candidates, citations = [read(p) if p.exists() else [] for p in paths]
    original = {(x["reg"], x["cited_sfs"]): x for x in verified}
    for r in batch:
        sfs, reg, prov, words = (r[k] for k in ("cited_sfs", "reg", "prov", "words"))
        fid = publication_id(r)
        typo = r["status"] == "typo"
        if not print_token(sfs, words, literal_only=typo):
            raise ValueError(f"{fid}: missing citation")
        if not re.fullmatch("[a-f0-9]{64}", r["sha256"]) or not r["printed_url"].startswith("https://"):
            raise ValueError(f"{fid}: incomplete print attribution")
        key = "sfs-" + sfs.replace(":", "-")
        act, law = idx.get(key, {}), laws.get(sfs, {})
        if not typo and (act.get("status") != "repealed" or law.get("status") != "repealed"):
            raise ValueError(f"{fid}: {sfs} not repealed in both pinned sources")
        version = f"Eftergranskning 2026-12-25. {r['printed_doc']}, PDF s. {r['page']}"
        url = r["printed_url"]
        note = f"PDF s. {r['page']}. {r['note']}".strip()
        if fid in prior:
            saved = prior[fid]
            if ((saved["reg"], saved["printed_url"], saved["found"]) != (reg, url, "yes")
                    or not print_token(sfs, saved["printed_quote"], literal_only=True)):
                raise ValueError(f"{fid}: print check mismatch")
            prov = saved["prov"]
        elif r["review_id"] in PRIOR:
            raise ValueError(f"{fid}: expected prior print check")
        else:
            checks.append(dict(id=fid, reg=reg, prov=prov, printed_doc=r["printed_doc"], printed_url=url,
                               found="yes", printed_quote=words, note=f"{version}. SHA-256 {r['sha256']}."))
        replacement = "" if typo else law["repealed_by"]
        common = dict(reg=reg, cited_sfs=sfs, kap=r["kap"], par=r["par"])
        decision = dict(common, status=r["status"], prov=prov, replaced_by=replacement, note=note,
                        **{"class": "live"})
        evidence = dict(common, text_kind="printed", version_note=version, offset="", words=words,
                        verdict="typo" if typo else "actInactive", act_key=key if act else "",
                        module=act.get("module", ""), ci=act.get("ci", ""), ai_or_des="", context="live",
                        sentence=words, source_url=url, best_match="", redirect="", occurrences="1")
        if (reg, sfs) in original:
            if original[reg, sfs]["status"] != "unverified":
                raise ValueError(f"{fid}: would overwrite an earlier decision")
            for table, entry in [(verified, decision), (candidates, evidence), (citations, evidence)]:
                match, = (x for x in table if x["reg"] == reg and x["cited_sfs"] == sfs)
                match.update(entry)
        else:
            verified.append(decision)
            candidates.append(evidence)
            citations.append(evidence)
        if not typo:
            findings.append(dict(id=fid, coll=coll, reg=reg, prov=prov, status="confirmed", verdict="actInactive",
                                 words=words, cites=sfs, act_key=key, ai_or_des="", cited_title=law["title"],
                                 repealed=law["repealed"], replaced_by=replacement, version=version,
                                 text_kind="printed", url=url, note=note, **{"class": "live"}))
    files = {path: prepare(path, rows, path.with_name(path.name.replace(coll, "LST01")))
             for path, rows in zip(paths, (verified, candidates, citations))}
    manifest = data / f"citations/{coll}-docs.csv"
    existing = {r["reg"] for r in read(manifest)} if manifest.exists() else set()
    additional = defaultdict(list)
    for r in batch:
        if (r["reg"] in existing) != (r["additional_reg"] == "0"):
            raise ValueError(f"{coll}: coverage mismatch for {r['reg']}")
        if r["reg"] not in existing:
            additional[r["reg"]].append(r["printed_url"])
    if additional:
        docs = [dict(reg=reg, title="", text_file="", text_kind="printed",
                     version_note="Eftergranskning 2026-12-25. Utvalda sidor i trycket.",
                     source_url=" | ".join(dict.fromkeys(urls)), retrieved="2026-12-25")
                for reg, urls in additional.items()]
        files[manifest] = prepare(manifest, docs, data / "citations/LST01-docs.csv", append=True)
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("laws", type=Path)
    parser.add_argument("index", type=Path)
    parser.add_argument("--data-dir", type=Path, default=Path("data"))
    parser.add_argument("--exclude", action="append", default=[])
    args = parser.parse_args()
    data = args.data_dir
    laws = {r["sfs"]: r for r in read(args.laws)}
    idx = json.loads(args.index.read_text(encoding="utf-8"))
    rows = read(SOURCE)
    ids = {x["review_id"] for x in rows}
    if len(ids) != len(rows) or len({publication_id(x) for x in rows}) != len(rows):
        raise ValueError("Nonunique review or publication ID")
    if unknown := set(args.exclude) - ids:
        parser.error(f"unknown review IDs: {sorted(unknown)}")
    checked = read(data / "checked.csv")
    print_path = data / "verified/print_check.csv"
    finding_path = data / "findings.csv"
    prior = {r["id"]: r for r in read(print_path)}
    used = (set(prior) - set(PRIOR.values())) | {r["id"] for r in read(finding_path)}
    if any(publication_id(r) in used for r in rows):
        parser.error("D2 IDs already present. Replay from the corrected D1 snapshot.")
    batches = defaultdict(list)
    for row in rows:
        if row["review_id"] not in args.exclude:
            batches[row["coll"]].append(row)
    if set(batches) - {x["dir"] for x in checked}:
        raise ValueError("Unregistered collection")
    findings, checks, files = [], [], {}
    for entry in checked:
        coll = entry["dir"]
        if coll in batches:
            coverage(entry, batches[coll])
            files.update(add_collection(data, coll, batches[coll], idx, laws, findings, checks, prior))
    files[print_path] = prepare(print_path, checks, append=True)
    files[finding_path] = prepare(finding_path, findings, append=True)
    files[data / "checked.csv"] = prepare(data / "checked.csv", checked)
    for path, contents in files.items():
        path.write_bytes(contents)
    typos = sum(r["status"] == "typo" for batch in batches.values() for r in batch)
    print(f"{len(findings)} findings, {typos} misprints, {len(set(args.exclude))} excluded")
    print(Counter(r["coll"] for r in findings))


if __name__ == "__main__":
    main()
