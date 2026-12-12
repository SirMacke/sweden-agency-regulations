# Kronoberg and Skåne annual lists · offline follow-up, 2026-12-12

The increment fills every missing **listed designation** in these two snapshots.
It adds no proposed findings. Both lists refer to 2025-12-31. Neither establishes
how many rules still apply. In Skåne at least two listed bans have printed end
dates before the list date. Keep the denominators as list counts.

| List | Prior bases | New bases | Amendment PDFs | New PDF pages | Combined bases | New citations (live / hist) | New candidates |
|---|---:|---:|---:|---:|---:|---:|---:|
| [Kronoberg](../../incoming/LST07/NOTES.md) | 12 | 3 | 0 | 3 | 15/15 | 2 (2 / 0) | 0 |
| [Skåne and predecessors](../../incoming/LST12/NOTES.md) | 15 | 44 | 4 | 89 | 59/59 | 40 (35 / 5) | 0 |

The comparison used `work/LST{07,12}/list.csv`, the respective gap lists,
`data/checked.csv` and the existing document, citation and verified tables.
The base sets are disjoint. Retain the previous 26 and 39 scanner rows respectively
and both prior Kronoberg verdicts. The combined citation counts would be 28 and 79.
The new scanner emits `best_match`. Merge by column name when the older header lacks it.
No published files were updated in this pass.

## Reproduce from the reviewed inputs

With the project's SFS index and local sister repositories, run from the root

```sh
.venv/bin/python -I tools/import_county_07_12.py
```

The [replay script](../../tools/import_county_07_12.py) reads only the two
incoming sets and local reference files by default. It runs `tools/scan.py`
with `build/sfs_index.json` (2026-10-28) and `~/src/sweden-law/laws.csv`, then
`tools/candidates.py` with `~/src/lean-swedish-law/results/redirects.csv`.
Each directory under `work/county-verify/{LST07,LST12}/` gets `citations.csv`,
`candidates.csv` and `verified.csv`. The latter two contain just headers.
The script stops on a changed result count, unexpected verdict or new candidate.
Use `--check-sources` to also reconcile the two local lists, prior records,
amendment designations, PDF sizes, hashes and companion URLs against the recovery cache.

## Source checks and limits

The 51 distinct official PDFs came from `work/county-recovery/raw/`. Each has a
same-stem `.url`. I checked the rendered first pages for designation and subject,
reviewed the citations and amendments in print, and screened the remaining pages
for additional text. The 92 pages include maps and empty or template pages.
The PDF layer in `work/county-recovery/parts/` is empty or whitespace for the
three 07FS issues and 12FS 2008:166 and 2011:39. Many older layers split words,
digits and section signs.

For the OCR sources identified in the two NOTES files I rendered the prose pages
with pypdfium2/PIL at 2.8× scale and ran `tools/browser_fetch/ocr_images.mjs`
with the local Swedish Tesseract runtime under `work/county-recovery/ocr/`.
For the eight pages of 12FS 1989:55 I isolated the main column to avoid marginal
noise. The versioned scan inputs include human corrections to citations, issue
numbers, reading order, hyphenation and OCR noise. They omit some mastheads,
signatures, map labels, coordinate annexes and printer matter. OCR errors may
remain in prose and coordinates. Reproduce the scan from these text files.

12FS 2003:617, 2003:1590 and 2007:172 cite maps but their supplied PDF pages
2–3 contain template material (`12FS 1997:NR`). The same placeholders follow
2004:202 and 2006:376. No map content was inferred. The earlier instruments
incorporated by 11FS 1989:37 are outside the supplied set. There was no new
search for later changes or local re-examination decisions. See the
[review record](../../data/pending/evidence_county_07_12.md) before import.
