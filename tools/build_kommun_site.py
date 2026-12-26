#!/usr/bin/env python3
"""Build the municipal site data from the final M0–M10 and B4 reviews."""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_kommun_data import (DATA, PILOT, ROOT, batch_path, indexed, new_finding_id,
                               norm_section, read_csv, slug, unique)

BATCHES = ["M0", "M0b", *(f"M{i}" for i in range(1, 11)), "B4"]
# Adopted lists of applicable legislation identified in the final reviews.
LISTS = {"M5-8", "M5-15", "M5-70", "M5-71", "M5-72", "M6-5", "M6-93",
         "M7-36", "M7-56", "M7-60", "M7-112", "M8-9", "M8-21", "M10-4"}
# Only these reviewed findings lack a self-contained citation. gen_kommun_lean.py
# checks this display list against the evidence before emitting proofs.
WITHOUT_PROOF = {
    "M5-76", "M5-83", "M5-84", "M5-86", "M5-87", "M6-193", "M6-194", "M6-272", "M7-133",
    "M7-184", "M8-167", "M8-210", "M8-230", "M9-86", "M9-144", "M9-174",
}
QUALIFIED = {"new_key_qualified", "newly_qualified", "superseded_prior_edition_newly_qualified"}


def require(ok, label):
    if not ok:
        raise ValueError(label)


def key(r):
    return (r["municipality"], r["reg"], r["cited_sfs"], norm_section(r["kap"]), norm_section(r["par"]))


def print_rows(batch, verdicts):
    if batch == "M0":
        # The pilot has no print IDs. Resolve chapter and section from its publication sheet.
        prints = read_csv(PILOT / "print_check.csv")
        rows = {}
        for r in read_csv(DATA / "publication_M0.csv"):
            v = verdicts[r["id"]]
            k = (slug(v["coll"]), v["reg"], v["cited_sfs"], norm_section(r["kap"]), norm_section(r["par"]))
            rows[r["id"]] = unique([p for p in prints if key(p) == k], str(k))
        return rows
    if batch == "M0b":
        return indexed(read_csv(DATA / "candidates_M0b.csv"), "id")
    rows = indexed(read_csv(batch_path(batch, "print_check")), "id")
    if batch == "M10":
        for fix in read_csv(DATA / "print_corrections_M10.csv"):
            old = rows[fix["id"]]
            require(key(old) == key(fix) and old["sha256"] == fix["sha256"], fix["id"])
            rows[fix["id"]] = fix
    return rows


def reconcile(verdicts, prints):
    """Check all touched M rows and B4 keys, including the five newly qualified prior holds."""
    overlay = read_csv(DATA / "final_reconcile_B4.csv")
    additions = indexed([r for r in overlay if r["id"]], "id")
    require(additions.keys() == verdicts["B4"].keys(), "Incomplete B4 overlay")
    prior = set()
    for r in overlay:
        b, i = r["prior_batch"], r["prior_id"]
        if i:
            old = prints[b][i]
            require((b, i) not in prior and verdicts[b][i]["status"] == r["prior_status"]
                    and key(old) == (r["municipality"], r["prior_reg"], *key(r)[2:])
                    and old["page"] == r["prior_page"] and old["sha256"] == r["old_sha256"],
                    f"Prior evidence mismatch {b}-{i}")
            prior.add((b, i))
            if r["prior_status"] in ("confirmed", "typo"):
                require(r["proposed_prior_status"] == r["prior_status"], f"Prior positive changed {b}-{i}")
        if r["id"]:
            v = verdicts["B4"][r["id"]]
            require(key(r) == key(prints["B4"][r["id"]]) and
                    (r["disposition"] in QUALIFIED) == (v["status"] in ("confirmed", "typo")), r["id"])
    require(len(prior) == 150 and sum(bool(r["prior_id"]) for r in additions.values()) == 22,
            "Unexpected B4 joins")
    return {i for i, r in additions.items() if r["disposition"] in QUALIFIED}


def source_name(m):
    # Source directories distinguish Håbo (0305) and Habo (0643).
    return "habo0643" if m["kommunkod"] == "0643" else slug(m["name"])


def coverage(places):
    names = {source_name(m): m for m in places.values()}
    require(len(names) == len(places) == 290, "Municipality registry mismatch")
    for b in BATCHES:
        docs = read_csv(DATA / "candidates_M0b.csv" if b == "M0b" else batch_path(b, "documents"))
        for r in docs:
            if r.get("role") != "support_pdf":
                names[slug(r["municipality"])]["source"] = True
    require([m["name"] for m in places.values() if not m["source"]] == ["Karlstad"], "Coverage changed")


def intended(batch, p):
    folder = PILOT if batch == "M0" else DATA
    directory = "verified_B4" if batch == "B4" else "verified"
    rows = read_csv(folder / directory / (p["municipality"] + ".csv"))
    ver = unique([r for r in rows if key(dict(r, municipality=p["municipality"])) == key(p)], str(key(p)))
    # M3's replaced_by is the successor, not the intended historical tyre ordinance.
    # M7-30/31/40 use the verified 2003:789 (catalogue title), not 2003:799 in review prose.
    return "1994:1236" if p["cited_sfs"] == "1994:208" else ver["replaced_by"]


def apply_corrections(rows, evidence):
    """Apply the December recheck after assigning IDs, preserving the original numbering."""
    edits = indexed(read_csv(DATA / "corrections_20261225.csv"), "id")
    kept = []
    for row in rows:
        edit = edits.pop(row["id"], None)
        if edit:
            vid = row["verdict_id"]
            batch, v, p = evidence[vid]
            require(vid == edit["verdict_id"] and p["sha256"] == edit["sha256"]
                    and p["page"] == edit["page"], row["id"])
            if edit["settled"] == "fix_quote":
                require(edit["quote"] and row["cited_sfs"] in edit["quote"], vid)
                evidence[vid] = batch, v, dict(p, corrected_quote=edit["quote"])
            else:
                del evidence[vid]
                if edit["settled"] == "remove":
                    continue
                require(edit["settled"] == "to_misprint" and row["id"] == "K-2480-1", vid)
                row.pop("title")
                row.update(printed="2020:614, 2 kap. 41 §", intended="2020:614, 3 kap. 41 §")
        kept.append(row)
    require(not edits, "Unmatched December corrections")
    return kept


def december_review(rows, evidence, places, laws):
    """Use only the publication list. Removing a withheld row never renumbers other IDs."""
    edits = indexed(read_csv(DATA / "reanchors_20261225.csv"), "id")
    additions = read_csv(DATA / "publication_20261225.csv")
    indexed(additions, "slice_id")
    records, basis = [], []
    for row in rows:
        if row["id"] == "K-0140-3":
            row["provision"] = "Bilaga 1"  # Separate from the 2 § definition in K-0140-1.
        edit = edits.pop(row["id"], None)
        if edit:
            vid = row["verdict_id"]
            batch, v, p = evidence[vid]
            require(vid == edit["verdict_id"] and p["sha256"] == edit["sha256"] and edit["quote"], vid)
            row["pages"] = [int(edit["page"])]
            if edit["status"] == "basis_clause":
                del evidence[vid]
                row.pop("unproved", None)
                basis.append(dict(row, quote=edit["quote"], sha256=p["sha256"]))
                continue
            require(edit["status"] == "reanchor" and row["cited_sfs"] == "2011:927", vid)
            row.pop("text_layer", None)  # The recheck had the original PDF, including Falkenberg.
            if edit["provision"]:
                row["provision"] = edit["provision"]
            if edit["provision"] == "2 §":
                row["section"] = ""  # Annex 4 in the definition, not the authority in 74 §.
            evidence[vid] = batch, v, dict(p, corrected_quote=edit["quote"])
        records.append(row)
    require(not edits and len(basis) == 15, "Incomplete basis review")
    for add in additions:
        vid, sfs, fid = add["verdict_id"], add["cited_sfs"], add["id"]
        m = places[add["municipality"]]
        code = m["kommunkod"]
        url = urlsplit(add["url"])
        require(m["source"] and vid == add["slice_id"].split(":")[-1] and vid not in evidence
                and url.scheme in ("https", "http") and url.hostname and not url.fragment
                and re.fullmatch(r"[a-f0-9]{64}", add["sha256"]) and add["quote"]
                and re.fullmatch(r"[1-9]\d*(;[1-9]\d*)*", add["page"]), vid)
        row = dict(id=fid, verdict_id=vid, kommunkod=code, reg=add["reg"], cited_sfs=sfs,
                   chapter=add["chapter"], section=add["section"], url=add["url"],
                   pages=list(map(int, add["page"].split(";"))))
        if add["provision"]:
            row["provision"] = add["provision"]
        if add["status"] == "misprint":
            require(fid == vid and sfs in add["quote"] and add["intended"] in laws, vid)
            row["intended"] = add["intended"]
            if vid == "M10-245":
                row.update(printed="2020:614, 74–75 §§", intended="2011:927, 74–75 §§")
        else:
            require(re.fullmatch(f"K-{code}-[1-9][0-9]*", fid) and not add["intended"], fid)
            row["title"] = laws[sfs]["title"]
            if laws[sfs]["repealed"]:
                row["repealed"] = laws[sfs]["repealed"]
            elif (sfs, row["chapter"], row["section"]) == ("2020:614", "4", "8"):
                row["future_from"] = "2028-01-01"
            else:
                require(sfs == "2020:614" and row["chapter"] == "3" and row["section"], vid)
            if add["status"] == "basis_clause":
                basis.append(dict(row, quote=add["quote"], sha256=add["sha256"]))
                continue
            require(add["status"] == "publish", vid)
            evidence[vid] = ("Dec25", {"coll": m["name"]}, add)
        records.append(row)
    indexed(records + basis, "id")
    indexed(records + basis, "verdict_id")
    keys = [(r["kommunkod"], r["reg"], r["cited_sfs"], r["chapter"], r["section"],
             r.get("provision", "")) for r in records]
    require(len(keys) == len(set(keys)), "Duplicate municipal reference")
    return records, basis


def build(laws_path, *, evidence=None):
    if evidence is None:
        evidence = {}
    laws = indexed(read_csv(laws_path), "sfs")
    registry = read_csv(ROOT / "docs/collections/kommuner.csv")
    indexed(registry, "kommunkod")
    places = indexed([dict(name=m["name"], county=m["county"], kommunkod=m["kommunkod"], source=False)
                      for m in registry], "name")
    coverage(places)
    verdicts = {b: indexed(read_csv(DATA / f"final_verdicts_{b}.csv"), "id") for b in BATCHES}
    prints = {b: print_rows(b, verdicts[b]) for b in BATCHES}
    qualified = reconcile(verdicts, prints)
    ids = {r["verdict_id"]: r["id"] for r in read_csv(DATA / "ids.csv")}
    counters = Counter()
    for value in ids.values():
        _, code, number = value.split("-")
        counters[code] = max(counters[code], int(number))
    lists = LISTS | {r["id"] for r in read_csv(DATA / "publication_M0.csv") if r["list_only"] == "yes"}
    published = {}
    for b in BATCHES:
        for i, v in verdicts[b].items():
            if v["status"] not in ("confirmed", "typo") or (b == "B4" and i not in qualified):
                continue
            vid = f"{b}-{i}" if i.isdigit() else i
            typo = v["status"] == "typo"
            require(v["verdict"] in ("keep", "reclass") and v["class"] == ("" if typo else "live"), vid)
            m, p = places[v["coll"]], prints[b][i]
            code, sfs = m["kommunkod"], v["cited_sfs"]
            name, reg, cited, chapter, section = key(p)
            require(m["source"] and (slug(name), reg, cited) == (source_name(m), v["reg"], sfs), vid)
            layer = b in ("M0b", "B4")
            if layer:
                require(v["reason"].startswith("found=yes") and (p.get("quote") or p.get("printed_quote")), vid)
            else:
                require(p.get("found") == "yes" or p.get("result") == "matches printed PDF", vid)
            url = urlsplit(p["source_url"])
            require(url.scheme in ("https", "http") and url.hostname and not url.fragment
                    and re.fullmatch(r"[a-f0-9]{64}", p["sha256"]) and re.fullmatch(r"\d+(;\d+)*", p["page"]), vid)

            # Explicit allowlist. Raw review notes, adjacent quotes and candidate records stay out.
            row = dict(id=vid if typo else new_finding_id(vid, code, ids, counters), verdict_id=vid,
                       kommunkod=code, reg=reg, cited_sfs=sfs, chapter=chapter, section=section,
                       url=p["source_url"], pages=list(map(int, p["page"].split(";"))))
            if layer:
                row["text_layer"] = True
            if vid in lists:
                row["list_only"] = True
            if typo:
                row["intended"] = intended(b, p)
                require(row["intended"] in laws or (vid, row["intended"]) == ("M1-78", "1981:1372"), vid)
                if sfs == "2018:14":  # M7-215/216: the scanner stops at the extra colon.
                    require("2018:14:62" in p["printed_quote"], vid)
                    row["printed"] = "2018:14:62"
            else:
                if vid in WITHOUT_PROOF:
                    row["unproved"] = True
                law = laws[sfs]
                row["title"] = law["title"]
                if law["repealed"]:
                    row["repealed"] = law["repealed"]
                else:
                    require(sfs == "2020:614" and chapter and section, vid)
            k = (code, reg, sfs, chapter, section)
            require(k not in published, f"Repeated public key {k}")
            published[k] = row
            if not typo:
                evidence[vid] = (b, v, p)

    rows = list(published.values())
    indexed(rows, "id")
    indexed(rows, "verdict_id")
    require(len(rows) == 662 and sum("intended" in r for r in rows) == 88, "Expected 574 findings and 88 typos")
    rows = apply_corrections(rows, evidence)
    require(len(rows) == 654 and len(evidence) == 565, "December correction counts differ")
    rows, basis = december_review(rows, evidence, places, laws)
    return {"municipalities": list(places.values()), "records": rows, "basis": basis}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--laws", type=Path, default=Path.home() / "src/sweden-law/laws.csv")
    data = build(parser.parse_args().laws)
    (ROOT / "site/data/kommuner.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n",
                                                 encoding="utf-8")
