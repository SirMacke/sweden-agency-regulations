"""Rebuild the Stockholm, Uppsala and Kalmar follow-up scans, without the network.

Run with --prepare after the archive recovery to create the inputs, or omit
it to scan just the saved texts. No published data is changed.
"""
import argparse
import csv
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / "work/county-recovery"
DATES = {"01": "2024-12-31", "03": "undated (posted 2025-02-06)", "08": "2025-12-31"}
SWAP = {"01FS 1978:197": "01FS 1978:566", "01FS 1978:566": "01FS 1978:197"}
# Printed first pages checked individually where the PDF text misreads the prefix.
CHECKED = {*SWAP, "01FS 1979:88", "01FS 1981:132", "01FS 1994:20", "08FS 1995:15", "08FS 1999:60"}
# Three amendment rows wrap over page breaks in 01FS 2025:1.
EXTRA = {"01FS 2001:74": ["01FS 2016:39"], "01FS 2001:138": ["01FS 2016:12", "01FS 2022:11"]}
ADDED = {"01FS 2002:558": "-0", "01FS 2015:35": "-consolidated"}


def read(path):
    with path.open(encoding="utf-8", newline="") as src:
        return list(csv.DictReader(src))


def write(path, rows):
    with path.open("w", encoding="utf-8", newline="") as dest:
        w = csv.DictWriter(dest, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def stem(reg):
    return reg.replace(" ", "-").replace(":", "-")


def bulletin_text():
    results = WORK / "clk-results.json"
    if not results.exists():
        import pypdfium2 as pdfium
        jobs = []
        for issue in ("CLK 1973 B nr. 40", "CLK 1974 B nr. 23"):
            name = stem(issue)
            with pdfium.PdfDocument(WORK / "raw" / (name + ".pdf")) as pdf:
                for i in range(len(pdf)):
                    image = WORK / f"{name}-{i+1}.png"
                    pdf[i].render(scale=3.25, grayscale=True).to_pil().save(image)
                    jobs.append(dict(reg=name, page=i+1, image=str(image)))
        queue = WORK / "clk-jobs.json"
        queue.write_text(json.dumps(jobs))
        subprocess.run(["node", ROOT / "tools/browser_fetch/ocr_images.mjs",
                        WORK / "ocr", queue, results], check=True)
    pages = {}
    for r in json.loads(results.read_text()):
        group = pages.setdefault(r["reg"], [])
        if r["page"] != len(group)+1 or not r.get("text", "").strip():
            raise ValueError(f"Check OCR of {r['reg']} page {r['page']}")
        group.append(r["text"])
    assert len(pages["CLK-1973-B-nr.-40"]) >= 2 and len(pages["CLK-1974-B-nr.-23"]) == 3
    return pages


def prepare(code, out):
    (out / "txt").mkdir(exist_ok=True, parents=True)
    docs, sources, gaps = [], [], []
    rows = read(ROOT / f"work/LST{code}/list.csv")
    prior = {r["reg"] for r in read(ROOT / f"data/citations/LST{code}-docs.csv")
             if not r["version_note"].startswith("County follow-up")}
    ocr = bulletin_text() if code == "03" else {}
    # Keep the first pass in its original order, then add the two resolved entries.
    for row in sorted(rows, key=lambda r: r["reg"] in ADDED):
        reg = row["reg"]
        if reg in prior:
            continue
        amendments = [*filter(None, row["amendments"].split("; ")), *EXTRA.get(reg, [])]
        consolidated = reg == "01FS 2015:35"
        parts = [reg] + ([] if consolidated else sorted(amendments,
                         key=lambda r: tuple(map(int, re.findall(r"\d+", r)[-2:]))))
        failed, texts, evidence = [], [], []
        for part in parts:
            name = stem(SWAP.get(part, part)) + ADDED.get(part, "")
            pdf = WORK / "raw" / (name + ".pdf")
            if not pdf.exists():
                failed.append(part)
                continue
            url = pdf.with_suffix(".url").read_text()
            body = (WORK / "parts" / (name+".txt")).read_text().replace("\x02", "")
            if part in ("01FS 1988:24", "01FS 1990:9"):
                # Both page 2 prints show the number unbroken.
                body = body.replace("(1961 :568)", "(1961:568)")
            if consolidated and "senast ändrad genom 01FS 2022:34" not in body:
                raise ValueError(f"{reg}: verify consolidation")
            evidence.append(dict(reg=reg, file_role="base" if reg == part else part,
                                 source_url=url, sha256=hashlib.sha256(pdf.read_bytes()).hexdigest(),
                                 bytes=pdf.stat().st_size))
            if part == "CLK 1973 B nr. 40":
                # The shared first page also prints items 38 and 39. Pages 3–4 are maps.
                body = "\n\f\n".join(ocr[name][:2])
                body = body[body.index("B nr 40."):]
            elif part == "CLK 1974 B nr. 23":
                body = "\n\f\n".join(ocr[name])
            elif part.startswith("CLK "):
                # 1974 B 80 and the register describe different places.
                failed.append(part)
                continue
            elif part not in CHECKED:
                prefix, year, n = re.findall(r"\d+", part)
                pattern = rf"(?<!\d){prefix}\s*FS\s*{year}\s*[:.-]\s*0*{n}(?!\d)"
                if not re.search(pattern, body[:1200], re.I):
                    failed.append(part)
                    continue
            if len(body.strip()) < 160:
                failed.append(part)
                continue
            texts.append(("" if part == reg else f"=== AMENDMENT {part} ===\n") + body.strip())
        if failed:
            gaps.append({"reg":reg, "missing_or_unresolved": "; ".join(failed)})
            continue
        file = "txt/" + stem(reg) + ".txt"
        text = "\n".join(texts)
        if "\x00" in text:
            raise ValueError(f"{reg}: check NUL characters")
        (out / file).write_text("\n".join(s.rstrip() for s in text.split("\n"))+"\n")
        note = "County follow-up, list " + DATES[code]
        note += "; " + ("; ".join(amendments) or "no amendments listed")
        if consolidated:
            note += "; official consolidation through 01FS 2022:34"
        if reg.startswith("CLK "):
            note += "; Swedish OCR of printed bulletin"
        if reg in SWAP:
            note += "; printed issue differs from archive filename"
        title = {"CLK 1973 B nr. 40": "Skyddsområde för Olands kommuns grundvattentäkt på Fresta 4:2 i Alunda",
                 "CLK 1974 B nr. 23": "Skyddsområden för Tierps kommuns grundvattentäkter i Västlandsåsen och vid Finnerånger"}
        docs.append(dict(reg=reg, title=title.get(reg, row["title"].strip()), text_file=file,
                         text_kind="consolidated" if consolidated else ("base+amendments" if len(parts)>1 else "base-only"),
                         version_note=note, source_url=evidence[0]["source_url"], retrieved="2026-12-12"))
        sources.extend(evidence)
    assert len(docs) + len(gaps) + len(prior) == len(rows)
    write(out / "docs.csv", docs)
    write(out / "pdfs.csv", sources)
    if gaps:
        write(out / "unresolved.csv", gaps)
    else:
        (out / "unresolved.csv").unlink(missing_ok=True)


def scan(code, prepare_inputs):
    coll = "LST" + code
    src = ROOT / "incoming" / coll
    if prepare_inputs:
        prepare(code, src)
    dest = ROOT / "work/county-verify" / coll
    dest.mkdir(parents=True, exist_ok=True)
    docs = read(src / "docs.csv")
    files = read(src / "pdfs.csv")
    assert len(set(r["reg"] for r in docs)) == len(docs)
    assert {r["reg"]:r["source_url"] for r in docs} == {
        r["reg"]:r["source_url"] for r in files if r["file_role"] == "base"}
    for doc in docs:
        text = (src / doc["text_file"]).read_text()
        assert re.findall(r"(?m)^=== AMENDMENT (.*?) ===$", text) == [
            r["file_role"] for r in files if r["reg"] == doc["reg"] and r["file_role"] != "base"]
    for name, args in [
        ("citations", ["scan.py", ROOT / "build/sfs_index.json", src / "docs.csv",
                       Path.home() / "src/sweden-law/laws.csv"]),
        ("candidates", ["candidates.py", dest / "citations.csv",
                        Path.home() / "src/lean-swedish-law/results/redirects.csv"]),
    ]:
        with (dest / (name+".csv")).open("w") as out:
            subprocess.run([sys.executable, "-I", ROOT / "tools" / args[0], *args[1:]], stdout=out, check=True)
    print(coll, len(docs), "bases", len(files), "PDF uses")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prepare", action="store_true")
    parser.add_argument("codes", nargs="+", choices=list(DATES))
    args = parser.parse_args()
    for code in args.codes:
        scan(code, args.prepare)
