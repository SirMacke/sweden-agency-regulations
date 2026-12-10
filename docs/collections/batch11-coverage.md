# Phase 2 batch 11 — coverage, 2026-12-10

| Collection | In force (scope) | Scanned | Citations | Candidates | Confirmed | Typos | Print yes/no/unclear |
|---|---:|---:|---:|---:|---:|---:|---|
| RFS | 37 | 36 | 243 | 6 | 4 | 0 | 4/0/0 |
| FRAFS | 0 identified (total unverified) | 0 | 0 | 0 | 0 | 0 | 0/0/0 |
| STAFS | 37 | 37 | 158 | 6 | 0 | 0 | 0/0/0 |
| UBMFS | 0 identified (total unverified) | 0 | 0 | 0 | 0 | 0 | 0/0/0 |

## RFS

Official [numerical register, 1 October 2026](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/foreskrifter-i-riksdagsforvaltningens-forfattningssamling/numeriskt-register-over-gallande-rfs-forfattningar_zzd4reg/) (38 numbered base items including repealed RFS 1996:4, explicitly retained in the register solely for its transitional provisions; excluded here). Included the listed normative tillkännagivande and stadgar. Matched both pages of [Riksdagen's open data](https://data.riksdagen.se/dokumentlista/?doktyp=rfs&utformat=json&sz=500) to the register; RFS 2026:8 has effective date 2027-01-01 and is excluded. The API's `Gällande` flag alone is insufficient (includes some pure repeals and a superseded base).

13 base+amendments (including two omtryck), 10 base-only, 13 consolidated (12 official fulltexts, one lagar). Most old printed PDFs are scans, but the official fulltext PDFs have text layers. **Gap:** RFS 1988:1 [base](https://data.riksdagen.se/fil/67E170D5-BB34-4A18-9F29-1C7B6D272F97) and [1998:4 amendment](https://data.riksdagen.se/fil/F79CB617-D90D-4474-87BC-BD50FD55C7F0) are image-only (no fulltext available); require transcription/OCR, not a server access block. RFS 2012:1's printed amendment 2014:8 [PDF](https://data.riksdagen.se/fil/950FF956-DFA5-4C3E-B1BE-04231064CCF8) timed out twice; its official fulltext through RFS 2026:2 substituted. RFS 2025:1's printed base [PDF](https://data.riksdagen.se/fil/6250BA59-99D1-4C58-B0F3-8B25BED14796) and [prior fulltext](https://data.riksdagen.se/dokument/HDD41f364.html) now 404; live fulltext includes future amendment 2026:8. Used lagar commit `17d82d3970bc663e48b2e35194083271e3ac1485`, collected 2026-10-30, consolidated through 2025:4 (no candidate). Scanner does not capture the bare SFS numbers in RFS 1983:1's appendix; it is a manual-review gap, not a claim of no stale citations in that appendix. No bot-blocked URLs.

## STAFS

Official [Gällande föreskrifter](https://regelverk.swedac.se/foreskrifter/) list: 37 bases, plus applicable amendment and consolidated entries. Matched amendments to base via official Markdown metadata; 2026:5 and 2026:6 enter force 2027-01-01 and are excluded. Scanned base plus effective amendments (14) or unamended bases (23), using official Markdown with links converted to visible labels and PDF text when no Markdown conversion exists. Six scanner candidates all superseded by explicit amendment wording. No gaps or browser queue items.

## FRAFS

Official [FRA föreskrifter](https://www.fra.se/cyberforsvar/ncsc/foreskrifter.4.1c31366219e925a606961.html) page explains the transfer of rulemaking responsibility to FRA on 1 July 2026 and lists existing MCFFS/MSBFS enactments unchanged; these belong to those collections, not FRAFS. [FRA legislation](https://www.fra.se/omfra/tillstandkontrollochgranskning/lagstiftning.4.55af049f184e92956c42a65.html) and site/search checks did not reveal a public FRAFS issue or a separate numerical register. Zero published FRAFS identified, but cannot assert a formally empty collection (no exhaustive register). No bot block, no browser queue. No scan rows or fetch script for a collection with no identified items.

## UBMFS

Agency site is [ubm.se](https://ubm.se/), not the older redirected domain. Checked [official publications](https://ubm.se/publikationer), [sitemap](https://ubm.se/sitemap1.xml.gz) (279 URLs, no regulations index or UBMFS issues), [2025 annual report](https://ubm.se/publikationer/publikationer/2026-02-20-arsredovisning-2025) (references to regulations of other agencies only), and exact collection-name searches. UBM has an authorisation to issue rules, e.g. [SFS 2025:37 §2](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/forordning-202537-om-skyldighet-att-lamna_sfs-2025-37/), but no published UBMFS identified. No affirmative empty-register statement; total unverified, no scan rows. No bot block or browser-queue item.

## Outputs

`tools/fetch_rfs.py`, `tools/fetch_stafs.py`; `work/{RFS,STAFS}/{docs,citations,candidates}.csv` plus raw/txt, `data/verified/{RFS,STAFS}.csv`, `data/pending/print_check_batch11.csv`, `data/pending/evidence_batch11.md`. Other shared data and Lean not edited/run. Four print quotes matched exact whitespace-normalised extraction on identified printed PDF pages.
