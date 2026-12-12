# First review · 07FS, 11FS and 12FS · 2026-12-12

**No new confirmed, legacy or wrong-number findings proposed.** All 42 scanner
rows were `ok`. Neither county has a candidate requiring a row in `verified.csv`.
The checks below also cover missed or partly parsed references. A title discrepancy
in 12FS 2017:23 merits independent review as wording only. No new print-check IDs
or published verdicts were assigned.

Use the [07FS](../../incoming/LST07/pdfs.csv) and [11FS/12FS](../../incoming/LST12/pdfs.csv)
manifests for the official URLs and hashes. Page references count from the first PDF
page of **each issue**, including amendments. For a local copy, replace the space
and colon in its designation with hyphens under `work/county-recovery/raw/`.
See [scope and reproduction](../../docs/collections/county-followup-07-12.md).

## Kronoberg · three historical invocations of the repealed ordinance

| Print, physical p. 1 | Opening words checked | First verdict |
|---|---|---|
| [07FS 1977:80](../../incoming/LST07/txt/07FS-1977-80.txt), 30 June | 2 § terrängkörningslagen (1975:1313) and 57 § tredje stycket terrängtrafikkungörelsen (1972:594, ändrad 1975:1315) | Historical authority. The additional reference to the prohibition in terrängkörningslagen concerns an existing act. |
| [07FS 1977:136](../../incoming/LST07/txt/07FS-1977-136.txt), 13 October | Same law and ordinance, 57 § tredje stycket **and 69 §** of the ordinance | Historical authority. The operating conditions concern time and sound levels. |
| [07FS 1978:119](../../incoming/LST07/txt/07FS-1978-119.txt), 14 September | 2 § terrängkörningslagen and 57 § tredje stycket terrängtrafikkungörelsen, both unnumbered | Historical authority for the Ljungby exception. No SFS numbers supplied by the print. |

All three use “Med stöd av” to introduce the original grant. No later condition
directs the reader to comply with the old ordinance. No listed amendments.
The scanner sees only the two numbered 1975:1313 references. As a control, I split
`(1972:594, ändrad 1975:1315)` into `(1972:594) (ändrad 1975:1315)` in temporary
copies and reran both tools. The resulting two `actInactive` candidates
(1977:80 § 57 and 1977:136 § 69) are both **historical**. The second hit
misses the coordinated § 57. Keep the printed grouping and exclude these control
rows from the 42 citations.

The local `sweden-law/data/amendments.csv` links 1975:1315 to 1972:594,
including an amendment of § 57. It supplies amendment history, not another
operating requirement. `1975/1313/2.md` and the index show § 2 in force.
`2002/574/overgang.md`, points 1–3, repeals 1972:594 from 2003-05-01
and preserves older rules for pending matters. No general redirect appears there.
Separately, `1978/594/overgang.md` under 1997:713 requires re-examination
of covered exceptions before 1998-11-01, with lapse if omitted. The supplied
files do not establish whether these exceptions were re-examined. Leave their
present validity open.

## Skåne · title, identity and current wording

- **[12FS 2017:23](../../incoming/LST12/txt/12FS-2017-23.txt), p. 1, 1 §.**
  Print reads “3 § lag (2004:487) om fartygsskydd”. The catalogue title is
  *Lag (2004:487) om sjöfartsskydd*. Section 3 in `2004/487/3.md` covers the
  specified Polismyndigheten decision on a security level. The number and
  section are correct. Preserve the printed title for review. No alternative
  SFS target, no listed amendment, effective 2018-01-01.
- **[11FS 1989:37](../../incoming/LST12/txt/11FS-1989-37.txt), p. 1.**
  This is a continuation notice for several older decisions. The list's Hallands
  Väderö label is absent from the print. It refers to a government ordinance of
  24 March 1988 and its annex reproduced as county issue 1988:24. Do not assign
  SFS 1988:24 or infer the incorporated text. **11FS 1990:28**, p. 1, adds a
  rowing escort exception to point 1 of a Helge å decision dated 18 April 1989
  at Åhus. The print neither names 1989:37 nor establishes a change at Hallands
  Väderö. Treat the pair as listed together. No verified consolidation.
- **[12FS 1989:55](../../incoming/LST12/txt/12FS-1989-55.txt), pp. 1–8.**
  The base concerns all Malmöhus. Read **2011:39**, pp. 1–2, for the Vellinge
  sections from 2011-10-15 and **2018:7**, pp. 1–2, for Landskrona from
  2018-06-01. The latter includes Lundåkrahamnen. Neither change introduces
  an inactive target. No conclusion on the survival of every older local limit.
- **[12FS 2004:202](../../incoming/LST12/txt/12FS-2004-202.txt), p. 1.**
  **2008:166**, p. 1, replaces the Bälingesjön rule from 2009-02-02 with
  an electric motor exception and a water-care exception. Both opening
  references to 1986:300 scan under the base. Use the later operative text.
- **12FS 1994:10 and 1995:54**, p. 1 each. The latter ends point 2 of the
  30 March 1994 decision when the new ban takes effect (1 August 1995 and
  marking required). Retain both listed designations and avoid treating the old
  point as independently current. Actual marking was not established.
- **12FS 2006:376**, p. 1. The diving ban runs 2006-11-15 through 2007-02-28.
  The previously checked 12FS 2024:19, p. 1, 1 §, likewise ends its restriction
  on 2025-02-01. Both remain entries in the list count. In 12FS 1986:28,
  p. 1 C, the Finnhult exception alone has an express 1986-12-31 end date.
- **Issue labels**, p. 1 each. 12FS 1990:25 prints “Ekholmssjön” twice where
  the list has “Eksholmssjön”. 11FS 1995:44 locates the Enö–Bjärnö strait
  in Kristianstads kommun. The list also names Bromölla. 11FS 1991:10
  covers both Rinkaby and Ravlunda despite the damaged PDF text layer.
  12FS 1986:28 actually prints “sjögtrafikreglering”. Check the series and
  number against the page before relying on a filename or locality.

## Skåne · manual SFS cross-check

38 scanner rows cite sjötrafikförordningen (1986:300). The scanner often misses
the chapter in “2 kap 2 §” and retains only one of several sections. The local
index and `1986/300/kap-2/{2,2a,6}.md` show all three provisions in force.
Check the standard 2 kap. 2 § openings as well as these exceptions on p. 1.

- Unnumbered 2 kap. 2 § in 11FS 1987:12, 1989:37, 1991:9, 1991:10, 1992:19,
  1993:12 and 12FS 1995:54. The 1990:28 addition has no separate SFS citation.
- 2 kap. 2 and 6 §§ in 12FS 1998:48. 2 and 2 a §§ in 2011:39, 2018:7
  (unnumbered) and 2022:19. Section 2 a in 2014:8 (first paragraph, point 3)
  and 2017:23. The FS numbers in revision and repeal clauses are county issues.
- **12FS 1986:28**, final sentence after C, also names 5 kap. 1 § without
  repeating the SFS number. This is an operative penalty reference.
  `1986/300/kap-5/1.md`, first paragraph point 3, covers rules issued under
  2 kap. 2 §. No missing or repealed target.
- The two other scanner rows concern 12FS 2007:64, opening authority in
  `1993/1053/3.md` for water scooter areas, and 2017:23 above. Both § 3
  targets are in force in the SFS snapshot.
