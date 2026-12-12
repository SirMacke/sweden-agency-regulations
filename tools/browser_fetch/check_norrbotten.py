"""Inspect the eight unidentified Norrbotten annual files missing from the offline screen.

Run from the root with .venv/bin/python tools/browser_fetch/check_norrbotten.py
Add --download for live retrieval. The first page or filename alone cannot
establish an in-force list. The text is retained locally for review.
"""
import argparse
import hashlib
import re
from urllib.parse import urlsplit
import pypdfium2 as pdfium
from fetch_printed import Fetcher
from prepare_county import ROOT, write_csv

OUT = ROOT / "work/county-recovery/LST25"
LINKS = ROOT / "incoming/LST25/candidate-links.txt"
LINES = [58, 109, 213, 214, 255, 273, 386, 395]


def main(download):
    OUT.mkdir(exist_ok=True, parents=True)
    links = LINKS.read_text().splitlines()
    fetch = Fetcher()
    rows = []
    for line in LINES:
        label, url = links[line-1].rsplit(" ", 1)
        if not re.fullmatch(r"(?:Författningar |register-ff-)\d{4}\.pdf", label):
            raise ValueError(f"Check source line {line}")
        if urlsplit(url).netloc != "www.lansstyrelsen.se" or not url.startswith("https://"):
            raise ValueError(url)
        path = OUT / f"{line}.pdf"
        if not path.exists() and download:
            path.write_bytes(fetch.pdf(url))
            path.with_suffix(".url").write_text(url)
        if path.with_suffix(".url").read_text() != url:
            raise ValueError("Source changed")
        with pdfium.PdfDocument(path) as doc:
            pages = [doc[i].get_textpage().get_text_bounded() for i in range(len(doc))]
        path.with_suffix(".txt").write_text("\n\f\n".join(pages))
        weak = [str(n) for n, body in enumerate(pages, 1) if len(body.strip()) < 50]
        rows.append(dict(line=line, title=label, url=url, sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                         pages=len(pages), sparse_pages=" ".join(weak)))
        print(line, len(pages), len(weak), flush=True)
        write_csv(OUT / "annual.csv", list(rows[0]), rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--download", action="store_true")
    main(parser.parse_args().download)
