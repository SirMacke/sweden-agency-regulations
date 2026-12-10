# Phase 2 batch 14 — coverage, 2026-12-10

| Collection | In force (scope) | Scanned | Citations | Candidates | Confirmed | Typos | Print yes/no/unclear |
|---|---:|---:|---:|---:|---:|---:|---|
| SKOLFS (partial) | 11 | 11 | 267 | 22 (21 distinct keys) | 0 (0 live, 0 legacy) | 0 | 0/0/0 |

## SKOLFS

**Only the eleven bases with unresolved candidate rows from the previous lagar scan have been checked against the current official register and all listed printed amendments. The rest of SKOLFS remains unchecked in this batch; this is not full collection coverage or a claim that SKOLFS has no stale citations.** The earlier dispositions outside these eleven in `data/verified/SKOLFS.csv` are unchanged.

Max's browser confirmed Gällande status for all eleven bases in the [agency register](https://www.skolverket.se/styrning-och-ansvar/regler-och-ansvar/sok-forordningar-och-foreskrifter-skolfs#/), fetched 11 printed bases and all 50 listed amendments on 2026-12-10. All 61 have extractable text; no failed fetches or image-only PDFs. Exact URLs and SHA256 hashes in `incoming/SKOLFS/pdfs.csv`, amendment checklist in `incoming/SKOLFS/register-search.csv`; `pdftotext -enc UTF-8 -layout` text layers in `incoming/SKOLFS/txt/`. No PDF images retained for independent visual inspection, and no request to Skolverket from this server. Two null characters in the 2012:8 text layer represent form checkboxes (Ja/Nej), not citations. Some line-wrap hyphenation and running headers interrupt the extracted text.

The offline import `python3 -I tools/fetch_skolfs_browser.py` validates that the register, base and amendment PDFs and concatenated text markers agree, and orders amendments chronologically (register relevance order is not chronological). Generates `work/SKOLFS_B/docs.csv`, `pdfs.csv`, `txt/`; preserves `work/SKOLFS/` (the previous broader preliminary scan). Run the standard scan and candidate tools on `work/SKOLFS_B/` using the pinned index and redirects. The 267 citations include base, amendment and historical wording; they are not 267 distinct live references. The 22 raw candidates reduce to 21 distinct `(reg,cited_sfs,kap,par)` keys when whitespace is normalized: an obsolete 2000:832 2 § citation in 2012:8 was emitted twice due to different spaces in base and amendment text. Both are resolved by the same verification row. No scanner code changes.

All 19 earlier `unverified` rows are now `superseded` on printed-amendment evidence. Two new distinct scanner candidates: SKOLFS 2012:8 bilaga 1 (2010:800, 21 kap. 20 b §) superseded; SKOLFS 2010:33 (2010:2039, 15 kap. 2 §) historical amendment ingress only. Thus 20 superseded, 1 historical; no confirmed candidate or typo. The superseding acts and latest wordings are linked in `data/pending/evidence_batch14.md`. No positive print checks are called for by the print-check brief; batch14 CSV is header-only.

Also checked substantive older citations incorrectly filtered as `hist` by the scanner's sentence context: SKOLFS 2010:30 old 3 § (1996:1206) was repealed and old 2 a § (1992:394) renumbered and rewritten by 2011:192; SKOLFS 2010:31 old 3 § (1996:1206) was replaced by 2011:193. Other multi-paragraph lists or same-act references to old chapters in the 2012:8 original/amendment texts were also removed when their provisions were rewritten, e.g. 21 kap. 18, 19, 23 and 24 §§ and 22 kap. 29 § skollagen. These are not additional raw live scanner candidate rows. Historical references in ingresses and transition provisions do not imply a present substantive reference.

Outputs: `data/verified/SKOLFS.csv`, `data/pending/print_check_batch14.csv`, `data/pending/evidence_batch14.md`. No edits to shared findings, checked registry, site or report; no commits or Lean builds.
