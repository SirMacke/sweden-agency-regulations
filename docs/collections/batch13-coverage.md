# Phase 2 batch 13 — coverage, 2026-12-10

| Collection | In force (scope) | Scanned | Citations | Candidates | Confirmed | Typos | Print yes/no/unclear |
|---|---:|---:|---:|---:|---:|---:|---|
| BOLFS | 12 | 12 | 81 | 8 | 6 (6 live, 0 legacy) | 0 | 6/0/0 |

## BOLFS

[Agency list](https://bolagsverket.se/omoss/varverksamhet/styrochplaneringsdokument/bolagsverketsforeskrifterbolfs.2161.html), Gällande föreskrifter, last updated 2025-09-03: 12 bases and seven amendments. Seven base-only and five base+amendments. All 19 printed PDFs were fetched by Max's everyday Chrome on 2026-12-10 and extracted with `pdftotext -enc UTF-8 -layout`; consolidated versions and allmänna råd-only BOLFS 2012:1 excluded. All have text layers. No request to Bolagsverket from this server (CAPTCHA in prior browser fetch recorded in `incoming/BOLFS/NOTES.md`). The earlier BOLFS 2006:3 layout extraction is garbled/overprinted; however BOLFS 2009:1 is a readable omtryck of the whole BOLFS 2004:4, and BOLFS 2019:2 subsequently replaces 5 §. No gap in the current wording from that superseded amendment. Some older headers have overlapping text.

Two scanner candidates are historical amendment-number footnotes in BOLFS 2018:1, not substantive citations. Six literal obsolete-act references (first-pass live), with redirect/transition questions for the two insurance references in BOLFS 2022:1 (see evidence). All six checked in the supplied printed PDF text layers; no independent visual inspection of the original PDFs.

**Outside the live non-ok scanner candidates:** BOLFS 2019:1 title cites “3 § lagen (2010:1053) om auktorisation av patentombud” although 2010:1053 is the ordinance and 2010:1052 is the law; the listing reproduces that title. The scanner marks the title citation `ok/hist` (3 § exists in the ordinance) and the ingress separately correctly cites the ordinance. Flagged here for possible separate title-typo review, not included in candidate or print-check counts. No scanner changes or invented candidate rows.

## Outputs

Offline import via `tools/fetch_bolfs.py`, preserving `docs.csv`, `pdfs.csv` and `txt/` from `incoming/BOLFS/` in `work/BOLFS/`. Unchanged scanner/candidates tools. Verification in `data/verified/BOLFS.csv`, print checks in `data/pending/print_check_batch13.csv`, evidence in `data/pending/evidence_batch13.md`. No shared findings/checked/site/report edits, no commits or Lean builds.
