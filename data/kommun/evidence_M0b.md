# M0b — Göteborg and Arjeplog, offline first pass (2026-12-10)

Scope: four officially linked PDFs retrieved in the project browser on 10 December;
`incoming/kommun/{goteborg,arjeplog}/` holds the source URLs, retrieval notes, SHA256
of each original PDF and its page-separated `pdftotext -layout` extract. **The PDF
bytes and page images are not in this checkout**; no independent visual print check
is possible. The six print-check rows are therefore all unclear, not yes. Their page
numbers are physical PDF pages counted from the form feeds (not necessarily printed
page labels). Hashes are the browser's recorded original-PDF hashes, not revalidated
locally. No fetching was performed. The wording below is from the extracted text,
with whitespace normalized; it is not an independent transcription of rendered pages.

## Currency and date evidence

| Municipality | Text | Decision evidence | Commencement evidence |
|---|---|---|---|
| Göteborg | Waste | Cover and running footer: Kommunfullmäktige 2026-02-26; decision date 2026-02-26, no decision § given | p. 21, section 9: “Dessa föreskrifter träder i kraft 2025-MM-DD då föreskrifter för avfallshantering för Göteborg Stad 2022-01-01 upphör att gälla.” The date of the previous rules is not the new commencement. The actual date is unknown. |
| Göteborg | Order | Cover: 2024-12-12, § 543 (SLK 2023-00320); linked filename specifies post-Länsstyrelsen review | “Dessa föreskrifter träder i kraft den 1 januari 2025” (physical p. 13). |
| Arjeplog | Waste | Listing and appendix headings on pp. 10–11 identify the 2016 version, not an actual KF decision date. The cached official collection HTML labels it “Renhållningsföreskrifter Arjeplog 2016 med bilagor”. Actual decision date unknown. | p. 9: “Dessa föreskrifter träder i kraft den xxxx-xx-xx då den tidigare upplagan av renhållningsordningen för Arjeplog kommun upphör att gälla.” Actual date unknown. |
| Arjeplog | Order | Cover: established by KF 1994-06-20; version 2.1 revised KF 2023-02-27 § 5, Dnr Ks 2020/75 | “Tills vidare”; no explicit commencement date for revision 2.1 in supplied text. |

The browser metadata in the incoming NOTES/docs/pdfs files and original cached
Arjeplog listing supply no further decision or commencement date. Neither upload
path/timestamp nor retrieval date establishes commencement. As in M0's first pass,
current official linking is evidence of the version the municipality presents as
current; it is not proof of formal commencement. First-pass confirmed/live below
means a stale operative or definition/sorting reference in that linked text, with
unknown commencement explicitly retained. **Do not release these as confirmed
in-force findings without second review of currency and visual wording.** In
particular the placeholders warrant checking the KF minutes/official promulgation.

## Offline pipeline

Copied the incoming docs, PDF metadata and extracts into `work/kommun/<municipality>/`,
ran unchanged `tools/scan.py` against `build/sfs_index.json` (2026-10-28 snapshot),
then unchanged `tools/candidates.py` using `/home/t3/src/lean-swedish-law/results/redirects.csv`.
Used `tools/kommun_named.py`'s vocabulary and normalization against just these two
municipalities (not overwriting the pilot's named inventory) and audited each numeric
four-digit colon number occurrence against the status index, keeping page and context:
`work/kommun/<municipality>/{citations,candidates,named,numeric_audit}.csv`.

Göteborg: 46 scanner citations, 4 scanner keys, 35 named-only lexical occurrences,
35 numeric occurrences. Two unscanned non-SFS numbers: Boverkets byggregler
(2011:6) and SOSFS 2005:26; no additional numeric SFS key. The four occurrences of 2008:834
are catalogued in force; not candidates. Checked named-only paragraph references
including 4 kap. 8–9 §§ avfallsförordningen; both in force in the index. The named
pass is an inventory, not exhaustive parsing of all implied paragraphs.

Arjeplog: 17 scanner citations, 2 scanner keys, 15 named-only lexical occurrences,
10 numeric occurrences; only unscanned unknown number is NFS 2004:4 (not SFS).
No renhållningslagen or other named-only stale act identified in either municipality.
No three-digit SFS-year typo found. No extra candidate key from the numeric/named pass.

## Candidate adjudications (one row per standard scanner key)

Legal sources (all local, no web): `build/sfs_index.json`,
`/home/t3/src/sweden-law/laws.csv`, `/home/t3/src/sweden-law/data/amendments.csv`,
and act paths below relative to `/home/t3/src/sweden-law/`. Candidate IDs continue
from M0-27; joins preserve scanner chapter/paragraph whitespace. URL and recorded
hash for each key are in `candidates_M0b.csv`; page/quote and visual-check status are
also preserved there. No list-only items.

- **M0-28, Göteborg, avfall 2 § 1 e, p. 5.** “7 § förordningen (2018:1462) om producentansvar för förpackningar”. Definition of packaging. Repealed 2023-01-01, 2022:1274 points 1–2; read `2022/1274/overgang.md` (points 14–19 preserve specified other old provisions/decisions, no general substitution for this definition). First-pass confirmed/live.
- **M0-29, Göteborg, avfall 2 § 1 g, p. 5.** “1 kap. 5a§ avfallsförordning (2020:614)”. `2020/614/kap-1/5a.md` says repealed by 2026:678; amendment catalogue gives 2026-07-01. `1998/808/kap-15/5.md` point 26 now defines garden/park waste (2026:507). As in `opus_check_M0.md`, 3 § 1998:811 (`1998/811/3.md`) may redirect this reference to miljöbalken. **Held/unverified**, not confirmed, pending the 2026:507 question.
- **M0-30, Göteborg, avfall 2 § 9 a and b, p. 7.** “13 § förordningen (2014:1075) om producentansvar för elutrustning” occurs twice, in both definitions (one standard key). Repealed 2023-01-01 by 2022:1276; read `2022/1276/overgang.md` pts 1–3, which preserves a specified 46 § permit as a 56 § approval, not the old definitions. First-pass confirmed/live.
- **M0-31, Göteborg, avfall bilaga 1 tabell 2 and 3, pp. 34, 38.** “Enligt förordningen (2014:1075) om producentansvar för elutrustning.” Two sorting references, one number-only key. Same repeal and transition as M0-30. First-pass confirmed/live, substantive sorting instructions, not an information list.
- **M0-32, Arjeplog, avfall 1 §, p. 2 (printed provision page 1).** “Miljöbalken (1998:808) och avfallsförordningen (2011:927)”. Repealed 2020-08-01 by 2020:614; `2020/614/overgang.md` original points 1–7 do not redirect general references. Wholesale repeal by another ordinance is not a general miljöbalken redirect under 3 § 1998:811. First-pass confirmed/live.
- **M0-33, Arjeplog, ordning introduction, p. 3.** “idrottsarrangemang (5 kap.). Lag (2009:101).” The reproduced 1 kap. 1 § ordningslagen in `1993/1617/kap-1/1.md` has this exact amendment attribution; the amendment catalogue identifies 2009:101 as an amendment to 1993:1617, effective 2009-04-01. **Misread** by scanner, not a stale reference to a separate act.

No general redirect identified for M0-28/30/31/32; M0-29 remains the specific held
question. No legacy, typo, or list-only key. All six are text-layer matches, but
print yes/no/unclear = 0/0/6. Without the PDFs no PDFium rendering was attempted.
