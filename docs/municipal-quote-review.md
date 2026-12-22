# Municipal quote review

Of 574 confirmed site records, 38 lack their exact SFS string in the supplied quote. **12** have a literal number variant or unique named law. **9** recover a direct antecedent on the same page. **1** has a second explicit citation in the supplied text layer. **15** require a separate edition link. **1** has no defensible literal edition link. These are evidence judgments, independent of the existing legal verdicts.

The review joined site verdict IDs to `print_rows` with M0 quotes from `data/kommun/findings.csv`. The reviewer checked the SHA-256 of all 23 distinct available PDFs covering 37 rows, read the local page text and inspected difficult rendered pages, including the scan, number variants, abbreviation, disputed definition and three range passages. Pages below are physical PDF pages. Excerpts collapse whitespace. Title uniqueness is relative to the pinned `sweden-law/laws.csv` catalogue after removing the SFS parenthesis and accounting for Swedish definite forms.

## Literal number variants (5)

| Verdict | Page | Printed token | SFS |
|---|---:|---|---|
| M2-101 | 5 | `1990: 1183` | 1990:1183 |
| M2-102 | 5 | `1971 :511` | 1971:511 |
| M2-103 | 5 | `1971 :807` | 1971:807 |
| M2-105 | 2 | `1971.511` | 1971:511 |
| M2-106 | 4 | `1990:1 183` | 1990:1183 |

All five are visible as written. Boxholm specifically prints `livsmedelslagen (1971.511)`. Allow that punctuation case individually. Östhammar has a space within the serial and a broken word later in the extraction. The token is intact.

## Unique literal names (7)

| Verdict | Page | Exact excerpt | SFS |
|---|---:|---|---|
| M3-87 | 2 | `2 § lagen om tillfällig försäljning` | 1990:1183 |
| M7-213 | 2 | `lagen om tillfällig försäljning` | 1990:1183 |
| M7-214 | 5 | `lagen om tillfällig försäljning` | 1990:1183 |
| M4-76 | 7 | `18 § första stycket renhållningslagen` | 1979:596 |
| M4-77 | 7 | `1 § tredje stycket renhållningslagen` | 1979:596 |
| M4-78 | 7 | `24 § andra stycket renhållningslagen` | 1979:596 |
| M4-86 | 7 | `23 § renhållningslagen` | 1979:596 |

Kristinehamn M7-213 is a scan. The name is visible in § 12. Its stored quote skips the intervening first sentence after the heading. Use the name alone or the continuous excerpt `lagen om tillfällig försäljning medför straff enligt nämnda författningar.` The title of 1990:1235 is a different ordinance.

## Extend the same passage (9)

For Älvdalen M8-85, M8-86, M8-87 (p. 20) and Mora M8-173, M8-174, M8-175 (p. 14), the same table cell reads

> Textilavfall är, enligt 1 kap. 4 § avfallsförordningen (2020:614), avfall som består av kläder, hemtextil, inredningstextil, väskor eller accessoarer av textil. Textilavfall från hushåll och därmed jämförligt avfall från andra källor ska enligt 3 kap. 3 a–c §§ samma förordning sorteras ut och samlas in separat.

For Orsa M8-201, M8-202, M8-203 (p. 15), the wording includes an extra `i`

> Textilavfall är, enligt 1 kap. 4 § avfallsförordningen (2020:614), avfall som består av kläder, hemtextil, inredningstextil, väskor eller accessoarer av textil. Textilavfall från hushåll och därmed jämförligt avfall från andra källor ska enligt 3 kap. 3 a–c §§ i samma förordning sorteras ut och samlas in separat.

The second sentence refers back to the first in each print. Preserve the literal range. Sections 3a, 3b and 3c are its expansion in ID order. The number in the first sentence belongs directly to 1 kap. 4 §.

## Second occurrence in supplied text only (1)

B4-212 Trosa p. 11 prints in the supplied layer `Enligt bemyndigande i 3 kap 1e § Avfallsförordningen.` Page 3 has the stronger continuous excerpt `3 kap 1e § och 9 kap. 1-2 §§ avfallsförordningen (2020:614)`. Both occur in `work/kommun/B4/pages.csv` and `incoming/kommun/trosa/txt/avfall.txt`. Preserve the p. 11 attribution and identify p. 3 separately. The B4 manifest matches the recorded SHA, but no PDF bytes or rendered page are available for this review.

## Contextual identification of 2020:614 (15)

Avfallsförordning is also the title of 2001:1063 and 2011:927. A bare title cannot identify the edition. The left excerpt supports the provision. The right excerpt supports the edition separately, sometimes in another entry on the same page. The 15 remain outside the proof set. The two excerpts occur separately.

| Verdict | Provision page and exact text | Separate page and exact text |
|---|---|---|
| M5-76 | 10 `3 kap. 4 a § Avfallsförordningen` | 2 `9 kap. 1–2 §§ avfallsförordningen (2020:614)` |
| M5-83 | 21 `3 kap. 15 a § avfallsförordningen` | 5 `Avfallsförordningen (2020:614)` |
| M5-84 | 21 `3 kap. 15 b § avfallsförordningen` | 5 `Avfallsförordningen (2020:614)` |
| M5-86 | 15 `3 kap. 12 a § avfallsförordningen` | 3 `9 kap. 1,2 och 3 §§ avfallsförordningen (2020:614)` |
| M5-87 | 15 `3 kap. 12 b § avfallsförordningen` | 3 `9 kap. 1,2 och 3 §§ avfallsförordningen (2020:614)` |
| M6-193 | 11 `3 kap 1 e§ avfallsförordningen` | 4 `9 kap 1 och 2 §§ avfallsförordningen (SFS 2020:614)` |
| M6-272 | 37 `3 kap. 12 b § AvfallsF.` | 4 `3 kap. 1e §, 9 kap. 1–2 §§ avfallsförordningen (2020:614)` |
| M7-133 | 17 `3 kap. 19 a § avfallsförordningen` | 3 `9 kap. 1 och 2 §§ avfallsförordningen (2020:614)` |
| M7-184 | 27 `3 Kap. 12 b § Avfallsförordningen` | 9 `3 kap. 21 § avfallsförordningen (2020:614)` |
| M8-167 | 21 `3 kap 1c § avfallsförordningen` | 21 `1 kap 4 § avfallsförordningen (2020:614)` |
| M8-210 | 20 `3 kap 1c § avfallsförordningen` | 20 `1 kap 4 § avfallsförordningen (2020:614)` |
| M8-230 | 16 `3 kap. 1 c § avfallsförordningen` | 16 `1 kap. 4 § avfallsförordningen (2020:614)` |
| M9-86 | 18 `3 kap 1c § avfallsförordningen` | 18 `bilaga 3 till avfallsförordningen (2020:614)` |
| M9-144 | 16 `3 kap. 1 c § avfallsförordningen` | 16 `1 kap. 4 § avfallsförordningen (2020:614)` |
| M9-174 | 24 `3 kap. 12 b § Avfallsförordningen` | 4 `9 kap. 1–2 §§ avfallsförordningen (2020:614)` |

Partille M5-86 and M5-87 also cite `Transportbestämmelser i avfallsförordningen 2011:927 ska följas.` on p. 19. A blanket one-edition assumption fails. Page 9 separately gives `3 kap. 4 a § avfallsförordningen (2020:614)`. Kungälv M6-272 visibly uses the abbreviation. The same document's p. 20 `3 kap. 4 a § AvfallsF` and p. 10 `3 kap. 4 a § avfallsförordningen (2020:614)` support the expansion indirectly. Lidköping M7-184 p. 9 is another fishing-gear provision, with a different section from p. 27.

## No literal edition proof (1)

M7-212 Degerfors p. 3 reads `f) Med konsumentavfall avses detsamma som i 13 § förordningen om producentansvar för elutrustning.` The PDF has neither 2014:1075 nor 2022:1276. Both ordinances have the same title. The cached 2014:1075 § 13 defines **konsumentelavfall** (see `work/_review/M7/final-2014-1075-*.html`), while 2022:1276 § 13 defines **producentansvarsorganisation**. The print actually says **konsumentavfall**. The old-law interpretation is a substantive inference. Exclude from literal proof.

## Additional exception found in the release check

The original 38 cases above were selected by comparing SFS numbers with stored transcriptions.
One apparent match also had to be excluded. Borås M6-194 (K-1490-5) has a lowercase L in
`197l:807` in the [market rules, p. 2](https://www.boras.se/download/18.3ce79020177db5c897dda498/1619437775698/Lokala%20ordningsf%C3%B6reskrifter%20f%C3%B6r%20torghandeln.pdf#page=2).
The original print-check row transcribed it as a digit. The [final reviewer](../data/kommun/codex_check_M6.md)
recorded the discrepancy. M6-14 preserves the same passage from the same PDF and page with the original
glyph, so the register uses that excerpt. The title alone leaves a choice between 1971:807 and 2006:813.
The finding remains reviewed without a Lean proof.

The release therefore has 17 unproved findings. For the other 557 the register retains continuous excerpts.
The generated Lean files shorten them to the citation. An explicit […] in nine range citations marks omitted
words between two consecutive sentences in the same table cell. The [expanded passages](../data/kommun/proof_context.csv)
retain the intervening text. The export removes U+FFFE text extraction artifacts. Original reviews remain unchanged.
