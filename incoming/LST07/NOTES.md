# Kronoberg · 07FS · 2026-12-12

These are the three remaining bases from the [list as of 2025-12-31](https://www.lansstyrelsen.se/kronoberg/om-oss/om-lansstyrelsen-i-kronobergs-lan/lanets-forfattningssamling/regelforteckning.html).
No amendments are listed for them. The 12 previously checked bases stay separate.

`docs.csv` points to the reviewed UTF-8 scan inputs. `pdfs.csv` records each official
URL, SHA-256 and byte count. Each PDF is one image page. Swedish OCR at 2.8×
render scale was checked against the three prints. I corrected the series, headings,
section signs and text, joined split words and removed spaces after SFS colons.
The print's combined parenthesis around the ordinance and its amendment is retained.

Run `.venv/bin/python -I tools/import_county_07_12.py` from the repository root.
The [review evidence](../../data/pending/evidence_county_07_12.md) covers the three
historical legal bases missed by the scanner and the separate validity question.
