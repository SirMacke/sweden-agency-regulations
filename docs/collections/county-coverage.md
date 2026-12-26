# County coverage on 12 December 2026

The [25 December supplement](../../data/recheck/README.md) includes selected texts from all seven previously grey counties. The figures below describe the earlier audit.

**14 of 21 county boards have a dated or identifiable list in the audit.** Of
1,343 selected entries on those lists we have read 1,145, up from 903. The
remaining 198 are gaps in that selection. Another seven counties have no
established denominator. The 200 per grey county used to size the graphic is
a placeholder. It does not enter any coverage calculation.

The site now marks the size of each county collection as an estimate.
For the 14 with lists, the area uses the selected list count. The entry
under *Alla samlingar* gives the number actually read and the list date.

“Read” counts a base text once even when several amendments were scanned.
Some lists use designations that may overlap. Some texts are OCR, some
amendments are missing and some items had already expired. A full row means
every selected base was read. It says nothing about unlisted material or the
absence of errors. The list dates vary by several years, so there is no
nationwide percentage of current regulations covered.

| County | List date | Read / selected | Missing | Limits and evidence |
|---|---|---:|---:|---|
| 01 Stockholm | 2024-12-31 | 221 / 226 | 5 | [189 added](county-followup-01.md). Only 01FS designations. Older series and difficult rows omitted. |
| 03 Uppsala | Posted 2025-02-06 | 50 / 55 | 5 | Undated. [Four added](../../data/pending/evidence_county_03_08.md), including two bulletins read by OCR. One place name conflicts with the print. |
| 04 Södermanland | 2025-12-31 | 50 / 53 | 3 | [176 nature decisions excluded](counties-batch8-coverage.md), two amendments missing. |
| 05 Östergötland | Unknown | — | — | No current list located. |
| 06 Jönköping | 2019-12-31 | 51 / 79 | 28 | [Outdated list](counties-batch8-coverage.md). No current findings published. |
| 07 Kronoberg | 2025-12-31 | 15 / 15 | 0 | [Three added](county-followup-07-12.md). |
| 08 Kalmar | 2025-12-31 | 61 / 147 | 86 | Two added. [Older issues still missing](../../incoming/LST08/unresolved.csv). |
| 09 Gotland | Unknown | — | — | No current list located. |
| 10 Blekinge | 2025-12-31 | 13 / 13 | 0 | [One nature decision excluded](counties-batch9-coverage.md). Some rules apply to 2025 only. |
| 12 Skåne | 2025-12-31 | 59 / 59 | 0 | [44 added](county-followup-07-12.md), including predecessor issues. At least two restrictions had already expired. |
| 13 Halland | 2020-12-31 | 68 / 101 | 33 | [Outdated list](counties-batch15-coverage.md), possible overlap between designations. No current findings published. |
| 14 Västra Götaland | 2025-12-31 | 239 / 239 | 0 | [Later repeals removed](counties-platform.md). One amendment missing. |
| 17 Värmland | 2026-01-01 | 47 / 75 | 28 | [Two later repeals removed](counties-batch15-coverage.md), six amendments missing. |
| 18 Örebro | Unknown | — | — | No current list located. |
| 19 Västmanland | Unknown | — | — | No current list located. |
| 20 Dalarna | Unknown | — | — | No current list located. |
| 21 Gävleborg | 2026-01-01 | 86 / 91 | 5 | [One recovered amendment](counties-batch16-coverage.md) still to incorporate. |
| 22 Västernorrland | 2024-12-31 | 147 / 151 | 4 | [Five incomplete amendment histories](counties-batch15-coverage.md). |
| 23 Jämtland | Unknown | — | — | No current list located. |
| 24 Västerbotten | 2025-12-31 | 38 / 39 | 1 | [Three amendment texts missing](counties-batch16-coverage.md). |
| 25 Norrbotten | Unknown | — | — | The [annual files](norrbotten-annual.csv) identify publications. |

## What changed

The county websites' public year folders supplied older texts that the first
pass could not locate. For Uppsala we also matched documents held by
Naturvårdsverket to the county's own list. [Independent review](../../data/pending/review_county_03_07_08_12.md)
accepted 53 additions across four counties with 43 new scanner citations.
One was flagged and describes authority for a decision in 1989. No new
finding was published. Older date-and-number citations still need manual work.

[Stockholm](county-followup-01.md) added another 189 entries, 368 scanner
citations and 70 candidates. After review, 23 live references and 2 misprints
were added to the published records. The five unresolved entries and
incomplete evidence about some later changes limit these results.

For the other seven counties the [archive search](county-archive-screen.md)
covered 5,319 designations. Of those, 14 had no readable text. Reading 83
selected texts yielded 23 preliminary candidates. These are outside the
published totals. [Direct print checks](county-archive-prints.md) verified
24 official PDFs, including nine apparent number discrepancies in six texts.
Each still needs evidence of the applicable wording and status.
Municipal rules republished in a county series stay separate.

We also checked the eight unresolved [Norrbotten files](norrbotten-annual.csv)
from the archive search against official PDFs. The six for 2014–17 and
2020–21 begin with a *nummerliggare* for one year. The 2004–05 registers
explicitly list rules *issued* that year. A search of the text layers found
no cross-year inventory of rules still in force. Sparse pages are recorded
in the manifest. No assumption was made about their contents.

## Reproduce the additional scans

Use the pinned index and local repositories described in [REPRODUCE.md](../../REPRODUCE.md).
The following commands use the saved text without accessing the network.

```sh
.venv/bin/python -I tools/import_county_followup.py 01 03 08
.venv/bin/python -I tools/import_county_07_12.py
python3 -I tools/check_county_followup.py 01 03 07 08 12
```

With the local lists and original PDFs, add `--sources` to the last command
to check every listed amendment, URL, byte size and SHA-256. The incoming
text directories supply paths relative to each new document manifest.
Archive rows with a version note starting “County follow-up” are the increment.
Keep earlier data when replaying. The old work directories alone omit it.

For fresh source research, [county_folders.py](../../tools/browser_fetch/county_folders.py)
uses visible year controls. [recover_county.py](../../tools/browser_fetch/recover_county.py)
matches unique observed links to unresolved entries in local lists, with
`--download` for direct requests. For Uppsala, the separate official
document URLs are also recorded in the manifest. [check_norrbotten.py](../../tools/browser_fetch/check_norrbotten.py)
checks the eight publication registers. Preserve the retrieval cache separately.
A changed website or fresh OCR run can yield different inputs and requires review.
