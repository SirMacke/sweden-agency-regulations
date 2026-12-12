"""Reconcile county archive captures with unresolved annual-list entries.

Run after county_folders.py. Only select observed PDF links, never synthesize
PDF URLs from issue numbers. Keep the results separate from the published audit.
"""
import argparse
import hashlib
import json
import re
from collections import defaultdict
from datetime import date
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import unquote, urlsplit

from pypdf import PdfReader

from fetch_printed import Fetcher
from prepare_county import ROOT, read_csv, write_csv

WORK = ROOT / "work/county-recovery"
NVR = "https://geodata.naturvardsverket.se/handlingar/rest/dokument/"
# Alternative official prints matched against Uppsala's annual list.
SUPPLEMENT = {"03FS 1981:45": NVR + "1042986", "03FS 1990:1": NVR + "1044245",
              "CLK 1973 B nr. 40": NVR + "1044257", "CLK 1974 B nr. 23": NVR + "1046179",
              "CLK 1974 B nr. 80": NVR + "1044256"}


def identify(text, county):
    """Parse only a leading designation. The former 11FS is distinct from 12FS."""
    if county == "08" and (k := re.match(r"^(19\d{2})(\d{2,3})\b", text)):
        return f"08FS {k[1]}:{int(k[2])}"
    m = re.match(r"(?:(\d{2})?[ _-]*FS[ _-]*)?(\d{4})[ _:.-]+0*(\d+)(?!\d)", text.strip(), re.I)
    if not m or (not m[1] and county == "12" and int(m[2]) < 1997):
        return None
    return f"{m[1] or county}FS {m[2]}:{int(m[3])}"


def archive(code):
    links = defaultdict(set)
    for path in sorted((WORK / code).glob("*.json")):
        for page in json.loads(path.read_text()):
            if page["reg"] != code + "FS":
                raise ValueError(path)
            for item in page["links"]:
                url = item["href"]
                parsed = urlsplit(url)
                if parsed.netloc != "www.lansstyrelsen.se" or parsed.scheme != "https":
                    continue
                filename = unquote(parsed.path.split("/")[-1])
                if not filename.lower().endswith(".pdf"):
                    continue
                keys = {identify(s, code) for s in (filename, item["text"])} - {None}
                if len(keys) == 1:
                    links[keys.pop()].add(url)
    # lagar identifies some post-2019 amendments. Fetch the county's own PDF.
    for entry in json.loads((ROOT / "work/_batch7/lagar-manifest.json").read_text())["entries"]:
        reg = entry["number"]
        if reg.startswith(code+"FS ") and not links.get(reg) and len(entry["files"]) == 1:
            url = entry["files"][0]["url"]
            if url.startswith("https://www.lansstyrelsen.se/download/"):
                links[reg].add(url)
    for reg, url in SUPPLEMENT.items():
        if code == "03" and not links.get(reg):
            links[reg].add(url)
    return links


def inspect(reg, url, fetch, download):
    key = reg.replace(" ", "-").replace(":", "-")
    file = WORK / "raw" / (key+".pdf")
    info = {"issue": reg, "source_url": url, "sha256": "", "pages": "", "status": "link only"}
    if not url:
        return {**info, "status": "missing or ambiguous"}
    if re.search(r"%0[ad]", url, re.I):
        return {**info, "status": "line break in official URL"}
    if not file.exists() and download:
        try:
            file.write_bytes(fetch.pdf(url))
            file.with_suffix(".url").write_text(url)
        except HTTPError as exc:
            if exc.code not in (404, 410):
                raise
            return {**info, "status": f"HTTP {exc.code}"}
    if not file.exists():
        return info
    if file.with_suffix(".url").read_text() != url:
        raise ValueError(f"{reg}: cached source changed")
    info["sha256"] = hashlib.sha256(file.read_bytes()).hexdigest()
    pdf = PdfReader(file)
    pages = [page.extract_text() or "" for page in pdf.pages]
    info["pages"] = len(pages)
    text = "\n\f\n".join(pages)
    (WORK / "parts" / (key+".txt")).write_text(text)
    # A title match cannot establish that the rule is still in force.
    if reg.startswith("CLK "):
        return {**info, "status": "needs separate bulletin review"}
    prefix, year, number = re.findall(r"\d+", reg)
    heading = text[:1200]
    if len(text.strip()) < 160:
        info["status"] = "needs OCR"
    elif not re.search(rf"(?<!\d){prefix}\s*FS\s*{year}\s*[:.-]\s*0*{number}(?!\d)", heading, re.I):
        info["status"] = "check issue number"
    else:
        info["status"] = "text matched"
    return info


def stockholm_supplement(fetch, download):
    """Replay the individually reviewed sources, including two identical prints."""
    import pypdfium2 as pdfium
    for row in read_csv(ROOT / "incoming/LST01/supplement.csv"):
        stem = "01FS-" + row["issue"].replace(":", "-")
        file = WORK / "raw" / (stem + ".pdf")
        url = row["url"]
        if not url.startswith("https://www.lansstyrelsen.se/download/") or file.parent != WORK / "raw":
            raise ValueError(url)
        if not file.exists() and download:
            data = fetch.pdf(url)
            if hashlib.sha256(data).hexdigest() != row["sha256"]:
                raise ValueError(f"{stem}: changed print, needs review")
            file.write_bytes(data)
            file.with_suffix(".url").write_text(url)
        if not file.exists():
            continue
        if (file.with_suffix(".url").read_text() != url
                or hashlib.sha256(file.read_bytes()).hexdigest() != row["sha256"]):
            raise ValueError(f"{stem}: cache mismatch")
        with pdfium.PdfDocument(file) as pdf:
            pages = [pdf[i].get_textpage().get_text_bounded() for i in range(len(pdf))]
        assert len(pages) == int(row["pages"])
        (WORK / "parts" / (stem + ".txt")).write_text("\n\f\n".join(pages).replace("\r", ""))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("codes", nargs="+", choices=["01", "03", "07", "08", "12"])
    parser.add_argument("--download", action="store_true")
    args = parser.parse_args()
    for d in ("raw", "parts", "txt"):
        (WORK / d).mkdir(parents=True, exist_ok=True)
    fetch = Fetcher()
    sources, docs, gaps = {}, [], []
    for code in args.codes:
        links = archive(code)
        rows = [r for r in read_csv(ROOT / f"work/LST{code}/list.csv") if not r["pdf"]]
        for row in sorted(rows, key=lambda x: len(x["amendments"])):
            reg = row["reg"]
            parts = [reg] + sorted(filter(None, row["amendments"].split("; ")),
                                   key=lambda x: tuple(map(int, re.findall(r"\d+", x)[-2:])))
            for part in parts:
                if part not in sources:
                    urls = links.get(part, set())
                    url = next(iter(urls)) if len(urls) == 1 else ""
                    sources[part] = inspect(part, url, fetch, args.download)
                    print(part, sources[part]["status"], flush=True)
                if part == reg and not sources[part]["sha256"]:
                    break
            blocked = [p for p in parts if p in sources and sources[p]["status"] != "text matched"]
            gaps.append({"county":code, "reg":reg, "amendments":row["amendments"],
                         "status":sources[reg]["status"], "unresolved": "; ".join(blocked)})
            if blocked:
                continue
            text = ""
            for part in parts:
                key = part.replace(" ", "-").replace(":", "-")
                if part != reg:
                    text += f"\n=== AMENDMENT {part} ===\n"
                text += (WORK / "parts" / (key+".txt")).read_text()
            name = "txt/" + reg.replace(" ", "-").replace(":", "-") + ".txt"
            (WORK / name).write_text(text)
            docs.append(dict(reg=reg, title=row["title"], text_file=name,
                             text_kind="base+amendments" if len(parts)>1 else "base-only",
                             version_note="County register follow-up, currency pending review",
                             source_url=sources[reg]["source_url"], retrieved=date.today().isoformat()))
    if "01" in args.codes:
        stockholm_supplement(fetch, args.download)
    for name, rows in [("sources",list(sources.values())), ("gaps",gaps), ("docs",docs)]:
        if rows:
            write_csv(WORK / (name+".csv"), list(rows[0]), rows)
        else:
            (WORK / (name+".csv")).unlink(missing_ok=True)
    print(len(docs), "bases ready for preliminary scan of", len(gaps))


if __name__ == "__main__":
    main()
