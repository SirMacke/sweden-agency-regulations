# SKOLFS recheck

- The Gällande filter in `incoming/SKOLFS/register-search.csv` establishes that all 11 base regulations are in force. There are 19 unverified candidate rows across those bases in `data/verified/SKOLFS.csv`, not 11 candidate rows.
- lagar `17d82d3` (see `COVERAGE.md`, SKOLFS) contains these 11 texts as issued, and its manifest lists the base and latest consolidated PDF URLs, not consolidated text. None of the 50 listed amendments is present as a corpus file or numbered manifest entry.
- **0 live (print check only), 0 superseded established; all 19 remain unresolved as to current wording.** This does not imply that the citations are all stale or all corrected. No amendment texts were read. The 50 missing texts, grouped by base, follow; `recheck.csv` records the same evidence for each cited provision.

| Base | Missing amendment texts (SKOLFS) |
|---|---|
| SKOLFS 2010:29 | 2011:191, 2015:9, 2024:660 |
| SKOLFS 2010:30 | 2010:259, 2011:192 |
| SKOLFS 2010:31 | 2011:193, 2025:439 |
| SKOLFS 2010:32 | 2011:194, 2019:21 |
| SKOLFS 2010:33 | 2010:260, 2011:195, 2012:93 |
| SKOLFS 2011:155 | 2012:25, 2013:153, 2014:54, 2014:106 |
| SKOLFS 2011:157 | 2012:5, 2015:48, 2019:8, 2020:57, 2022:17, 2023:118, 2024:614, 2025:9, 2025:433 |
| SKOLFS 2012:8 | 2012:88, 2013:150, 2014:22, 2016:52, 2018:7, 2020:58, 2020:169, 2021:30, 2021:67, 2022:18, 2023:119, 2024:682, 2025:31 |
| SKOLFS 2013:137 | 2015:50, 2023:128 |
| SKOLFS 2013:151 | 2016:56, 2020:171, 2021:32, 2023:122, 2024:684 |
| SKOLFS 2016:66 | 2017:3, 2018:31, 2019:17, 2020:219, 2026:61 |

Next browser run: use `docs/collections/skolfs-urls.csv` (base URLs documented in lagar's manifest; no independent PDF response from the browser run). Confirm the guessed amendment URL scheme in the official register before downloading. If it fails, use the printed controls in the listing. The manifest's SENASTE_LYDELSE URLs may help establish current wording, but do not replace the printed base/amendment that gave each provision its current wording. See `incoming/SKOLFS/NOTES.md`. No site contacted or source findings changed.
