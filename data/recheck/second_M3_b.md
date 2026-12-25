# Second reader, slice M3, reader b (25 December 2026)

40 of 40 rows judged: **33 right, 2 fix, 5 wrong, 0 doubt.** No unjudged rows.

Every quote stands on the stated page (PDF page count). All 18 PDFs match the given sha256. Härjedalen's market rules
had no `local_file`; the copy used is `work/dec25/H3/raw/harjedalen-torg.pdf`, with the same sha256.

## Not `right`

- **H3:M10-19, -20, -21, -22 (Dorotea, avfall): wrong, not_current.** KF 7 December 2026 § 116 adopted new
  "Föreskrifter om avfallshantering för Dorotea kommun". They apply after the decision, and the earlier ones "upphör att
  gälla samma dag". Source: <https://www.dorotea.se/media/ciblk3nd/kf-protokoll-261207.pdf>, p. 42 (sha256 `adc1a8c4…39d`).
  The website still shows the 2018 text. Any other row on Dorotea's waste rules has the same problem.
- **H3:M10-239 (Östersund, 2020:601): wrong.** SFS 2020:601 is the amending act that gave 15 kap. 5 § miljöbalken the
  wording quoted. An odd way to cite, but not a wrong number.
- **H3:M10-245 and -247 (Storuman, 74-75 §§ of 2020:614): fix.** One misprint entry, not two repealed sections. The
  ordinance has chapters and never had these numbers. They come from 2011:927.

## `right`, but only as misprints

- 1999:808 for 1998:808: M9-29 (Kramfors), M10-58 (Norsjö), M10-74 (Robertsfors), M10-85 (Storuman).
- 1998:880 for 1998:808: M10-55 (Norsjö).
- 2022:614 for 2020:614: M10-51 (Nordmaling).

## `right`, with a note

- M10-63 and M10-240 (Överkalix) are the same sentence (74 and 75 §§). Count the act once.
- M10-241 (Luleå): no 4 kap. 8 § is in force today, but a new one with other content starts on 1 January 2028.
- M10-57 (Norsjö): the quote starts in the middle of "rester". Trim it.
- Kramfors prints "träder i kraft den 2026-xx-xx" in the text. The minutes show adoption on 22 June 2026, § 41.

## Law

- 3:4 a, 3:11 a, 3:1 d and old 4:8 of 2020:614: ended by 2025:820 on 1 October 2025. No reference clause.
- 2014:1075: repealed by 2022:1276 p. 2. Only permits under 46 § are saved.
- 2011:927: repealed by 2020:614 p. 2. No reference clause.
- 1990:1183: 2012:232 (print) contains only the repeal. 1971:807: 2006:813 (print, p. 12), no transitional clause.
  1971:511: 2006:804 p. 1-7, no reference clause.
- 1987:10: 2010:900, transitional provisions read as they stand today. No reference clause.

No open legal question decides a row here.

## Gaps

- **A website listing does not prove that a text is current; Dorotea shows that.** For every other row the municipality's
  page linked the same file today. I read late-2026 council papers only for Överkalix (27 Apr, 15 June, 26 Oct, 7 and
  17 Dec), Härjedalen (29 Oct, 16 Dec), Storuman (all four meetings listed for 2026), Norsjö (whole year) and
  Härnösand (agendas 23 Nov, 14 Dec). None has new waste rules.
  **Not checked that way:** Bräcke, Krokom, Robertsfors, Luleå, Boden, Örnsköldsvik, Kramfors, Nordmaling, Sorsele,
  Östersund. The first four matter most, because their texts are from 2023-2024.
- The Överkalix and Luleå PDFs have no text on the cited pages. I read page images made earlier in this project from the
  saved PDFs, and did not render them again.
- The prints of 2006:1273, 2005:221 and 1999:808 could not be fetched (rkrattsdb.gov.se timed out). No `right` verdict
  depends on them.
- The transitional provisions of 2022:1276, 2010:900 and 2006:804 were read in consolidated text, not in the prints.
- PDF reading ran as single short commands, one file at a time, because the shared `heavy` queue did not start my job.
