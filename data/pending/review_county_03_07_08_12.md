# Independent county review · 12 December 2026

**Accept all 53 additions as dated checks of listed texts. No new finding.**
Keep the single historical verdict. The counts measure listed designations
scanned. They cannot establish current force, complete consolidation or the
absence of other stale references. The manual leads below remain open.

| List | Previous | Added | Checked / listed | Unresolved | New PDFs | Scanner rows |
|---|---:|---:|---:|---:|---:|---:|
| [Uppsala](../../incoming/LST03/pdfs.csv) | 46 | 4 | 50 / 55 | 5 | 4 | 1 |
| [Kronoberg](../../incoming/LST07/pdfs.csv) | 12 | 3 | 15 / 15 | 0 | 3 | 2 |
| [Kalmar](../../incoming/LST08/pdfs.csv) | 59 | 2 | 61 / 147 | 86 | 2 | 0 |
| [Skåne and predecessors](../../incoming/LST12/pdfs.csv) | 15 | 44 | 59 / 59 | 0 | 48 | 40 |

## Checks performed offline

- Reconciled each `work/LSTxx/list.csv` with previous document rows, incoming
  bases and unresolved rows. The sets are disjoint and exhaust each list.
  Checked designations against the saved lists in `work/_batch8` and
  `work/_batch7` (Skåne), including repeated localities and amendment labels.
  Uppsala is undated, posted 6 February 2025. The other three lists refer to
  31 December 2025. Separate registers are outside these denominators.
- Matched every manifest URL to a saved county archive link (53) or
  Naturvårdsverket document record (4), the raw URL sidecar and
  `work/county-recovery/sources.csv`. Recomputed SHA-256, byte size and page
  count for 57 distinct PDFs, 112 pages. Checked all printed first-page
  designations against the manifests, inspected relevant continuation pages
  and screened Skåne annexes. Checked text paths, base URLs, retrieval date,
  text kinds and all four amendment markers in order. Compared incoming
  texts with `parts/` for citation differences. Empty layers and OCR make
  the printed pages decisive. This was not a line-by-line transcription audit.
- Replayed `tools/scan.py` and `tools/candidates.py` to memory with the
  2026-10-28 index, local `laws.csv` and `redirects.csv`. All eight outputs
  matched `work/county-verify/LSTxx/` byte for byte. Of 43 rows, 42 were
  `ok` and one was `actInactive`. The four verification files contain exactly
  one decision between them. The index confirms 1975:1313 § 2 (two rows),
  1986:300 (38 rows, including incomplete chapter or section parses),
  1993:1053 § 3 and 2004:487 § 3 (one each). For 1986:300 I also checked
  2 kap. 2, 2 a and 6 §§ and 5 kap. 1 §, including the unnumbered penalty
  reference after C in 12FS 1986:28.

## Print checks and holds

Page numbers count from the first PDF page of each issue. These points
supplement the [Uppsala and Kalmar evidence](evidence_county_03_08.md)
and [Kronoberg and Skåne evidence](evidence_county_07_12.md).

**Uppsala.** 03FS 1990:1 p. 1 gives 19 kap. 2 § vattenlagen (1983:291)
as authority for the decision on 27 November 1989. Accept `historical` for
that occurrence, consistent with 03FS 1990:2. Section 11 on p. 5 separately
mentions liability under vattenlagen without a number. The verdict does
not cover that clause. The saved Vattholma metadata also records a later
boundary change. No conclusion on the present area.

- Print confirms the 1 December 1961 ordinance “(nr 568)” in 03FS 1981:45
  p. 1 § 3 a and CLK 1974 B 23 p. 2 § 7 mom. 1 and p. 3 § 14. These are
  substantive instructions. CLK 1973 B 40 p. 1 § 2 gives the date only.
  The local catalogue records repeal of 1961:568 by 1988:1145 on 1 July
  1989 and repeal of the latter by 2010:1075. Hold pending current wording,
  replacement and transition checks. Do not assign 1961:568 to the undated
  title in 03FS 1990:1 p. 2 § 3 by analogy.
- Other unnumbered leads include 13 kap. 14 § second paragraph of vattenlagen
  in 03FS 1981:45 p. 2, CLK 1973 B 40 p. 2 § 13 and CLK 1974 B 23 p. 3
  § 19, plus hälsovårdsstadgan § 2 in the latter's § 16. The register's
  authority column alone cannot supply an SFS number for the scan.
- CLK 1973 B 40 starts below items 38–39 and ends on p. 2 before two maps.
  For 1974 B 23 the list says Finnånger and print says Finnerånger. Tierp,
  Västlandsåsen and the issue agree. Keep 1974 B 80 excluded. Its p. 1 says
  Östanån, Älvkarleby where the list repeats Fresta, Alunda.

**Kronoberg.** Follow print over the register. On p. 1 of 07FS 1977:80
the ordinance citation is § 57 third paragraph only, despite the list adding
§ 69. In 1977:136 both appear. Both print “1972:594, ändrad 1975:1315”
inside one pair of parentheses. The scanner misses that form. The local
amendment table confirms 1975:1315 amended § 57. The 1978:119 opening
names both instruments without numbers. All three openings give authority
for granting the exceptions. No continuing condition relies on the repealed
ordinance. See 2002:574 transition points 1–3. The records do not show
whether the re-examination required for covered exceptions under 1997:713
occurred before 1 November 1998. Leave present validity open.

**Kalmar.** 08FS 1995:15 p. 1 § 2 cites agency series SNFS 1990:5 and
also names *lagen om kemiska produkter* without a number. The latter is a
manual lead to 1985:426. Page 4 § 24 refers to supervision and penalties
under vattenlagen. Check replacement provisions under 1998:811 §§ 2–4
and continuation of protection decisions under § 9 before any finding.
08FS 1999:60 names the fisheries ordinance without a number. Its digitization
warning and the stray year beside § 10 preclude reading that year as an SFS ID.

**Skåne.** The list explicitly groups 11FS 1990:28 with 1989:37 for Helge å.
The addition modifies an 18 April 1989 decision. The continuation notice
does not reproduce the incorporated rules. Keep the existing qualification.
Likewise 11FS 1991:9 changes point 1 of an 8 June 1989 decision. Count the
listed issue once. 12FS 2011:39 and 2018:7 revise the Vellinge and Landskrona
sections of 1989:55 respectively. 2008:166 replaces the 2004:202 rule.
Use amendment URLs from the manifest for those pages.

- 12FS 1995:54 ends point 2 of the 30 March 1994 decision (1994:10) upon
  commencement subject to marking. The 2006:376 ban expressly ends on
  28 February 2007. Neither a list entry nor a base-only label proves current
  wording. Missing maps and template pages cannot support boundary claims.
- 12FS 2017:23 p. 1 § 1 prints *fartygsskydd*. The title of 2004:487 is
  *Lag om sjöfartsskydd*. Its § 3 covers the specified police decision on
  security level. Retain the wording discrepancy without a wrong-number
  finding.
