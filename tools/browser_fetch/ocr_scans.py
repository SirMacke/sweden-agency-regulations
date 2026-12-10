"""Render image-only PDFs with PDFium and retain clearly labelled OCR evidence.

Requires pypdfium2/Pillow and a temporary npm install of tesseract.js and
@tesseract.js-data/swe. Never sends agency document images to a service.
OCR output is separate from docs.csv: it is not independent print verification.
"""
import argparse
import csv
import json
import re
import subprocess
from pathlib import Path
from collections import defaultdict

import pypdfium2 as pdfium

ROOT = Path(__file__).resolve().parents[2]


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("collection")
    parser.add_argument("staging", type=Path)
    parser.add_argument("runtime", type=Path)
    parser.add_argument("--image-manifest", type=Path, help="Explicit local image-only issue list (reg, local), instead of collection manifest")
    args = parser.parse_args()
    stage = args.staging.resolve() / args.collection
    out = ROOT / "incoming" / args.collection
    image_dir = stage / "ocr-images"
    image_dir.mkdir(exist_ok=True)
    if args.image_manifest:
        parts = json.loads(args.image_manifest.read_text(encoding="utf-8"))
        missing = {part["reg"] for part in parts}
    else:
        docs = {row["reg"] for row in rows(out / "docs.csv")}
        missing = {row["reg"] for row in rows(out / "pdfs.csv") if row["reg"] not in docs}
        parts = json.loads((stage / "manifest.json").read_text(encoding="utf-8"))["documents"]
    existing = rows(out / "ocr.csv") if (out / "ocr.csv").exists() else []
    completed = {row["reg"] for row in existing if row["pages"] == row["pages_ocr"] and (out / row["text_file"]).exists()}
    jobs = []
    for part in parts:
        if part["reg"] not in missing or part["reg"] in completed or not part.get("local"):
            continue
        pdf = pdfium.PdfDocument(part["local"])
        try:
            for index in range(len(pdf)):
                image = image_dir / (Path(part["local"]).stem + f"-{index + 1:03}.png")
                page = pdf[index]
                bitmap = page.render(scale=300 / 72, grayscale=True)
                bitmap.to_pil().save(image)
                bitmap.close()
                page.close()
                jobs.append({"reg": part["reg"], "page": index + 1, "image": str(image)})
        finally:
            pdf.close()
    if not jobs:
        return
    jobfile, resultfile = stage / "ocr-jobs.json", stage / "ocr-results.json"
    jobfile.write_text(json.dumps(jobs, ensure_ascii=False), encoding="utf-8")
    subprocess.run(["node", str(Path(__file__).with_name("ocr_images.mjs")), str(args.runtime), str(jobfile), str(resultfile)], check=True)
    by_reg = defaultdict(list)
    for result in json.loads(resultfile.read_text(encoding="utf-8")):
        by_reg[result["reg"]].append(result)
    (out / "ocr").mkdir(exist_ok=True)
    summary = [row for row in existing if row["reg"] not in by_reg]
    for reg, pages in by_reg.items():
        name = re.sub(r"[^\w.-]+", "-", reg) + ".txt"
        text = "\n\n".join(f"=== OCR PAGE {page['page']} (confidence {page.get('confidence', 'failed')}) ===\n" + page.get("text", page.get("error", "")) for page in pages)
        (out / "ocr" / name).write_text(text, encoding="utf-8", newline="\n")
        scores = [p["confidence"] for p in pages if "confidence" in p]
        summary.append({"reg": reg, "text_file": "ocr/" + name, "pages": len(pages), "pages_ocr": len(scores),
                        "mean_confidence": round(sum(scores) / len(scores), 1) if scores else "",
                        "note": "Unverified Swedish machine OCR; compare against printed PDF before citation"})
    with (out / "ocr.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(summary[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(summary)


if __name__ == "__main__":
    main()
