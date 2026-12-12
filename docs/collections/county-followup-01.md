# Stockholm · offline follow-up, 12 December 2026

The 189 recovered entries bring text coverage to **221 of 226 designations**
in the existing selection from [01FS 2025:1](https://www.lansstyrelsen.se/download/18.4d4b5c5e193deb716c7ae917/1736948100143/01FS%202025-01.pdf).
The list describes 31 December 2024. The denominator is the parsed 01FS
selection used in [batch 7](counties-platform.md). It excludes earlier
designations and difficult rows. The list treats local road traffic rules
and some area protection decisions as separately registered. It does include
the water orders reviewed here. The present number in force is unknown.

| Selection | Bases with text | Citation rows | Candidate keys |
|---|---:|---:|---:|
| Earlier Stockholm pass | 32 | 77 | 1 |
| First pass | 187 | 355 | 67 |
| Supplement including two corrected spaces | 2 | 13 | 3 |
| Combined | 221 | 445 | 71 |

These are disjoint sets of bases. The [five remaining gaps](../../incoming/LST01/unresolved.csv)
are 1974:132, 1975:21, 1976:25, 1979:53 and 1987:88.
The 1979:53 chain lacks 1983:44.

## Supplement after the first pass

[Supplement evidence](../../data/pending/evidence_county_01_supplement.md) and
[additional PDFs](../../incoming/LST01/supplement.csv) resolve the duplicate
archive links for 2002:558, recover 2015:35 in official consolidated wording
and supply all three amendments missed at page breaks. The 2025 revision to
Bornsjön was checked separately for the currency of K61. Its text does not
enter the scan of the 2024 list. The [first decisions](../../data/pending/first_county_01.csv)
preserve K01–67 in original order followed by K68–70 from the supplement.
Match by regulation, SFS, chapter and paragraph. Two new citations fall in
the middle of the rescanned table.

The final input has 177 base-only entries, 11 with amendments and one
consolidation. The 284 source uses represent 265 distinct PDFs. The scanner
counts references in each assembled text, including historical passages and
amendments that apply to several orders. These are not unique printed passages.

## Review outcome

The [final review](../../data/pending/final_check_county_01.md) and
[decisions](../../data/pending/final_verdicts_county_01.csv) cover
all 70 keys. **23 live references and two misprints** passed review against
the printed pages. Another 36 were historical, six were redirected by other
legislation and three remain unverified. These 23 additions bring Stockholm
to 24 published findings. The two misprints are counted separately.

The [second review](../../data/pending/verdicts_county_01.md) resolved the
Bornsjön amendment. The [supplement review](../../data/pending/review_county_01_supplement.md)
checked two citations lost to spacing and the additional historical reference.
The [transition review](../../data/pending/review_county_01_transitions.md)
checked Bornsjön again and resolved seven further holds against the original
repeal clauses. The source archive had an expired certificate. The review
records the public key check, PDF hashes and limits of the currency search.

## What the first review covered

The 67 new keys represent 71 occurrences in 39 bases. The first pass proposes
13 live references and two wrong numbers. It treats 35 keys as historical
and six as redirected. Eleven remain unverified. The [review evidence](../../data/pending/evidence_county_01.md)
gives the print passages, register pages, statutory checks and unresolved issues.
The first 67 rows of the decision file follow the original candidate order.
The previous 01FS 2024:33 result is outside this increment.

Before the supplement the [document table](../../incoming/LST01/docs.csv) had 176 base-only
texts and 11 assembled with amendment texts. The [PDF manifest](../../incoming/LST01/pdfs.csv)
then had 187 base and 92 amendment uses, 260 distinct SHA-256 values and 1,011
pages across those distinct PDFs. Some amending issues also appear as bases.
I matched bytes, SHA-256, source URL and assembled text against the local
cache and checked the 39 candidate-bearing issues against the printed list.
The 15 proposed positives were read on rendered pages.

### Two archive numbers are reversed

Use the printed designation, subject and digest together. The manifest and
[incoming texts](../../incoming/LST01/txt/) already use the printed numbers.
Under `work/county-recovery/raw/` and `work/county-recovery/parts/` the
stems follow the archive names.

| Printed issue | Subject | Archive stem | SHA-256 |
|---|---|---|---|
| 01FS 1978:197 | Västerby, Nämdö | `01FS-1978-566` | `fcc9c52ece97586bab7102a78d8d6510e686056fdf2ca93a34c61f5aad7c8268` |
| 01FS 1978:566 | Kvigärde, Visbohammar | `01FS-1978-197` | `8189631f886fe2cabee03d44c49cf58b817dd734d343eac86cdfe77b6554ef4a` |

## Limits on currency and completeness

- The cached [2025](https://www.lansstyrelsen.se/stockholm/om-oss/om-lansstyrelsen-stockholm/lanets-forfattningssamling/forfattningar-2025.html)
  and [2026](https://www.lansstyrelsen.se/stockholm/om-oss/om-lansstyrelsen-stockholm/lanets-forfattningssamling/forfattningar-2026.html)
  indexes under `work/_batch7/` contain 42 titles each. No newer annual
  list appears. Lagar at `17d82d3` supplied local transcriptions for 2026:1–38.
  The last four 2026 issues and all 2025 entries were screened by title.
  In particular, 2025:35 revises Bornsjön. The supplement checks its effect on 2006:227. The 2026:40 and 2026:42 titles concern Lohäradsåsen and Stavsnäs.
  The geographical extent of later decisions was not independently audited.
- The printed register spans page breaks that the parsed amendment field
  misses. For 2001:74 add 2016:39 to the review trail (pp. 11–12, point 92
  fourth paragraph). The register and archive title confine the change to
  point 92. The finding concerns introductory text before point 1.
  For 2001:138 the register also lists 2016:12 (pp. 17–18, before the
  2018:48 reprint) and 2022:11 (pp. 19–20, point 124). The supplement adds all three PDFs. Other stand-alone orders can repeal single
  points. The manifest describes the recovered text, with no guarantee of
  complete amendment chains.
- The archived road order 2003:13 requires a check of the electronically
  published wording. The survival of protected-area decisions behind
  2001:138 ch. 6 remains unclear. These are the three remaining holds
  (K53, K57 and K58).
- OCR and parsing can miss citations. In 1988:24 § 7 and 1990:9 § 8,
  the print shows 1961:568 but the extracted text has a space before the
  colon. The supplement corrects these spaces and recovers both keys. The printed 1990:9
  gives Tranvik 2:1 where the list gives 1:1. The date, number, other
  property and municipality agree. No conclusion about property boundaries.
