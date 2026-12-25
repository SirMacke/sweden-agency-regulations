# Second reading, slice C6, reader b

25 December 2026. 88 of 88 rows have a verdict, in `second_C6_b.csv`, in the order of `second_C6.csv`.

| verdict | rows |
|---|---|
| right | 78 |
| fix | 10 (8 misprints of the number, 2 quote corrections) |
| wrong | 0 |
| doubt | 0 |

Confidence is high for 86 rows and medium for 2 (037 and 154). The quote stands as printed in 86 rows, not in 2 (080 and 082).

## Rows that are not `right`

Publish as misprints, not as outdated law (`issue` = `class`):

- G5-038, 23FS 2024:3 p. 8-9: prints "SFS 1198:899"; 1998:899 is meant and is in force.
- G5-039, 23FS 2024:4 p. 8-9: the same misprint.
- G5-040, 23FS 2024:8 p. 7: the same misprint.
- G5-041, 23FS 2017:7 p. 2 (§ 6) and p. 3 (§ 13): prints "miljöbalken (1988:808)"; miljöbalken is 1998:808, printed correctly on p. 1 and 4.
- G5-042, 25FS 2025:11 p. 5, letter e: prints "terrängkörningslagen (1975:131)"; the act is 1975:1313, in force.
- G5-043, 25FS 2025:12 p. 5, letter e: the same misprint.
- G5-044, 25FS 2025:14 p. 5, letter e: the same misprint.
- G5-045, 25FS 2025:15 p. 5, letter e: the same misprint.

The finding stands, but the quote must be corrected (`issue` = `print`, `quote_ok` = no):

- G5-080, 23FS 1981:41 p. 2, § 5: a comma is printed after the number, "miljöskyddsförordningen (1981:574), föreligger."
- G5-082, 23FS 1982:39 p. 2, § 5: a space is printed in the number, "(SFS 1981: 574)".

## `right` with medium confidence

- G5-037, 25FS 2026:9: p. 11 prints "Föreskrifterna upphör att gälla den 18 april 2026", the day before the act enters into force. I read it as a slip: the act replaces 25FS 2010:95, and Naturvårdsregistret shows the area as Gällande.
- G5-154, Norrbottens läns allmänna kungörelser 1970:140: currency rests on Naturvårdsregistret and on p. 4 ("gälla intill dess annorlunda förordnas"). I found no county list that confirms it.

## Open legal questions

- G5-037: is the printed end date an error without effect, or did the act lapse before it began? Only the county can settle it. If the project wants no such risk, hold this row back.
- 1961:568: 1988:1145 p. 3 redirects only references "i en annan förordning". I read this as not covering county decisions, so the rows citing 1961:568 stand.

## Gaps

- 13 rows are marked `law_opened` = `partly`: 016, 019, 022, 025, 058, 059, 060, 064, 065, 066, 068, 069, 070. The repeal clauses in 2006:311 (repeals 1982:923), 1998:941 (1985:835) and 1998:947 (1985:836) were not read in print. rkrattsdb.gov.se timed out twice for 2006:311 and 1998:941. The repeals rest on the law register and Riksdagen's record, so a transitional clause on references could have been missed.
- Jämtland: currency was checked in Naturvårdsregistret, in the county list of 31 December 2018 and by the titles on the county's page today. Not every later county act was opened.
- Expiry clauses: the closing pages of the 27 scanned decisions were read as images and the other 28 documents were searched as text. The only end date found is the one in G5-037.

## Noted in passing

- 23FS 1997:23 and 1997:24 are headed 1996:23 and 1996:24 on p. 3, and 23FS 2004:19 is headed "2204:19" on p. 1.
- 23FS 1981:27 leaves the decision date blank.
- Kuttainen has a 2015 date in the register, but the print is dated 26 June 2017.
- The quotes in G5-014 and G5-023 run over two pages.

All 55 documents match the given sha256.
