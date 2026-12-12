# Seven county archives, offline screen on 2026-12-12

**Current scope remains unknown for all seven counties.** The local sources
yielded publication registers and specific commencements, repeals and amendments.
No 18 c § inventory of regulations in force or equivalent current-status statement
for the selected bases surfaced. A start date, an open-ended clause or a future
sunset cannot rule out intervening changes. Keep these counties out of checked
totals on this evidence. The [subsequent print review](county-archive-prints.md) kept all 24 leads outside the published totals.

Start with [the 24 exact PDF leads](county-archive-leads.csv). Each row gives
the designation, line in `incoming/LSTxx/candidate-links.txt`, subject, provisional
status, a literal Swedish extract with whitespace collapsed, the next check and
the full source URL. Of these, 21 were scanned. Three are held for reconstruction
or conflicting dates. For every lead, obtain an official current list or specific
status evidence, the print and subsequent amendments, corrections and appeal
outcomes. Check whether water protection belongs in a separate register.
The CSV is a shortlist, not a census.

## Reconciliation

All 5,319 pinned Git records were local. Each designation can group multiple
files, including annexes, other issues and even yearly compilations. The second
and third columns count readable records and file sections respectively, each
over its archive total. The last three columns concern the filtered input links
only. A URL must match the manifest byte for byte to supply a text.

| County | Designations | Files | Links | Exact URLs (distinct designations) | With text |
|---|---:|---:|---:|---:|---:|
| 05 Östergötland | 284 / 290 | 289 / 295 | 185 | 114 (113) | 108 |
| 09 Gotland | 91 / 91 | 91 / 91 | 31 | 26 (26) | 26 |
| 18 Örebro | 1,799 / 1,800 | 1,807 / 1,808 | 1,147 | 1,147 (1,146) | 1,147 |
| 19 Västmanland | 165 / 165 | 189 / 189 | 125 | 125 (101) | 125 |
| 20 Dalarna | 573 / 574 | 573 / 574 | 178 | 178 (178) | 177 |
| 23 Jämtland | 1,646 / 1,652 | 1,646 / 1,652 | 877 | 877 (877) | 877 |
| 25 Norrbotten | 747 / 747 | 793 / 793 | 436 | 314 (305) | 314 |
| **Total** | **5,305 / 5,319** | **5,388 / 5,402** | **2,979** | **2,781 (2,746)** | **2,774** |

- The archive has 5,309 extracted sections and 79 OCR sections. Fourteen
  failed OCR. Only labels and URLs could be screened for 05FS 2015:3–5, 7,
  16, 18, 18FS 1997:88, 20FS 2011:12, 23FS 2007:5, 9, 141, 2009:56 and
  2010:29, 32. Even readable sections can lack tables, maps or pages.
- Exact links include 2,726 extracted, 48 OCR and seven failed OCR files.
  There are 2,780 distinct hashes. LST18 lines 1145–46 duplicate 2023:7.
  The sole identical cached PDF found for the links is municipal 25FS 2008:53,
  line 354, in `work/kommun/alvsbyn/raw/ordning.pdf`. Line 300 points to
  2012:8 for Älvsbyn. Other municipal comparisons are in `kommun-M10.md`.
- Of 198 unmatched links, 29 in 05 share a decoded filename. LST25 line 51
  shares an ID and timestamp with 2021:13 but the name differs. No substitution.
  The other 168 are 42 in 05, five in 09 and 121 in 25. Gotland has a bare
  `09FS-2016-1.pdf` and four 2021:8 annexes. Of all 122 unmatched in 25,
  107 titles contain “bilaga”, “karta” or “kartor”.

## Register and status search

Searched all seven link lists, 13 cached landing pages from batches 7, 9 and
10, archive filenames and print labels, and all readable sections, including
those without input links. The script searches for list and register terminology,
18 c §, the publication ordinance, current and ceased wording, dates, amendments,
replacements and repeal clauses. It also indexes explicit county-series numbers
to catch lists under generic labels and cross-check later references. We reviewed
register-like hits, repeated issue numbers and status passages for promising
bases. This is a text search with selective review. OCR defects, references by
place or case number and unpublished or missing decisions can defeat it.

The run produced 503 register contexts and 7,779 status matches in 4,249
file sections. No different manifest group explicitly cited one of the 83
selected numbers in the recognized `xxFS YYYY:N` format. This check misses
unnumbered replacements and changes filed under the same designation.

- Norrbotten has 18 generic `Författningar YYYY.pdf` links and two
  `register-ff` links. Ten readable files for 2001–08 and 2010–11 contain
  numbered publication entries. The 2011 text covers just two. The 2018 file
  (line 202) bundles issues including expired restrictions. The 2019 file
  (line 153, grouped under 2016:32) opens with “NUMMERLIGGARE FÖR
  FÖRFATTNINGSSAMLING 2019” and includes issue texts. None identifies
  regulations still in force across years. Six generic files for 2014–17,
  2020 and 2021 (latest line 58) and the separate 2004–05 registers (386,
  395) have no exact manifest text here. The [subsequent PDF check](county-coverage.md) identified all eight as publication indexes.
- Line 432, 25FS 2001:60, actually lists repealed species-protection decisions.
  Other hits include road inventories, cross-publications and references to
  other applicable rules. The “still applies” clause on LST19 line 58 concerns
  earlier violations under a Stockholm rule.

## Preliminary citation screen

Selected substantive county-board texts by hand. Excluded recognizable obsolete
bases, one-off orders, notices without the rules, municipal publications,
nature protection, road compilations and separate local road traffic rules.
Recurring seasonal restrictions and terrain rules remain eligible. The water
run is separate. All are provisional base texts without consolidation. Three
water texts use OCR, 05FS 2015:8 and 2015:10 and 18FS 2007:72.

| County | Ordinary texts | Citations | Candidates | Water texts | Citations | Candidates |
|---|---:|---:|---:|---:|---:|---:|
| 05 | 13 | 15 | 0 | 7 | 54 | 2 |
| 09 | 1 | 5 | 1 | 0 | 0 | 0 |
| 18 | 6 | 6 | 0 | 6 | 98 | 5 |
| 19 | 2 | 5 | 2 | 7 | 57 | 6 |
| 20 | 19 | 21 | 0 | 2 | 24 | 2 |
| 23 | 4 | 9 | 1 | 7 | 164 | 4 |
| 25 | 4 | 17 | 0 | 5 | 34 | 0 |
| **Total** | **49** | **78** | **4** | **34** | **431** | **19** |

Of 509 citations, the scanner tagged 431 live and 78 historical. These labels
describe sentence context only. After deduplication, 27 occurrences yielded
23 candidates in 19 designations, 17 `actInactive` and six `unknown`.
Compare the following with the print before drawing conclusions.

- **Repeated number discrepancies.** 18FS 2024:13 § 11, 18FS 2025:2 § 4 and
  19FS 2020:3 § 13 each give 2013:215 twice for the title indexed as 2013:251.
  The wastewater definitions in 23FS 2024:3, 4 and 8 give SFS 1198:899 for
  the title indexed as 1998:899. Check the page breaks in the first two.
- **Ordinary rules.** Visby and Åre Östersund airport rules both cite
  1996:67 in § 11. The local laws table gives 1 June 2026 as the repeal date,
  after both stated starts. The golf-cart exemption in 19FS 2015:2 says
  “Undantaget gäller tillsvidare” and directs compliance with 1972:595 and
  1972:594. Check successor and transition provisions for all three acts.
- **Water supervision.** 18FS 2005:44 and 2007:72, 20FS 2025:16 and 2026:11,
  and 23FS 2009:10 cite 1998:900 in supervision text. The 05 OCR pair instead
  recounts a delegation dated 17 June 2011. See the shared evidence for
  1998:900 in `data/pending/evidence_batch8.md`. The two Dalarna rules delay
  some existing-activity duties until 7 January and 2 July 2027 respectively.
  Dådran has a damaged first header (2025:1616), but the input link and
  repeated headers agree on 2025:16.
- **Other water hits.** Check the definitions citing 1982:821 in 18FS 2005:44
  and 2011:927 in 19FS 2020:3, the headings citing 2006:1010 and 2004:519
  in 19FS 2015:6, and the two uses of 1985:426 in 19FS 2015:8 including
  the possible redirect under 3 § 1998:811. The 1983:291 hit in 19FS 2015:9
  describes the basis for a 1993 decision. Set that historical hit aside.

## Selected status evidence

Line numbers below refer to the county's filtered links. All dates and
relationships describe the archived text, subject to print and later changes.

- **05.** Line 71, 2026:17, specifies 1 July 2026 and ends 2006:15 (line 103).
  Line 65, 2025:4, gives 30 April 2026 in the body despite missing lagar
  commencement metadata. Lines 57 and 69 state end dates of 31 January and
  31 August 2027 for 2024:9 and 2025:5 respectively. The latter repeals
  2023:28. Line 167, 2021:18, repeals 2012:20. Line 51, 2023:27, repeals
  2010:20 and line 50 is only its announcement. Line 172 is grouped under
  2024:7 with a nature reserve, but its body says **2024:17**, expressly
  repealed by 2024:31 (line 164). Line 84 says 2026:12 in the filename and
  2025:12 inside, with temporary windows on 25 July 2026. Line 60, 2026:25,
  ends the 2026:18 fire ban on 8 September 2026.
- **05 water.** Line 92, 2018:3, records annulment of the 27 January 2017
  Stångån decision, matching 2017:10 by Dnr 513-1283-13. Use 2018:17 as the
  later lead. Line 91, 2018:4, removes part of the Vättern area, so 2014:17
  alone cannot establish the boundary. Line 163, 2026:6, states immediate
  application of the 7 kap. 22 § rules from 12 January 2026 with a one-year
  transition for specified existing activities. Lines 32, 72, 34 and 41 are
  repeals concerning Sörby, Rystad, Kisa and part of the Nykil judgment.
- **09.** Line 22, 2026:2, replaces 2006:13. Its commencement on 25 March
  2026 precedes the printed issue date in the transcript by one day. Line 14
  contains only a notice about Norsholmen with maps held by the board.
- **18.** Line 1144, 2025:18, states 26 January 2026 for Svartån. Line 63,
  2018:1, ends only the specified parts of 1989:14. Line 20, 2023:5, ended
  on 18 June 2023. Use line 67 for Örebro's own Vättern text.
- **19.** Line 89, 2021:10, took effect on its terms on 22 December 2021,
  replacing 2016:10. Line 124, 2023:10, also names 2018:4, 2019:2 and
  correction 2019:3 as repealed. Line 59, grouped under the base, is actually
  **2024:10**, another amendment effective 22 August 2024. Reconstruct the
  annexes, including line 46, before scanning. LST05 line 12 corroborates
  the 2021 switch. A notice of the old rule survives on the Södermanland list
  (`work/_batch8/04FS-forteckning.txt`, lines 2045–56). Lines 6 and 8 show
  why an open-ended clause alone fails. The later text ends the restriction
  on 20 March 2015.
- **20.** Line 21, 2023:7, ends 1992:25. The 2022:3–18 marine rules
  (lines 28–43) include replacements for 2019:18, 2003:46 and 2020:12 and
  point-by-point repeals affecting 2006:43. Avoid assuming a whole repeal
  from an individual clause. Line 3 concerns Boda, distinct from Bäsna.
- **23.** Line 2, 2026:5, replaces 2005:255 on 15 May 2026. Line 23,
  2023:1, names 19 predecessors in items a–s including 2020:24. Line 34,
  2020:12, requires signage and a minimum publication interval. Commencement
  remains conditional. Lines 16, 15 and 12 identify older water decisions
  MVD Ans 16/1960, Nr 70:1963 and MVD A 4/70 respectively. Check the scope
  of each partial repeal.
- **25.** Line 1, 2026:5, has recurring 5 May–10 June windows in 2026–28.
  Line 2, 2026:6, replaces 2021:3 on 1 May 2026. Line 32, 2022:2, replaces
  2018:29 with a pending-case exception. **Hold lines 3 and 7.** Kusön
  2026:9 starts 19 April 2026 but says it ends 18 April 2026. Arvidsjaur
  2026:29 starts 11 November without a year, gives a print date of 11 November
  2026 and says it ends 10 November 2026. Check the decisions and corrections
  before assigning status to these or predecessors 2010:95 and 1980:36.

## Reproduce offline

Run `python3 -IB tools/county_archive_screen.py` from the project root.
The script verifies the batch 10 manifest against lagar commit
`17d82d3970bc663e48b2e35194083271e3ac1485`, reads the pinned Git blobs
with transport and lazy fetch disabled, and checks PDF sizes and SHA-256 in
`incoming` and `work` excluding Git, lagar and separate `county-*` directories.
New caches may change PDF matches. It checks print links and multi-file
headings against the manifest. The curated CSV is an input. The script verifies
each URL, line, designation, short extract and scan group against local data.

Only `work/county-archive-screen/` receives output. See `summary.csv` and
`links.csv` for reconciliation and `inventory.csv` for all 5,402 files, including
openings and numbers mentioned. `register-signals.csv` and `status-signals.csv`
contain search contexts, including false positives, not status assignments.
Use `txt/<county>-<input-line>.txt` for exact-link bodies. In `ordinary/` and
`water/`, see `docs.csv`, `citations.csv` and `candidates.csv`. The runs use
`tools/scan.py`, `tools/candidates.py`, `build/sfs_index.json` (2026-10-28),
`~/src/sweden-law/laws.csv` and `~/src/lean-swedish-law/results/redirects.csv`.
Two consecutive runs matched byte for byte across 2,774 text files and
11 CSVs. The 24 lead URLs were also checked directly against the original
input lines and manifest.

To compare repeats, run this from the project root after the first run.

```sh
(cd work/county-archive-screen && sha256sum *.csv ordinary/*.csv water/*.csv txt/*.txt > checksums.sha256)
python3 -IB tools/county_archive_screen.py
(cd work/county-archive-screen && sha256sum --quiet -c checksums.sha256)
```
