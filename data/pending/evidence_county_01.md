# Stockholm · 01FS follow-up · first review · 12 December 2026

**67 keys across 39 bases.** The 15 provisional positives comprise 13 live references and two printed number errors. All 15 were read on rendered official PDF pages. The other decisions are 35 historical, six redirected and 11 unverified. No final IDs or publication decisions. K01–K67 are one-based data rows in `work/county-verify/LST01/candidates.csv` and the matching `verified.csv`. The two files retain the same order and literal keys.

**Incomplete evidence.** Hold K04/09/15/23 and K06/11/18 for missing original transition texts, K53 for the effect of expired protection decisions, K57–58 for the electronic road rule and K61 for the 2025 revision. For second review, check the page-break omission at K51, the scope of the saved permissions at K60 and the basis for treating K63–65 as live. The list date limits every provisional result.

## Common sources and currency

- [01FS 2025:1][list] records rules as of 31 December 2024. The chronological table starts on PDF p. 2 and puts amendments under the base. Page numbers below count from the first PDF page. Checked the actual list against `work/LST01/list.csv`, including rows split between pages. Every provisional positive except K51 has no amendment shown. For K51 both listed changes concern numbered points elsewhere.
- Both [2025][y25] and [2026][y26] cached chronological pages have 42 entries, through 01FS 2026:42 printed 11 December. I checked the titles, the older Stockholm texts, the recovered batch and locally readable 2026 issues 1–38 in lagar at `17d82d3`. No later change to a provision proposed as positive surfaced. Titles alone cannot rule out indirect changes. No 2025 issue bodies were available in that lagar checkout. [Scope and limitations](../../docs/collections/county-followup-01.md).
- [Source manifest](../../incoming/LST01/pdfs.csv) gives full SHA-256, URL and size per role. Source files are in `work/county-recovery/raw/`, extracted issues in `parts/` and [assembled texts here](../../incoming/LST01/txt/). All 279 role records matched the PDF hashes, byte sizes, URLs and text assembly. I read the relevant PDF text layers and rendered the operative passages, including the two possible typos, and the 1978 headers. Line wrapping and end-of-line hyphenation are normalized in quotes.
- Statutory checks used `build/sfs_index.json` (28 October 2026) and `/home/t3/src/lean-swedish-law/results/redirects.csv`. In `/home/t3/src/sweden-law/` I checked `laws.csv`, `data/amendments.csv` and the local acts, including `overgang.md` where available. The links identify source documents for review. No fresh retrieval. For 1988:1145 and 2017:1272 the earlier evidence files supply the original transition wording. No separate implementing law redirect surfaced for the proposed positives.

## Water protection · K01, K03–06, K08–11, K13–18, K22–26

The first five orders concern continuing water protection. [1998:811][1998:811] §§ 4 and 9 preserve earlier rules and area decisions under corresponding provisions. See [miljöbalken][1998:808] 7 kap. 21–22 §§. The clauses headed *Övrigt* expressly tell readers which other rules apply, in the present tense, within a numbered provision. They are separate from the original authority for designating the area.

| Keys and first pass | Printed issue, list page and authority | Print check on the issue |
|---|---|---|
| K01 **live** 1961:568 | [1978:566][K01], list p. 4, Kvigärde. Print cites 2 kap. 64 § vattenlagen. | p. 1, 2 § a, “meddelade tillämpningsföreskrifter till förordningen (1961:568), om brandfarliga varor”. The handling requirement incorporates the implementing rules. |
| K03 **live** 1982:821, K04 hold, K05 redirected, K06 hold | [1988:24][K03], list p. 7, Frötuna Väsby. Print gives 19 kap. 2 och 3 §§ vattenlagen despite the list's older chapter number. | p. 2, 7 §, “Utöver dessa föreskrifter gäller bl. a. vad som sägs i lagen (1982:821) och förordningen (1982:923) om transport av farligt gods”, then “lagen (1985:426) och förordningen (1985:835) om kemiska produkter”. |
| K08 **live** 1982:821, K09 hold, K10 redirected, K11 hold | [1990:9][K08], list p. 8, Vindö. 19 kap. 2 och 3 §§ vattenlagen. Same number, decision date, municipality and Tammstorp 1:2. Print has Tranvik 2:1, list has 1:1. | pp. 2–3, **8 §** (OCR “§s”), “Utöver dessa föreskrifter gäller bl.a. vad som sägs i lagen (1982:821) och förordningen (1982:923) om transport av farligt gods”, then “lagen (1985:426) och förordningen (1985:835) om kemiska produkter”. |
| K13 redirected, K14 **live** 1982:821, K15 hold, K16 **live** 1961:568, K17 redirected, K18 hold | [1990:30][K14], list p. 8, Leran/Sanda. 19 kap. 2 och 3 §§ vattenlagen. | p. 2, 5 § “Tillstånd till täktverksamhet regleras enligt 18 § naturvårdslagen (1964:822).” 7 § “Utöver dessa föreskrifter gäller bl a vad som sägs i lagen (1982:821) och förordningen (1982:923) om transport av farligt gods, förordningen (1961:568) om brandfarliga varor”, followed by 1985:426 and 1985:835. |
| K22 **live** 1982:821, K23 hold, K24 **live** 1988:1145, K25 redirected, K26 **typo** 1986:835 | [1993:86][K22], list p. 8, Frösundavik. 19 kap. 2 och 3 §§ vattenlagen and 29 § vattenrättsförordningen. Decision 22 June 1992, printed 14 January 1994. | p. 2, 8 § “Utöver dessa föreskrifter gäller bl.a. vad som sägs i lagen (1982:821) och förordningen (1982:923) om transport av farligt gods”, then “förordningen (1988:1145) om brandfarliga och explosiva varor samt lagen (1985:426) och förordningen (1986:835) om kemiska produkter.” |

### Which references survive the transition checks

- **K01 and K16.** [1961:568][1961:568] repealed 1 July 1989 by [1988:1145][1988:1145]. Point 3, preserved in [batch 8](evidence_batch8.md), reads “Om det i en annan förordning hänvisas till bestämmelser som ersätts genom bestämmelser i den nya förordningen, skall i stället de nya bestämmelserna tillämpas.” This covers another government ordinance only. Compare P2-LST22-1 and P2-LST04-1. The renders of 1988:24 and 1990:9 also show 1961:568. Their text layers have “1961 :568” and these two references have no candidate keys. Keep them outside the counts.
- **K24.** [2010:1075][2010:1075] says “Denna förordning träder i kraft den 1 september 2010. Genom förordningen upphävs förordningen (1988:1145) om brandfarliga och explosiva varor och Sprängämnesinspektionens föreskrifter (SÄIFS 1999:4) om avgifter för inspektionens verksamhet.” No general redirect there or in [2010:1011][2010:1011]. Compare P2-LST21-28 (live).
- **K03, K08, K14, K22.** [2006:263][2006:263] points 1–2 say “Denna lag träder i kraft den 1 juli 2006, då lagen (1982:821) om transport av farligt gods skall upphöra att gälla. Äldre bestämmelser om överklagande gäller för beslut som har meddelats före ikraftträdandet.” No redirect for [1982:821][1982:821]. Compare P2-LST22-49 and P2-LST21-18.
- **K04, K09, K15, K23.** [1982:923][1982:923] was repealed on 1 July 2006 by [2006:311][2006:311]. Its local transition file starts at 2011:1013. The text of the original repeal clause is missing, as also recorded in [batch 15](evidence_batch15.md). A check of the successor's main text alone cannot exclude a redirect.
- **K05, K10, K13, K17, K25.** [1998:811][1998:811] § 2 points 1 and 11 repealed [1964:822][1964:822] and [1985:426][1985:426] on 1 January 1999. Section 3 says “Om det i en lag eller någon annan författning hänvisas till bestämmelser som har ersatts genom bestämmelser i miljöbalken eller i denna lag, skall i stället de nya bestämmelserna tillämpas.” This includes county rules. See ch. 14 for chemical products and the LST22 decisions for 1994:21–24. K13 concerns quarry permits under former § 18, covered by the original transfer to the Code. Former 12 kap. 1 § has since been repealed by 2005:571. See now ch. 9 and [2013:251][2013:251] ch. 4. No exact modern section substitution asserted.
- **K06, K11, K18.** [1985:835][1985:835] repealed 1 January 1999 by [1998:941][1998:941], itself repealed 1 June 2008 by [2008:245][2008:245]. The intermediate ordinance is missing locally. The general statute-to-Code redirect does not settle the separate ordinance chain.
- **K26.** The printed digit is 6. The amendments table assigns 1986:835 to an amendment of [1967:284][1967:284] concerning Statens förlikningsmannaexpedition. The correct historical number is 1985:835, then in force. Its subsequent repeal does not resolve a wrong number. Compare the wrong-number treatment of 03FS 2001:2 in batch 8.

## K51 · [01FS 2001:74][K51] · live · 1987:10

- **Print, p. 2**, general text above point 1, “Beträffande tavla som sitter uppe utan tillstånd kan föreläggande utfärdas om avlägsnande” followed by the alternative “eller med 10 kap. 14 § plan- och bygglagen (1987:10).” The scanner captured only the act. The sign-removal guidance applies generally to the anchoring rules made under [1986:300][1986:300] 2 kap. 2 and 6 §§.
- **Amendments**, list pp. 11–12. [2002:661][a661] changes point 180. The page break hides [2016:39][a39] from the parsed list. The official list specifies point 92 fourth paragraph and the archive title independently specifies point 92. Its PDF is absent here. Neither scope reaches the opening text. [2026:37][a37] is a separate Skurusundet ban. No repeal of the general text found.
- [2010:900][2010:900] point 1 repealed [1987:10][1987:10] on 2 May 2011. Points 2–3 save pending matters and earlier violations, subject to the more lenient sanction. No general redirect. The paragraph is not confined to earlier violations. Compare current ch. 11 § 20 without assuming it applies to any given sign. No same-act published finding found.

## K52–53 · [01FS 2001:138][K52] · mixed authorities and sanctions

- **K52 historical.** All four mentions of [1990:1334][1990:1334] § 2 concern the authority for decisions. See p. 1 of the base and of 2004:15, 2004:303 and 2006:17. The last three repeal points. [2010:523][2010:523] repealed the ordinance on 1 July 2010 with limited savings through 2011.
- **K53 unverified.** Base p. 123 and rendered [2018:48 reprint][reprint] p. 112, ch. 6 second indent, “punkterna 339 – 358 meddelade föreskrifter kan dömas enligt 35 § lagen (1990:217) om skydd för samhällsviktiga anläggningar m.m.” This is one key. The reprint expressly marks 339, 340, 342 and 347–351 as repealed or replaced, including 349 by 2018:34. Remaining print alone cannot establish that the underlying designations still apply.
- [2010:305][2010:305] repealed [1990:217][1990:217] on 1 July 2010. Point 1's temporary savings omit § 35. Point 3 states “Byggnader, andra anläggningar och områden samt militära fartyg och luftfartyg som förklarats som skyddsobjekt före ikraftträdandet ska även fortsättningsvis anses vara skyddsobjekt, dock längst till utgången av 2014. Den gamla lagen gäller för dessa skyddsobjekt.” No blanket redirect. The reprint changes point 67 and supplies no fresh designations.
- **List pp. 12–20.** There are 80 amendment roles in the manifest. The list also spans breaks at [2016:12][a12] (before reprint) and [2022:11][a11] (point 124). Neither issue is in the assembled text. Post-reprint PDFs checked were 2019:3–5, 2020:10–11, 2020:31–33, 2021:29, 2022:10, 2022:33 and 2024:9. Changes concern individual points or signage, not ch. 6. The print of 2020:32 gives point 126 despite the list's 129. Separately, 2021:33 and 2021:34 repeal points 298 and 373. Neither resolves K53.

## K57–58 · [01FS 2003:13][K57] · unverified

- **Print, p. 1**, “Sådant farligt gods som avses i 2 § lagen (1982:821)” and “enligt 10 § förordningen (1982:923) om transport av farligt gods.” Both define the ban's scope. Same repeal and redirect evidence as K03–04.
- **List p. 22.** The ban under [1998:1276][1998:1276] 10 kap. 1 § also appears by name in [2022:20][roads22] and [2024:10][roads24]. The latter calls it a local traffic rule. [2007:231][2007:231] § 2 point 5 and transition point 2 require electronic publication by 31 December 2010, “Från den 1 juli 2010 gäller föreskrifter som har publicerats på webbplatsen endast i den publicerade lydelsen.” The local evidence lacks that text. Neither lapse nor word-for-word continuation can be inferred.

## K59 · [01FS 2005:70][K59] · live · 1966:374

- **Print, p. 2**, § 3 first indent, “i territorialhavet utanför de räta baslinjerna enligt 3 § lagen (1966:374) om Sveriges sjöterritorium”. The preceding 2 in the extraction is the page number. List p. 25. [1993:1053][1993:1053] § 3 still provides for county designation of watercraft areas.
- Original [2017:1272][2017:1272] as documented in [batch 7](evidence_batch7.md) says “1. Denna lag träder i kraft den 1 mars 2018. 2. Genom lagen upphävs lagen (1966:374) om Sveriges sjöterritorium.” No redirect. New §§ 3–4 and annex 2 cover baselines. Compare P2-LST14-3, same use of [1966:374][1966:374].

## K60 · [01FS 2005:138][K60] · typo · 1950:596

- **Print, p. 1**, small-island paragraph, “jämförd med 2 § lagen (1950:596) om gräns mot allmänt vattenområde”. [1950:595][1950:595] § 2 matches the title and island-length criterion. [1950:596][1950:596] concerned fishing rights, repealed 1 January 1994 by [1993:787][1993:787]. Its savings for fishing rights do not repair the printed number. No corresponding published act finding.
- **List p. 25.** Issued under [1987:905][1987:905] § 47, effective 1 January 2006 until further notice. [1987:259][1987:259] § 12 and the delegation changed on 1 July 2026 (2026:832 and 2026:835). Transition point 2 of 2026:835 says “Tillstånd till jakt på allmänt vatten samt holmar, klippor och skär som inte hör till någon fastighet som har beslutats enligt äldre föreskrifter gäller fortfarande.” The print calls this “detta tillstånd”. Flag the extent of the saving for a general county permission for review. The proposed correction concerns the printed number only.

## K61 · [01FS 2006:227][K61] · unverified

- **Print, p. 2**, definitions, “Med farligt gods avses gods som omfattas av bestämmelserna i lagen (1982:821) om transport av farligt gods”. Same repeal as K03. Issued under 7 kap. 22 and 30 §§ miljöbalken. This order itself replaces 1988:49. List p. 27.
- [01FS 2025:35][born] expressly revises Bornsjön's water protection area. The title and manifest are available but the PDF and lagar body are absent. Check the revision's repeal clause and definitions. 2026:33 concerns Ryggbergen in the nature conservation area, a separate matter.

## K62–65 · [01FS 2008:235][K62] · Bromma taxi rules

**List p. 28.** Page 1 gives § 57 of the old aviation ordinance as authority. This historical citation is distinct from § 135 below. Page 2 replaces earlier airport taxi rules. The later general [01FS 2024:33][bromma] expressly repeals 2006:216 only. The list includes both the taxi order and the new general order. Airport order rules continue under [2010:500][2010:500] and [2010:770][2010:770], both at 6 kap. 16 §. Treat the three general liability references as live wording issues. No conclusion that a particular fine is enforceable under the new authority.

| Key | Rendered p. 1 | Decision and transition |
|---|---|---|
| K62 | Before § 1, “Yrkesmässig taxitrafik enligt yrkestrafiklagen (1998:490)” | **Redirected.** [2012:210][2012:210] repealed [1998:490][1998:490] on 1 June 2012. Its point 7 concerns the EU regulation or that act. The taxi definition is now in [2012:211][2012:211] 1 kap. 1 §. Point 5 says “Om det i en lag eller annan författning hänvisas till en föreskrift i yrkestrafiklagen (1998:490) som har ersatts genom en föreskrift i denna lag, tillämpas i stället den nya föreskriften.” This covers the county text. |
| K63 | After § 2, “De som överträder dessa föreskrifter kan enligt 135 § luftfartsförordningen (1986:171) dömas till böter.” | **Live.** [1986:171][1986:171] repealed 1 September 2010 by 2010:770 points 1–2. Point 3 saves permissions and approvals and regulates renewals and withdrawals. No redirect. Compare P2-PMFS-57. |
| K64 | Next paragraph, “luftfartslagen (1957:297)” | **Live.** [1957:297][1957:297] repealed 1 September 2010 by 2010:500. Points 1–2 save earlier fees, certificates, permits and approvals, with specific renewal rules. No general redirect. |
| K65 | Same paragraph, “lagen (1990:217) om skydd för samhällsviktiga anläggningar m.m. eller annan lag skall den lagen tillämpas.” | **Live.** Same repeal and limited savings as K53. This is a general competing-penalty clause independent of the status of any particular old protected area. No same-act published finding for K64–65. |

## K67 · [01FS 2019:52][K67] · live · 1996:67

**Print, p. 3**, 11 §, “vissa föremål som jämställs med skjutvapen enligt vapenlagen (1996:67)”. List p. 39. Order for Arlanda under 6 kap. 16 § first paragraph of 2010:770. It replaced the 2006 Arlanda order on 1 January 2020. Bromma's 2024:33 is a different airport. [2026:408][2026:408] points 1–2 repealed [1996:67][1996:67] on 1 June 2026. Points 3–7 preserve certain individual rights, permissions and approvals or set specific transitional rules. No general redirect. Same question and wording as P2-LST01-1. [Batch 7](evidence_batch7.md) reproduces the transition in full.

## Remaining historical keys

- K02, [1979:88][K02] p. 1, quotes the then allocation of competence for setting fees. The decision itself names municipalities and an amount. Print shows 1964:321, absent from the local index. No inference of repeal from that absence.
- K07 and K66 cite §§ 46 and 40 of 1971:954 as authority for the Erikssund bridge and Tynningö ferry decisions. K19 cites 1970:664 § 3 for bridge hours. K34 cites 1994:577 §§ 10 and 27 for the original area classification. K54 cites 1998:779 ch. 11 § 2 for the taxi knowledge order. [2012:238][2012:238] points 2–3 specifically address taxi rules and references. The citation here dates the decision.
- K12, K20–21, K27–33, K35–50 and K55–56 are 24 references to [1983:291][1983:291] and four to [1983:788][1983:788] on the first pages of water orders. The board designates areas or issues protective rules under the cited powers. Both acts were repealed on 1 January 1999. See 1998:811 §§ 2, 4, 6 and 9 and [1998:1388][1998:1388]. Pending matters can explain later decision dates. K45 actually prints “29 kap 2 §” in [2000:17][K45], unlike the register's chapter 19. The SFS number is correct and the clause is historical. No scanner-key repair.

[list]: <https://www.lansstyrelsen.se/download/18.4d4b5c5e193deb716c7ae917/1736948100143/01FS%202025-01.pdf>
[y25]: <https://www.lansstyrelsen.se/stockholm/om-oss/om-lansstyrelsen-stockholm/lanets-forfattningssamling/forfattningar-2025.html>
[y26]: <https://www.lansstyrelsen.se/stockholm/om-oss/om-lansstyrelsen-stockholm/lanets-forfattningssamling/forfattningar-2026.html>
[K01]: <https://www.lansstyrelsen.se/download/18.4df86bcd164893b7cd92ab8d/1534325547053/01FS%201978%20197%20Fastst%C3%A4llelse%20av%20skyddsomr%C3%A5de%20med%20skyddsf%C3%B6reskrifter%20f%C3%B6r%20grundvattent%C3%A4kten%20Kvig%C3%A4rde%20inom%20fastigheten%20Visbohammar%201%204%20S%C3%B6dert%C3%A4lje%20kommun.pdf>
[K02]: <https://www.lansstyrelsen.se/download/18.4df86bcd164893b7cd92ab91/1534325560035/01FS%201979%20088%20Fastst%C3%A4llelse%20av%20felparkeringsavgiftens%20belopp%20p%C3%A5%20parkeringsplatser%20f%C3%B6r%20r%C3%B6relsehindrade%20i%20kommuner%20som%20saknar%20kommunal%20trafik%C3%B6vervakning.pdf>
[K03]: <https://www.lansstyrelsen.se/download/18.4df86bcd164893b7cd92aba7/1534325679885/01FS%201988%20024%20Fastst%C3%A4llelse%20av%20skyddsomr%C3%A5de%20med%20skyddsf%C3%B6reskrifter%20f%C3%B6r%20grundvattent%C3%A4kten%20p%C3%A5%20fastigheten%20Fr%C3%B6tuna%20V%C3%A4sby%203%201%20i%20Norrt%C3%A4lje%20kommun..pdf>
[K08]: <https://www.lansstyrelsen.se/download/18.4df86bcd164893b7cd92abac/1534325706075/01FS%201990%20009%20Fastst%C3%A4llelse%20av%20vattenskyddsomr%C3%A5de%20med%20skyddsf%C3%B6reskrifter%20f%C3%B6r%20grundvattent%C3%A4kten%20p%C3%A5%20fastigheterna%20Tammstorp%2012%20och%20Tranvik%2011,%20Vind%C3%B6,%20V%C3%A4rmd%C3%B6%20kommun.pdf>
[K14]: <https://www.lansstyrelsen.se/download/18.4df86bcd164893b7cd92abab/1534325706032/01FS%201990%20030%20Fastst%C3%A4llelse%20av%20vattenskyddsomr%C3%A5de%20med%20skyddsf%C3%B6reskrifter%20f%C3%B6r%20grundvattent%C3%A4kten%20p%C3%A5%20fastigheten%20Leran%201%203,%201%204%20och%201%208,%20Sanda%203%201,%203%202%20och%203%203,%20Upplands-Bro%20kommun.pdf>
[K22]: <https://www.lansstyrelsen.se/download/18.4df86bcd164893b7cd92abaf/1534325730008/01FS%201993%20086%20L%C3%A4nsstyrelsens%20f%C3%B6reskrifter%20om%20fastst%C3%A4llelse%20av%20vattenskyddsomr%C3%A5de%20med%20skyddsf%C3%B6reskrifter%20f%C3%B6r%20grundvattentillg%C3%A5ngen%20vid%20Fr%C3%B6sundavik,%20Solna%20kommun.pdf>
[K45]: <https://www.lansstyrelsen.se/download/18.4df86bcd164893b7cd92abe3/1534325874675/01FS%202000%20017%20L%C3%A4nsstyrelsens%20beslut%20om%20fastst%C3%A4llelse%20av%20vattenskyddsomr%C3%A5de%20med%20f%C3%B6reskrifter%20f%C3%B6r%20grundvattent%C3%A4kt%20p%C3%A5%20R%C3%B6-V%C3%A4sby%201%2034,%20Norrt%C3%A4lje%20kommun.pdf>
[K51]: <https://www.lansstyrelsen.se/download/18.4e0415ee166afb59324b782/1541414119836/01FS%202001%20074%20L%C3%A4nsstyrelsens%20i%20Stockholms%20l%C3%A4n%20f%C3%B6reskrifter%20om%20ankringsf%C3%B6rbud%20inom%20Stockholms%20l%C3%A4n.pdf>
[K52]: <https://www.lansstyrelsen.se/download/18.4e0415ee166afb59324b85a/1541416990559/01FS%202001%20138%20L%C3%A4nsstyrelsens%20i%20Stockholms%20l%C3%A4n%20f%C3%B6reskrifter%20om%20sj%C3%B6trafiken%20m.m.,%20utom%20vissa%20ankringsf%C3%B6rbud,%20inom%20Stockholms%20l%C3%A4n.pdf>
[K57]: <https://www.lansstyrelsen.se/download/18.76f16c3d1665eba4c3e10534/1540382669219/01FS%202003%20013%20L%C3%A4nsstyrelsens%20i%20Stockholms%20l%C3%A4n%20f%C3%B6reskrifter%20om%20vissa%20f%C3%B6rbud%20mot%20transport%20av%20farligt%20gods%20p%C3%A5%20delar%20av%20v%C3%A4garna%20522,%20576%20och%20Enh%C3%B6rnav%C3%A4gen,%20Nykvarns%20och%20S%C3%B6dert%C3%A4lje%20kommuner.pdf>
[K59]: <https://www.lansstyrelsen.se/download/18.4df86bcd164893b7cd92ac0b/1534325924997/01FS%202005%20070%20L%C3%A4nsstyrelsens%20i%20Stockholms%20l%C3%A4n%20f%C3%B6reskrifter%20om%20avgr%C3%A4nsning%20av%20omr%C3%A5den%20d%C3%A4r%20vattenskoter%20f%C3%A5r%20anv%C3%A4ndas%20i%20Stockholms%20l%C3%A4n.pdf>
[K60]: <https://www.lansstyrelsen.se/download/18.4df86bcd164893b7cd92ac06/1534325924930/01FS%202005%20138%20L%C3%A4nsstyrelsens%20i%20Stockholms%20l%C3%A4n%20f%C3%B6reskrifter%20om%20tillst%C3%A5nd%20till%20jakt%20p%C3%A5%20allm%C3%A4nt%20vatten%20m.m.%20inom%20Stockholms%20l%C3%A4n.pdf>
[K61]: <https://www.lansstyrelsen.se/download/18.4df86bcd164893b7cd92ac11/1534325934974/01FS%202006%20227%20L%C3%A4nsstyrelsens%20i%20Stockholms%20l%C3%A4n%20beslut%20om%20nya%20skydds-%20och%20ordningsf%C3%B6reskrifter%20f%C3%B6r%20Bornsj%C3%B6ns%20vattenskyddsomr%C3%A5de%20inom%20Botkyrka,%20Salems%20och%20S%C3%B6dert%C3%A4lje%20kommuner.pdf>
[K62]: <https://www.lansstyrelsen.se/download/18.4df86bcd164893b7cd92ac1d/1534325955701/01FS%202008%20235%20L%C3%A4nsstyrelsens%20i%20Stockholms%20l%C3%A4n%20f%C3%B6reskrifter%20om%20ordningsf%C3%B6reskrifter%20f%C3%B6r%20yrkesm%C3%A4ssig%20taxitrafik%20p%C3%A5%20Stockholm%20Bromma%20flygplats,%20Stockholms%20kommun.pdf>
[K67]: <https://www.lansstyrelsen.se/download/18.3dfc9e49172a2560c6717fd3/1596730527529/01FS%202019%20052%20L%C3%A4nsstyrelsen%20i%20Stockholms%20l%C3%A4ns%20f%C3%B6reskrifter%20om%20ordningsf%C3%B6reskrifter%20f%C3%B6r%20Stockholm%20Arlanda%20Airport,%20Sigtuna%20kommun.pdf>
[bromma]: <https://www.lansstyrelsen.se/download/18.2be62c911924c707a6286f0/1728034806292/01FS%202024-33.pdf>
[roads22]: <https://www.lansstyrelsen.se/download/18.45f58e4d18180023efb533b0/1658131656896/W-00200610.pdf>
[roads24]: <https://www.lansstyrelsen.se/download/18.217dece018e5a4c5ced12ff/1710946167846/01FS%202024-10.pdf>
[reprint]: <https://www.lansstyrelsen.se/download/18.2887c5dd16488fe880d65fa4/1538494858083/01FS%202018%20048%20L%C3%A4nsstyrelsen%20i%20Stockholms%20l%C3%A4ns%20f%C3%B6reskrifter%20(01FS%202001138)%20om%20sj%C3%B6trafiken%20m.m.,%20utom%20vissa%20ankringsf%C3%B6rbud,%20inom%20Stockholms%20l%C3%A4n.pdf>
[a661]: <https://www.lansstyrelsen.se/download/18.4e0415ee166afb593246a08/1541002014374/01FS%202002%20661%20L%C3%A4nsstyrelsens%20i%20Stockholms%20l%C3%A4n%20f%C3%B6reskrifter%20om%20%C3%A4ndring%20i%20f%C3%B6reskrifterna%20(01FS%202001%2074)%20om%20ankringsf%C3%B6rbud%20inom%20Stockholms%20l%C3%A4n.pdf>
[a11]: <https://www.lansstyrelsen.se/download/18.4e75588c17f447017bf4e5a4/1648561265285/01FS%202022-11.pdf>
[a37]: <https://www.lansstyrelsen.se/download/18.216bb90f1a1160fdd4619dea/1791547567033/01FS%202026-37.pdf>
[born]: <https://www.lansstyrelsen.se/download/18.2cccdb1c19a769f74027176c/1763730970379/01FS%202025-35.pdf>
[a39]: <https://www.lansstyrelsen.se/download/18.2887c5dd16488fe880d474f3/1536659084694/01FS%202016%20039%20L%C3%A4nsstyrelsen%20i%20Stockholms%20l%C3%A4ns%20f%C3%B6reskrifter%20om%20%C3%A4ndring%20i%20f%C3%B6reskriften%2001FS%202001%2074%20om%20ankringsf%C3%B6rbud%20inom%20Stockholms%20l%C3%A4n,%20p.%2092.pdf>
[a12]: <https://www.lansstyrelsen.se/download/18.2887c5dd16488fe880d474e3/1536659049661/01FS%202016%20012%20L%C3%A4nsstyrelsen%20i%20Stockholms%20l%C3%A4ns%20f%C3%B6reskrifter%20om%20%C3%A4ndring%20i%20f%C3%B6reskrifterna%2001FS%202001%20138%20om%20sj%C3%B6trafiken%20m.m..pdf>
[1950:595]: <https://data.riksdagen.se/dokument/sfs-1950-595.html>
[1950:596]: <https://data.riksdagen.se/dokument/sfs-1950-596.html>
[1957:297]: <https://data.riksdagen.se/dokument/sfs-1957-297.html>
[1961:568]: <https://data.riksdagen.se/dokument/sfs-1961-568.html>
[1964:822]: <https://data.riksdagen.se/dokument/sfs-1964-822.html>
[1966:374]: <https://data.riksdagen.se/dokument/sfs-1966-374.html>
[1967:284]: <https://data.riksdagen.se/dokument/sfs-1967-284.html>
[1982:821]: <https://data.riksdagen.se/dokument/sfs-1982-821.html>
[1982:923]: <https://data.riksdagen.se/dokument/sfs-1982-923.html>
[1983:291]: <https://data.riksdagen.se/dokument/sfs-1983-291.html>
[1983:788]: <https://data.riksdagen.se/dokument/sfs-1983-788.html>
[1985:426]: <https://data.riksdagen.se/dokument/sfs-1985-426.html>
[1985:835]: <https://data.riksdagen.se/dokument/sfs-1985-835.html>
[1986:171]: <https://data.riksdagen.se/dokument/sfs-1986-171.html>
[1986:300]: <https://data.riksdagen.se/dokument/sfs-1986-300.html>
[1987:10]: <https://data.riksdagen.se/dokument/sfs-1987-10.html>
[1987:259]: <https://data.riksdagen.se/dokument/sfs-1987-259.html>
[1987:905]: <https://data.riksdagen.se/dokument/sfs-1987-905.html>
[1988:1145]: <https://data.riksdagen.se/dokument/sfs-1988-1145.html>
[1990:1334]: <https://data.riksdagen.se/dokument/sfs-1990-1334.html>
[1990:217]: <https://data.riksdagen.se/dokument/sfs-1990-217.html>
[1993:1053]: <https://data.riksdagen.se/dokument/sfs-1993-1053.html>
[1993:787]: <https://data.riksdagen.se/dokument/sfs-1993-787.html>
[1996:67]: <https://data.riksdagen.se/dokument/sfs-1996-67.html>
[1998:1276]: <https://data.riksdagen.se/dokument/sfs-1998-1276.html>
[1998:1388]: <https://data.riksdagen.se/dokument/sfs-1998-1388.html>
[1998:490]: <https://data.riksdagen.se/dokument/sfs-1998-490.html>
[1998:808]: <https://data.riksdagen.se/dokument/sfs-1998-808.html>
[1998:811]: <https://data.riksdagen.se/dokument/sfs-1998-811.html>
[1998:941]: <https://data.riksdagen.se/dokument/sfs-1998-941.html>
[2006:263]: <https://data.riksdagen.se/dokument/sfs-2006-263.html>
[2006:311]: <https://data.riksdagen.se/dokument/sfs-2006-311.html>
[2007:231]: <https://data.riksdagen.se/dokument/sfs-2007-231.html>
[2008:245]: <https://data.riksdagen.se/dokument/sfs-2008-245.html>
[2010:1011]: <https://data.riksdagen.se/dokument/sfs-2010-1011.html>
[2010:1075]: <https://data.riksdagen.se/dokument/sfs-2010-1075.html>
[2010:305]: <https://data.riksdagen.se/dokument/sfs-2010-305.html>
[2010:500]: <https://data.riksdagen.se/dokument/sfs-2010-500.html>
[2010:523]: <https://data.riksdagen.se/dokument/sfs-2010-523.html>
[2010:770]: <https://data.riksdagen.se/dokument/sfs-2010-770.html>
[2010:900]: <https://data.riksdagen.se/dokument/sfs-2010-900.html>
[2012:210]: <https://data.riksdagen.se/dokument/sfs-2012-210.html>
[2012:211]: <https://data.riksdagen.se/dokument/sfs-2012-211.html>
[2012:238]: <https://data.riksdagen.se/dokument/sfs-2012-238.html>
[2013:251]: <https://data.riksdagen.se/dokument/sfs-2013-251.html>
[2017:1272]: <https://data.riksdagen.se/dokument/sfs-2017-1272.html>
[2026:408]: <https://data.riksdagen.se/dokument/sfs-2026-408.html>
