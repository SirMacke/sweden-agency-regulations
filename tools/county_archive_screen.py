#!/usr/bin/env python3
"""Reconcile seven archived county catalogues offline. No checked/public data writes.

Run python3 -IB tools/county_archive_screen.py. See docs/collections/county-archive-screen.md
for source limits, manual selections and the distinction between discovery and coverage.
"""
import csv
import hashlib
import html
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from collections import defaultdict
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / "work"
OUT = WORK / "county-archive-screen"
REV = "17d82d3970bc663e48b2e35194083271e3ac1485"
CODES = "05 09 18 19 20 23 25".split()
REGISTER = re.compile(
    r"sammanställning (?:av|över) (?:[^\n]{0,80} )?(?:föreskrifter|författningar)|"
    r"författningssamlingsförordningen|1976:\s*725|"
    r"nummerliggare|(?:års|sak|författnings|kronologiskt |alfabetiskt )register|"
    r"(?:författnings|föreskrifts|regel)[- ]?(?:förteckning|register|lista)|"
    r"(?:författningar|föreskrifter)(?:na)? som (?:fortfarande |alltjämt )?(?:är )?"
    r"(?:i kraft|gäll(?:er|ande)|har upphört)|(?:lista|register) över (?:länets |länsstyrelsens )?"
    r"(?:gällande |utfärdade )?(?:författningar|föreskrifter)|"
    r"regel[- ]?f[oö]rteckning|18\s*c\s*§|f[oö]rteckning\s+[öo]ver|"
    r"g[aä]llande\s+(?:f[oö]reskrifter|f[oö]rfattningar)|"
    r"(?:f[oö]reskrifter|f[oö]rfattningar)\s+som\s+g[aä]ller|"
    r"f[oö]rfattningar\s+(?:19|20)\d{2}\.pdf|"
    r"(?:löpande\s+|författnings)?register(?:\s+över|[-_. ]+ff|\.pdf)", re.I)
STATUS = re.compile(
    r"upphäv\w*|upphör\w*|upphört|ersätt(?:er|s)|ersatt\w*|ändra[rs]|"
    r"har (?:utgått|förfallit)|återkalla\w*|(?:fortsätter|skall|ska) att gälla|"
    r"ur kraft|äga giltighet|giltig(?:a|t)? (?:från|till)|"
    r"(?:träda|trätt|träder|är|fortfarande) i kraft|ikraftträd\w*|"
    r"(?:alltjämt|fortfarande|nu|ännu) (?:gällande|gäller)|"
    r"gäller (?:dock |även )?(?:alltjämt|fortfarande|ännu|inte längre|från|till|"
    r"under|omedelbart|sedan|längst|nu|t\. ?o\. ?m)|giltighetstid|"
    r"tills ?vidare|till och med (?:den )?\d+ \w+ \d{4}|förläng\w*|"
    r"(?:har|vunnit) laga kraft|undanröj\w*|inhiber\w*", re.I)
DESIGNATION = re.compile(r"\b(\d{2})\s*FS\s*(\d{4})\s*:\s*0*(\d+)\b", re.I)
# Hand-reviewed base texts only. Water protection may have a separate register.
GROUPS = {
    "ordinary": {
        "05": "2018:2 2019:2 2021:18 2022:14 2022:16 2023:27 2024:9 2024:18 "
              "2024:27 2024:31 2025:4 2025:5 2026:17",
        "09": "2026:2",
        "18": "2018:1 2021:10 2021:11 2021:12 2022:11 2025:18",
        "19": "2015:2 2017:3",
        "20": "2017:11 2022:3 2022:4 2022:5 2022:6 2022:7 2022:8 2022:9 2022:10 "
              "2022:11 2022:12 2022:13 2022:14 2022:15 2022:16 2022:17 2022:18 2023:7 2023:8",
        "23": "2018:8 2020:12 2023:1 2026:5",
        "25": "2022:2 2024:7 2026:5 2026:6",
    },
    "water": {
        "05": "2012:22 2014:7 2014:17 2015:8 2015:10 2018:17 2026:6",
        "18": "2005:44 2007:72 2014:1 2023:6 2024:13 2025:2",
        "19": "2015:6 2015:7 2015:8 2015:9 2015:10 2018:2 2020:3",
        "20": "2025:16 2026:11",
        "23": "2009:10 2022:9 2022:10 2023:6 2024:3 2024:4 2024:8",
        "25": "2025:5 2026:27 2026:28 2026:30 2026:41",
    },
}
# Require the reviewed locality for OCR. Two 05 headers are damaged.
OCR_SITES = {"05FS 2015:8": "Västra Harg", "05FS 2015:10": "Normlösa",
             "18FS 2007:72": "Vretstorp"}


def git(*args, batch=None):
    # Sparse partial clone. Never allow a missing object to initiate a fetch.
    return subprocess.check_output(
        ["git", "-C", WORK / "_lagar", *args], input=batch,
        encoding="utf-8" if batch is None else None,
        env=dict(os.environ, GIT_NO_LAZY_FETCH="1", GIT_ALLOW_PROTOCOL="",
                 GIT_OPTIONAL_LOCKS="0", GIT_TERMINAL_PROMPT="0"))


def write(path, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def cached_pdfs(files):
    """Include extensionless caches. Size is a prefilter only."""
    sizes = {f["bytes"] for f in files}
    checksums = {f["sha256"] for f in files}
    found = defaultdict(list)
    for base in (ROOT / "incoming", WORK):
        for folder, dirs, names in os.walk(base):
            dirs[:] = [d for d in dirs if d not in (".git", "_lagar") and not d.startswith("county-")]
            for name in names:
                path = Path(folder) / name
                if path.is_symlink() or not path.is_file() or path.stat().st_size not in sizes:
                    continue
                digest = hashlib.sha256(path.read_bytes()).hexdigest()
                if digest in checksums:
                    found[digest].append(str(path.relative_to(ROOT)))
    return found


def load_texts(entries, signals):
    tree = git("ls-tree", REV + ":corpus/region/county-regulations")
    objects = {row.split("\t")[1]: row.split()[2] for row in tree.splitlines()}
    oids = {reg: objects[reg.lower().replace(" ", "-").replace(":", "-") + ".md"]
            for reg in entries}
    data = git("cat-file", "--batch", batch="".join(v + "\n" for v in oids.values()).encode())
    texts = {}
    offset = 0
    for reg, files in entries.items():
        start = data.index(b"\n", offset) + 1
        header = data[offset:start].decode().split()
        if header[:2] != [oids[reg], "blob"]:
            raise ValueError(f"Missing local blob for {reg}")
        offset = start + int(header[2]) + 1
        meta, body = data[start:offset-1].decode().split("\n---\n", 1)
        if f'number: "{reg}"' not in meta:
            raise ValueError(reg)
        # Search labels separately, never feed them into the citation scan.
        body, footer = body.split("Förteckning: ", 1)[1].split("## Tryckt version", 1)
        for label in re.findall(r"(?m)^- \[(.+)\]\(https://", footer):
            if REGISTER.search(label):
                signals.add((reg, label))
        body = body.partition("\n\n")[2]
        parts = [body]
        if len(files) > 1:
            sections = re.findall(r"(?m)^## (.+)$", body)
            if len(sections) != len(files) or any(
                    f'[{heading}]({f["url"]})' not in footer for heading, f in zip(sections, files)):
                raise ValueError(f"Check file order and sections for {reg}")
            parts = re.split(r"(?m)^## .+$", body)[1:]
        if len(parts) != len(files):
            raise ValueError(f"Check file order and sections for {reg}")
        for source, part in zip(files, parts):
            if f']({source["url"]})' not in footer:
                raise ValueError(f"Check print link for {reg}")
            if (source["text"] in ("ocr", "extracted") and part.strip()
                    and "texten kan inte läsas" not in part.lower()):
                texts[source["url"]] = part.strip()
    return texts


def first_number(body):
    match = DESIGNATION.search(body)
    if match:
        return f"{match[1]}FS {match[2]}:{match[3]}"


def valid_text(reg, row, body):
    if reg in OCR_SITES:
        return row["mode"] == "ocr" and OCR_SITES[reg] in body
    if row["mode"] != "extracted":
        return False
    if reg == "20FS 2025:16":
        # First header reads 2025:1616. Later headers and the link agree.
        return ("Dådran" in body and body.count(reg + "\n") >= 2
                and first_number(row["title"]) == reg)
    return first_number(body) == reg


def check_leads(rows, texts, scanned):
    """Verify the hand-reviewed queue against exact links and literal evidence."""
    by_url = {r["url"]: r for r in rows}
    seen = set()
    with (ROOT / "docs/collections/county-archive-leads.csv").open(encoding="utf-8", newline="") as f:
        for lead in csv.DictReader(f):
            reg, url = lead["reg"], lead["url"]
            row, body = by_url[url], texts[url]
            if (reg in seen or reg != row["manifest_reg"] or not valid_text(reg, row, body)
                    or str(row["line"]) != lead["line"] or not all(lead.values())
                    or lead["evidence"] not in " ".join(body.split())
                    or lead["scan"] != scanned.get(url, "held")):
                raise ValueError(f"Check lead {reg}")
            seen.add(reg)
    if {r[:2] for r in seen} != set(CODES):
        raise ValueError("Incomplete county queue")
    print(len(seen), "leads verified")


def inventory(urls, texts, rows, signals):
    """Keep the original file attribution even when a group bundles different issues."""
    links = {r["url"]: r["line"] for r in rows}
    files, hits = [], []
    for url, (reg, source) in urls.items():
        body = " ".join(re.sub(r"(?<=\w)-\s*\n\s*(?=\w)", "", texts.get(url, "")).split())
        refs = sorted({f"{code}FS {year}:{number}"
                       for code, year, number in DESIGNATION.findall(body)})
        identity = dict(manifest_reg=reg, line=links.get(url, ""), url=url)
        files.append(dict(**identity, mode=source["text"], chars=len(body),
                          mentions="|".join(refs), opening=body[:220]))
        for match in REGISTER.finditer(body):
            signals.add((url, body[max(0, match.start()-60):match.end()+100]))
        for match in STATUS.finditer(body):
            hits.append(dict(**identity, signal=match.group(),
                             context=body[max(0, match.start()-140):match.end()+180]))
    write(OUT / "inventory.csv", files)
    write(OUT / "status-signals.csv", hits)


def screen(group, docs):
    folder = OUT / group
    folder.mkdir(exist_ok=True)
    write(folder / "docs.csv", docs)
    redirects = Path.home() / "src/lean-swedish-law/results/redirects.csv"
    titles = Path.home() / "src/sweden-law/laws.csv"
    for name, script, first, second, *extra in [
        ("citations", "scan.py", ROOT / "build/sfs_index.json", folder / "docs.csv", titles),
        ("candidates", "candidates.py", folder / "citations.csv", redirects),
    ]:
        result = folder / (name + ".csv")
        with result.open("w", encoding="utf-8") as f:
            subprocess.run([sys.executable, "-IB", ROOT / "tools" / script, first, second, *extra],
                           stdout=f, check=True, cwd=ROOT)
        with result.open(encoding="utf-8", newline="") as f:
            print(group, name, len(list(csv.DictReader(f))))


def main():
    (OUT / "txt").mkdir(parents=True, exist_ok=True)
    manifest = WORK / "_batch10/lagar-manifest.json"
    if git("hash-object", manifest).strip() != git("rev-parse", REV + ":sources/county-pdf-manifest.json").strip():
        raise ValueError("Wrong manifest for pinned lagar commit")
    entries = {e["number"]: e["files"] for e in json.loads(manifest.read_text())["entries"]
               if e["number"][:2] in CODES}
    urls = {f["url"]: (reg, f) for reg, files in entries.items() for f in files}
    if len(urls) != sum(map(len, entries.values())):
        raise ValueError("Ambiguous manifest URL")
    names, paths = defaultdict(set), defaultdict(set)
    signals = set()
    for url, (reg, _) in urls.items():
        name = unquote(url.rsplit("/", 1)[1])
        names[reg[:2], name].add(reg)
        paths[reg[:2], url.rsplit("/", 1)[0]].add(reg)
        if REGISTER.search(name):
            signals.add((reg, name))
    if len(entries) != 5319 or len(urls) != 5402:
        raise ValueError("Unexpected archive scope")
    texts = load_texts(entries, signals)
    if len(texts) != sum(f["text"] in ("ocr", "extracted") for _, f in urls.values()):
        raise ValueError("Missing or unreadable file section")
    pdfs = cached_pdfs([f for _, f in urls.values()])
    rows, counts = [], []
    for code in CODES:
        for path in WORK.glob(f"_batch*/{code}FS.html"):
            page = unquote(html.unescape(path.read_text()))
            visible = " ".join(re.sub(r"<[^>]*>", " ", page).split())
            for content in (page, visible):
                for match in REGISTER.finditer(content):
                    signals.add((str(path.relative_to(ROOT)), content[max(0, match.start()-35):match.end()+45]))
        links = ROOT / "incoming" / ("LST" + code) / "candidate-links.txt"
        for line, value in enumerate(links.read_text().splitlines(), 1):
            title, url = value.rsplit(" https://", 1)
            url = "https://" + url
            reg, source = urls.get(url, ("", {}))
            if reg and not reg.startswith(code):
                raise ValueError(url)
            if REGISTER.search(unquote(value)):
                signals.add((f"LST{code}:{line}", title))
            hints = names[code, unquote(url.rsplit("/", 1)[1])] if not reg else set()
            same_path = paths[code, url.rsplit("/", 1)[0]] if not reg else set()
            local = ""
            if url in texts:
                local = f"txt/{code}-{line}.txt"
                (OUT / local).write_text(texts[url] + "\n", encoding="utf-8")
            digest = source.get("sha256", "")
            rows.append(dict(code=code, line=line, title=title, url=url, manifest_reg=reg,
                             mode=source.get("text", ""), sha256=digest, local_text=local,
                             cached_pdf="|".join(sorted(pdfs.get(digest, []))),
                             same_id_timestamp="|".join(sorted(same_path)),
                             filename_only="|".join(sorted(hints))))
        group = [r for r in rows if r["code"] == code]
        matched = [r for r in group if r["manifest_reg"]]
        if len({r["url"] for r in group}) != len(group):
            raise ValueError("Duplicate input URL")
        counts.append(dict(code=code, links=len(group), exact=len(matched),
                           keys=len({r["manifest_reg"] for r in matched}),
                           manifest_keys=sum(k.startswith(code) for k in entries),
                           readable_keys=len({urls[u][0] for u in texts if urls[u][0].startswith(code)}),
                           files=sum(reg.startswith(code) for reg, _ in urls.values()),
                           readable=sum(urls[u][0].startswith(code) for u in texts),
                           same_path=sum(bool(r["same_id_timestamp"]) for r in group),
                           name_only=sum(bool(r["filename_only"]) for r in group),
                           extracted=sum(r["mode"] == "extracted" for r in matched),
                           ocr=sum(r["mode"] == "ocr" for r in matched),
                           no_text=sum(r["mode"] == "no text found by OCR" for r in matched),
                           local=sum(bool(r["local_text"]) for r in matched),
                           pdf=sum(bool(r["cached_pdf"]) for r in matched)))
    write(OUT / "links.csv", rows)
    write(OUT / "summary.csv", counts)
    inventory(urls, texts, rows, signals)
    write(OUT / "register-signals.csv", [dict(source=s, context=c) for s, c in sorted(signals)])
    scanned = {}
    for group, selection in GROUPS.items():
        docs = []
        for reg in (code + "FS " + n for code, numbers in selection.items() for n in numbers.split()):
            source = entries[reg][0]  # 05FS 2023:27 has a separate announcement as file two.
            row = next(r for r in rows if r["url"] == source["url"])
            body = texts.get(row["url"], "")
            if not valid_text(reg, row, body):
                raise ValueError(f"Review transcription for {reg}")
            scanned[row["url"]] = group
            docs.append(dict(reg=reg, title=row["title"], text_file="../" + row["local_text"],
                             text_kind="base-only", version_note=f"lagar {REV[:7]}; archive {group} "
                             f"screen only; {row['mode']}; list, print, amendments and current status unverified",
                             source_url=row["url"], retrieved=source["retrieved_at"][:10]))
        screen(group, docs)
    check_leads(rows, texts, scanned)


if __name__ == "__main__":
    main()
