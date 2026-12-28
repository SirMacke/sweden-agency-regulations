# December 25 agency and county recheck

[agency-additions.csv](agency-additions.csv) is the publication input for the agency and county part of D2.
Its 324 rows are tied by `review_id` to the [frozen review](https://github.com/SirMacke/sweden-agency-regulations/tree/93f8b1f7ac9d6d62b461cf11eaf3ebe1d467db63/data/recheck)
(`settled.csv`, both readings of C1–C6 and L1, and the G2–G6 sources). Each row gives the selected
printed passage, physical PDF page, URL and SHA-256. Where the source gave standard wording, an excerpt
from the actual page took its place. The review counts the citation once even if the same wording recurs
within that decision. Separately numbered annexes can be distinct citations.

The selection has 297 findings involving repealed acts and 27 misprints. Eleven previously unresolved
verification entries are updated in place. Three existing positive print checks are reused. The joint
Västmanland and Kopparberg decision on Saxen is counted once under 19FS. Two decisions printed in 05FS
are attributed to Kinda kommun. Several entries concern lists, definitions or explanatory material.
The findings concern the references themselves. They do not establish that the underlying rules are invalid.

## What the proof checks

The proof checks literal text and the inactive status of the identified act in the pinned catalogue.
Of the 297 passages, 177 print the canonical number, 82 use the older year and number format, one
has a space after the colon and 37 use the title without the number. The generator takes the literal
token from the quote. The reviewed link between the two distinct titles and SFS 1961:568 or 1975:69
is an editorial identification. Lean does not infer a statute's identity from its title. G5-131 uses the
unambiguous title in 13 §. Its 2 § has the misprinted number 588.

Four of the initial 301 were left out. G3-64 names an amending instrument, G4-045 uses a title shared
by two ordinances, and L-12 prints 508 where 568 would be needed. L-1 concerns NFS 2020:7 and
3 kap. 15 § avfallsförordningen. The pinned evidence records the section as in force, although the
replacement wording starts on 1 January 2028. The importer does not override the catalogue.

## Coverage

The published coverage increment is a lower bound. It counts only distinct additional designations
with a reviewed citation or misprint that were absent from the existing collection manifests.
Those designations add 195 to the prior 3,525. Of them, 152 are in the seven previously uncounted
counties, 40 in other county collections and three in NFS. The supplementary manifests point to
printed sources and have no machine text file. Only reviewed citation rows enter the citation tables.
The larger search examined additional material that does not enter those counts.

| County | Rows read or screened | Distinct file hashes | Designations added |
|---|---:|---:|---:|
| Östergötland | 70 | 70 | 16 |
| Gotland | 13 | 13 | 8 |
| Örebro | 75 | 75 | 24 |
| Västmanland | 25 | 25 | 10 |
| Dalarna | 94 | 94 | 40 |
| Jämtland | 95 | 94 | 43 |
| Norrbotten | 77 | 56 | 11 |

These are the rows marked `read` or `checked` (including their qualified variants) in G4 and G5
coverage. They include selected decisions, annexes and amendments as well as base regulations.
Some scans cover only the relevant passages. Files can recur across rows. The number in force
for each county remains unknown. Evidence includes Naturvårdsregistret, the county archives,
Örebro's water protection page and Jämtland's list as at 31 December 2018. A later change may be
missing from the archive or refer to the area without giving the decision number.

## Latest county issues

On 26 December we screened all 21 [county publication listings](county-update.csv), including their
2026 folders, for recent uploads and linked notices. We read the text layers of 23 PDFs dated or updated
from 9 December onward. The two matches to the additional designations concern 23FS 2024:3 and 2024:4.
The amendment in 23FS 2026:18 changes section 7. Both printed number errors are in the definitions.
The annual Stockholm list describes the position at the end of 2025. Missing uploads, older file dates and
area-only descriptions can conceal a newer decision.

## Replay

Run the import once on the D1 data at `c718068`, using the new tools and the selection file above.
It refuses to reapply an import. To omit a row after checking newer decisions, pass the same
`--exclude G4:G4-053` style of flag to both commands. The publication IDs remain stable across exclusions.

```sh
python3 -I tools/import_agency_recheck.py /path/to/sweden-law/laws.csv build/sfs_index.json
python3 -I tools/test_agency_recheck.py
```

Then use [REPRODUCE.md](../../REPRODUCE.md) for proof generation and the exports.
On an already imported checkout only the second command is needed to check the joins.
