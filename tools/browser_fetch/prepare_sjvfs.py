"""Reconcile SJVFS's public current-search catalog and local printed downloads.

The search's Aktuell filter includes repeal acts, allmänna råd and some
not-yet-effective issues; none of those are assumed to be current regulations.
This script performs no network requests. Browser jobs use observed public links.
"""
import argparse
import csv
import datetime
import hashlib
import json
import re
import subprocess
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LISTING = "https://jordbruksverket.se/om-jordbruksverket/forfattningar"


def write_csv(path, fields, rows):
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def ident(value):
    value = value.strip()
    return value if re.match(r"[A-ZÅÄÖ]", value) else "SJVFS " + value


def slug(value):
    return re.sub(r"[^\w.-]+", "-", value)


def sort_key(value):
    m = re.search(r"(\d{4}):(\d+)", value)
    return (int(m[1]), int(m[2])) if m else (0, 0)


def printed_header(text):
    header = "\n".join(text.splitlines()[:35])
    match = re.search(r"(?im)(?:^|[ \t]{2,})([A-ZÅÄÖ]+(?:FS|BS))\s+(\d{4})\s*[:_-]\s*0*(\d+)[ \t]*$", header)
    if not match:
        # Some recent layouts print the prefix and issue number on adjacent
        # lines in the right margin rather than on one line.
        match = re.search(r"(?im)(?:^|[ \t]{2,})([A-ZÅÄÖ]+(?:FS|BS))[ \t]*$\n[^\n]*?[ \t]{2,}(\d{4})\s*:\s*0*(\d+)[ \t]*$", header)
    return f"{match[1].upper()} {match[2]}:{int(match[3])}" if match else ""


def parse_catalog(capture, register_text, today):
    result = json.loads(capture.read_text(encoding="utf-8-sig"))[0]
    # Section 2.1 only: exclude table-of-contents matches, wrapped references,
    # Section 2.3 government ordinances and later notices on amendments.
    start = register_text.find("2.1 Författningar som beslutats av Jordbruksverket eller dess", 5000)
    end = register_text.find("2.2 Författningar som beslutats av Centrala försöksdjursnämnden", start)
    if start < 0 or end < 0:
        raise ValueError("June register section headings not found")
    register_identifiers = set()
    register_amendments = defaultdict(list)
    current = None
    for line in register_text[start:end].splitlines():
        m = re.match(r"\s*([A-ZÅÄÖ]+(?:FS|BS))\s+(\d{4}:\d+)\b(.*)$", line)
        if m and (not m[3].strip() or "Uppgifter om författningar" in m[3] or "Författningsnamn" in m[3]):
            current = f"{m[1]} {m[2]}"
            register_identifiers.add(current)
        elif current and len(line)-len(line.lstrip()) < 35:
            change = re.match(r"\s*(\d{4}:\d+)\s+(?:ändr\.|upph\.|ny(?:a|tt)?\b|omtryck|rättelse|utgår|rubr\.|ikraft)", line, re.I)
            if change:
                register_amendments[current].append("SJVFS " + change[1])
    rows = []
    for page in result["pages"]:
        for link in page["links"]:
            if not re.fullmatch(r"https://jvdoc\.sharepoint\.com/:b:/s/sjvfs/[A-Za-z0-9_-]+\?download=1", link["href"]):
                continue
            base = ident(re.search(r"Grundföreskriftnr:\s*([^\n]+)", link["context"])[1])
            match = re.search(r"Ändringsföreskriftnr:\s*([^\n]+)", link["context"])
            printed = ident(match[1]) if match else base
            title = link["text"].removeprefix("Extern länk.").strip()
            future = re.search(r"\(I kraft (\d{4}-\d{2}-\d{2})\)", title)
            end = re.search(r"\(Upphör att gälla (\d{4}-\d{2}-\d{2})\)", title)
            scope = "candidate"
            if future and future[1] > today:
                scope = "not yet effective"
            elif end and end[1] <= today:
                scope = "expired"
            elif "upphävande" in title.lower():
                scope = "repeal-only"
            elif "allmänna råd" in title.lower() and "föreskrifter" not in title.lower():
                scope = "advice-only"
            present = "yes" if base in register_identifiers else "yes (register heading JVFS)" if base == "SJVFS 2022:29" and "JVFS 2022:29" in register_identifiers else "no"
            rows.append({"base_reg": base, "printed_reg": printed, "title": title, "source_url": link["href"],
                         "page": page["number"], "in_june_register": present, "scope": scope})
    return rows, register_identifiers, register_amendments


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("staging", type=Path)
    parser.add_argument("capture", type=Path)
    parser.add_argument("--make-jobs", action="store_true")
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--limit", type=int, default=100)
    parser.add_argument("--pdftotext", default="pdftotext")
    parser.add_argument("--results", type=Path, nargs="*", default=[])
    parser.add_argument("--query-capture", type=Path, help="Observed exact-base historical search results for missing original PDFs")
    args = parser.parse_args()
    stage = args.staging.resolve()
    out = ROOT / "incoming/SJVFS"
    out.mkdir(exist_ok=True)
    today = datetime.date.today().isoformat()
    register_sources = json.loads((stage / "register-sources.json").read_text(encoding="utf-8"))
    register_text = (stage / "register-jan-juni-2026.txt").read_text(encoding="utf-8")
    all_rows, regset, register_amendments = parse_catalog(args.capture, register_text, today)
    current_rows = [r for r in all_rows if r["scope"] == "candidate"]
    supporting_rows, query_records = [], []
    revoked_bases = set()
    if args.query_capture:
        for result in json.loads(args.query_capture.read_text(encoding="utf-8-sig")):
            for link in result.get("links", []):
                if not re.fullmatch(r"https://jvdoc\.sharepoint\.com/:b:/s/sjvfs/[A-Za-z0-9_-]+\?download=1",link["href"]):
                    continue
                match = re.search(r"Grundföreskriftnr:\s*([^\n]+)",link["context"])
                if not match or ident(match[1]) != result["reg"]:
                    continue
                base = ident(match[1])
                amendment = re.search(r"Ändringsföreskriftnr:\s*([^\n]+)",link["context"])
                printed = ident(amendment[1]) if amendment else base
                status = link["context"].strip().splitlines()[-1]
                title = link["text"].removeprefix("Extern länk.").strip()
                query_records.append({"base_reg":base,"printed_reg":printed,"status":status,"title":title,"source_url":link["href"]})
                if not amendment and status == "Upphävd":
                    revoked_bases.add(base)
                if not amendment and status == "Historik" and not any(r["base_reg"]==base and r["printed_reg"]==base for r in current_rows):
                    supporting_rows.append({"base_reg":base,"printed_reg":printed,"title":title,"source_url":link["href"],
                                            "page":"exact-base query","in_june_register":"yes" if base in regset else "no","scope":"supporting original"})
    rows = current_rows + supporting_rows
    printed_counts = Counter(r["printed_reg"] for r in rows)
    def local_name(r):
        suffix = "--" + slug(r["base_reg"]) if printed_counts[r["printed_reg"]] > 1 else ""
        return slug(r["printed_reg"]) + suffix
    order = sorted(rows, key=lambda r: (sort_key(r["base_reg"]), sort_key(r["printed_reg"])))
    if args.make_jobs:
        jobs = [{"url": r["source_url"], "reg": r["printed_reg"], "viewerDownload": local_name(r) + ".pdf"}
                for r in order if not (stage / (local_name(r) + ".pdf")).exists()]
        (stage / f"jobs-{args.start}.json").write_text(json.dumps(jobs[args.start:args.start+args.limit], ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"{len(all_rows)} catalog rows; {len(current_rows)} candidate printed PDFs + {len(supporting_rows)} supporting originals ({len(jobs)} pending), {len({r['base_reg'] for r in current_rows})} candidate base identifiers")
        return
    for filename, url in register_sources.items():
        text = (stage / filename.replace(".pdf", ".txt")).read_text(encoding="utf-8")
        (out / filename.replace(".pdf", ".txt")).write_text(text, encoding="utf-8", newline="\n")
    write_csv(out / "register-pdfs.csv", ["source_url", "sha256", "bytes"],
              [{"source_url": url, "sha256": hashlib.sha256((stage / name).read_bytes()).hexdigest(), "bytes": (stage / name).stat().st_size}
               for name, url in register_sources.items()])
    status_by_url = {}
    for path in args.results:
        for result in json.loads(path.read_text(encoding="utf-8-sig")):
            status_by_url[result["url"]] = result.get("error", "PDF downloaded" if result.get("downloads") else "not downloaded")
    (out / "txt").mkdir(exist_ok=True)
    (out / "issues").mkdir(exist_ok=True)
    pdfs, docs, by_base, supporting, scans = [], [], defaultdict(list), defaultdict(dict), []
    for row in all_rows + supporting_rows:
        row["download_status"] = row["scope"]
        row["actual_printed_reg"] = ""
        row["verification_note"] = ""
        if row["scope"] not in ("candidate","supporting original"):
            continue
        filename = local_name(row)
        local = stage / (filename + ".pdf")
        if not local.exists():
            row["download_status"] = status_by_url.get(row["source_url"], "not yet downloaded")
            continue
        data = local.read_bytes()
        if not data.startswith(b"%PDF-"):
            row["download_status"] = "local file not PDF"
            continue
        evidence = {"reg": row["base_reg"], "file_role": "base" if row["base_reg"] == row["printed_reg"] else row["printed_reg"],
                    "source_url": row["source_url"], "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)}
        pdfs.append(evidence)
        extracted = stage / (filename + ".txt")
        if not extracted.exists():
            subprocess.run([args.pdftotext, "-enc", "UTF-8", "-layout", str(local), str(extracted)], check=True)
        text = extracted.read_text(encoding="utf-8")
        if not text.strip():
            row["download_status"] = "image-only"
            if evidence["sha256"] == "656cf5b0d9d5717a042117a799ba1e9167f23be590fbc254f147ef963b686c54":
                # Three observed catalog links returned this identical scan;
                # its visible printed heading is LSFS 1986:18.
                row["actual_printed_reg"] = "LSFS 1986:18"
                row["verification_note"] = "Identical printed scan across three catalog links; heading confirmed visually"
                evidence["file_role"] = "base" if row["base_reg"] == "LSFS 1986:18" else "LSFS 1986:18"
            if row["base_reg"] in revoked_bases:
                row["verification_note"] += "; exact-base search labels original Upphävd; not a current base"
            label = row["printed_reg"] if printed_counts[row["printed_reg"]] == 1 else row["printed_reg"] + " [base " + row["base_reg"] + "]"
            scans.append({"reg":label,"local":str(local)})
            continue
        (out / "issues" / (filename + ".txt")).write_text(text, encoding="utf-8", newline="\n")
        if "bilaga" in row["printed_reg"]:
            row["download_status"] = "annex text; supporting issue"
            continue
        actual = printed_header(text)
        if not actual:
            row["download_status"] = "text extracted; printed header not confirmed"
            continue
        row["actual_printed_reg"] = actual
        evidence["file_role"] = "base" if row["base_reg"] == actual else actual
        if sort_key(actual) != sort_key(row["printed_reg"]) or actual.split()[0] != row["printed_reg"].split()[0]:
            row["verification_note"] = "Printed header differs from catalog issue label"
            # Require the assigned base to appear in the document before using
            # an unexpectedly labelled issue as evidence for that base.
            base_number = re.search(r"(\d{4}):(\d+)", row["base_reg"])
            if not base_number or not re.search(r"(?<!\d)"+base_number[1]+r"\s*:\s*0*"+str(int(base_number[2]))+r"(?!\d)",text[:4000]):
                row["download_status"] = "text extracted; unexpected printed header"
                continue
        reprint = bool(re.search(r"(?im)(?:^|[ \t]{2,})[ \t]*Omtryck[ \t]*$", "\n".join(text.splitlines()[:35])))
        row["download_status"] = "printed reprint" if reprint else "base text" if row["base_reg"] == actual else "amendment text (not reprint)"
        supporting[row["base_reg"]][sort_key(actual)] = (row, text)
        if reprint or row["base_reg"] == actual:
            by_base[row["base_reg"]].append((row, reprint, text))
    for base, values in by_base.items():
        row, reprint, text = max(values, key=lambda v: sort_key(v[0]["actual_printed_reg"]))
        printed = row["actual_printed_reg"]
        name = "txt/" + slug(base) + ".txt"
        related = [r for r in rows if r["base_reg"] == base and r["printed_reg"] != base]
        later = [r for r in related if sort_key(r.get("actual_printed_reg") or r["printed_reg"]) > sort_key(printed) and "bilaga" not in r["printed_reg"]]
        note = (f"Printed omtryck {printed}" if reprint else "Printed base; amendment completeness not independently established")
        expected = {sort_key(issue) for issue in register_amendments.get(base, []) if sort_key(issue)>sort_key(printed)}
        expected.update(sort_key(r.get("actual_printed_reg") or r["printed_reg"]) for r in later)
        kind = "consolidated" if reprint else "base-only"
        if expected and expected.issubset(supporting[base]):
            for key in sorted(expected):
                amend, amended_text = supporting[base][key]
                text += f"\n=== AMENDMENT {amend['actual_printed_reg']} ===\n" + amended_text
            note += "; all later amendments located in June register/current search appended"
            if not reprint:
                kind = "base+amendments"
        elif expected:
            missing = expected-set(supporting[base])
            note += "; later known amendment(s) incomplete: " + ", ".join(f"SJVFS {y}:{n}" for y,n in sorted(missing))
        (out / name).write_text(text, encoding="utf-8", newline="\n")
        docs.append({"reg":base,"title":row["title"],"text_file":name,"text_kind":kind,
                     "version_note":note,"source_url":row["source_url"],"retrieved":today})
    write_csv(out / "catalog.csv", ["base_reg","printed_reg","actual_printed_reg","title","source_url","page","in_june_register","scope","download_status","verification_note"], all_rows)
    if args.query_capture:
        write_csv(out / "supporting-catalog.csv", ["base_reg","printed_reg","actual_printed_reg","title","source_url","page","in_june_register","scope","download_status","verification_note"], supporting_rows)
        write_csv(out / "query-status.csv", ["base_reg","printed_reg","status","title","source_url"], query_records)
    write_csv(out / "docs.csv", "reg,title,text_file,text_kind,version_note,source_url,retrieved".split(","), docs)
    write_csv(out / "pdfs.csv", "reg,file_role,source_url,sha256,bytes".split(","), pdfs)
    write_csv(out / "register-checklist.csv", ["register_heading", "apparent_amendments", "current_search_rows"],
              [{"register_heading": reg, "apparent_amendments": "; ".join(dict.fromkeys(register_amendments[reg])),
                "current_search_rows": sum(r["base_reg"] == reg for r in all_rows)} for reg in sorted(regset, key=sort_key)])
    (stage / "ocr-manifest.json").write_text(json.dumps(scans, ensure_ascii=False, indent=2), encoding="utf-8")
    notes = ["# SJVFS browser fetch", "", f"Search: {LISTING}",
             "Official register as of 30 June 2026 plus January–September publication register; see register texts and register-pdfs.csv.",
             f"The search's Aktuell filter returned {len(all_rows)} rows on all seven pages; {len(current_rows)} selected printed issues for {len({r['base_reg'] for r in current_rows})} candidate base identifiers after excluding repeal-only, advice-only and not-yet-effective issues. The register's Section 2.1 has {len(regset)} distinct apparent issue headings (not a count of strictly current bases). {len(supporting_rows)} earlier original PDFs selected through exact-base queries.",
             f"PDFs retrieved: {len(pdfs)}; readable complete base/reprint candidates: {len(docs)}. All extracted printed issues are in issues/; non-reprint amendments are not passed off as full texts. See catalog.csv for per-issue status.",
             "The public SharePoint link opens the PDF reader. Downloads used the dedicated, signed-out Chrome's normal PDF-reader Download button, not direct requests to SharePoint. No PDFs committed.",
             "Register/search discrepancies: the June heading for SJVFS 2022:29 is printed JVFS 2022:29; June also lists 2022:35 while the current search shows its repeal instrument 2023:18. 2021:49 has 2026:11 listed as repeal. Some older search entries have no matching June heading; no validity assertion solely from the label Aktuell."]
    notes.append(f"Distinct PDF hashes: {len({p['sha256'] for p in pdfs})}; image-only URL records: {len(scans)}. OCR material, if present, is separate and not independently verified.")
    if (out / "ocr.csv").exists():
        with (out / "ocr.csv").open(encoding="utf-8",newline="") as handle:
            ocr = list(csv.DictReader(handle))
        notes.append(f"Swedish machine OCR evidence: {len(ocr)} scan URL records, {sum(int(r['pages_ocr']) for r in ocr)} pages; see ocr.csv and ocr/.")
    if args.query_capture:
        notes.append("Exact-base search also established that the LSFS 1980:8 original is labelled Upphävd even though its amendment is labelled Aktuell. The original is excluded from current-base coverage. The SJVFS 2015:40 original was found under Historik and its 2016:10 amendment appended.")
    if any(r.get("actual_printed_reg")=="SJVFS 2008:57" and r["printed_reg"]=="SJVFS 2007:4" for r in all_rows):
        notes.append("The catalog's SJVFS 2007:4 link actually contains the printed 2008:57 omtryck. Three links to LSFS 1986:18 (one labelled SJVFS) return identical bytes. See actual_printed_reg and verification_note in catalog.csv.")
    (out / "NOTES.md").write_text("\n".join(notes)+"\n", encoding="utf-8")
    print("\n".join(notes))


if __name__ == "__main__":
    main()
