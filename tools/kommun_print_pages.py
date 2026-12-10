"""Render candidate PDF pages for visual checking, using PDFium and independent text extraction.
Install pypdfium2 into work/kommun/vendor; output images stay in work/kommun.
"""
import csv
import re
import sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path("work/kommun/vendor").resolve()))
import pypdfium2 as pdfium

root = Path("work/kommun")
for p in root.glob("*/candidates.csv"):
    m=p.parent
    rows=list(csv.DictReader(p.open()))
    pairs={(r["reg"],r["cited_sfs"]) for r in rows}
    if m.name=="stockholm":
        pairs.add(("avfall","202:614"))
    target=m/"print"
    target.mkdir(exist_ok=True)
    for reg,sfs in sorted(pairs):
        pdf=m/"raw"/(reg+".pdf")
        if not pdf.exists(): continue
        d=pdfium.PdfDocument(pdf)
        for i,page in enumerate(d,1):
            t=page.get_textpage().get_text_range()
            if not re.search(r"(?<!\d)"+r"\s*:\s*".join(map(re.escape,sfs.split(":")))+r"(?!\d)",t):continue
            bitmap=page.render(scale=1.5)
            bitmap.to_pil().save(target/f"{reg}-{i}.png")
            print(m.name,reg,sfs,i,sep="\t")
# Ydre's two-page image-only regulation.
d=pdfium.PdfDocument(root/"ydre/raw/alkohol.pdf")
for i,p in enumerate(d,1):
    p.render(scale=1.7).to_pil().save(root/"ydre/print"/f"alkohol-{i}.png")
