# Skåne · 11FS and 12FS · 2026-12-12

This increment covers 44 remaining bases (8 Kristianstad and 36 Malmöhus or Skåne)
and four listed amendments in the [2026 register](https://www.lansstyrelsen.se/download/18.3310b5dd19bfec8bd5d21963/1769768763748/Regelf%C3%B6rteckning%202026.pdf)
as of 2025-12-31. The 15 previously checked bases stay separate.

`docs.csv` points to UTF-8 scan inputs, one per base. Titles describe the printed
subject where a register label is truncated or covers just one locality. In
`pdfs.csv`, `reg` is the listed base and `file_role` is `base` or the amendment's
own designation. Each row gives the issue URL, SHA-256 and byte count.
The four `=== AMENDMENT … ===` sections follow list grouping and chronology.
Read the relevant part's URL from the manifest. Scanner rows carry the base URL.
The files retain earlier wording for comparison. In particular 11FS 1990:28
names an April decision, so its placement alone cannot establish what it amends.

Source texts are printed regulatory prose. Swedish OCR covers pre-2000 texts,
2008:166, 2011:39 and 2014:8. Other texts use the PDF layer. See the
[method and omissions](../../docs/collections/county-followup-07-12.md) before
using the texts. Maps and coordinates must be read in the originals.

Run `.venv/bin/python -I tools/import_county_07_12.py` from the repository root.
See [first review](../../data/pending/evidence_county_07_12.md) for the Malmö
title discrepancy, ended restrictions and manual checks.
