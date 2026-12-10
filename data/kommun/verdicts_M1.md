# M1 — independent second review (2026-12-10)

Internal verdicts only. No network access or contacts during review. IDs are the 1-based row order of candidate_keys_M1.csv, which agrees exactly with print_check_M1.csv (including three additional keys). All 79 keys matched their per-municipality verified rows. No committed data changed.

## Counts

| Verdict | High | Medium | Low | Total |
|---|---:|---:|---:|---:|
| Keep | 3 | 52 | 0 | 55 |
| Drop | 1 | 13 | 10 | 24 |
| Reclass | 0 | 0 | 0 | 0 |
| **Total** | **4** | **65** | **10** | **79** |

| Result | Count |
|---|---:|
| Confirmed live | 48 |
| Confirmed legacy | 0 |
| Typos | 7 |
| HELD (CSV drop/unverified, not a finding or redirect) | 18 |
| Historical / retained transitional application | 5 |
| Misread (correct amendment attribution) | 1 |

These are conservative second-review recommendations, not the final published counts. If the coordinator establishes that Sigtuna and Sundbyberg utility publication is sufficient or obtains the municipal-source chain, their five held keys are independently supported by the PDFs (four live, one typo).

## Material challenges to the first pass

- **Botkyrka — 1, 2, 3, 4, 79.** Municipal page really links the 2025 PDF and says it was updated 2026-11-19, but **PDF p.19 has a highlighted literal “xxxx-xx-xx” as commencement**; no council adoption date. See [fresh render](botkyrka-avfall-19.png). The 2026 PDF siblings for Haninge, Huddinge, Nynäshamn and Salem fill in their effective dates. Their replacement language names all five SRV municipalities, but each municipality adopts its own rules: it does not establish the effective date or actual new regulation for Botkyrka. The four would-be confirmed keys are held unverified, and key 3 remains excluded as historical independently. Find final Botkyrka council-adopted text; don't infer that an undated draft is current or that the other municipalities' decisions supersede it.
- **Moved to MB — 6, 8, 22, 26, 38, 44, 69, 70, 75.** HELD, as directed by the M0 Opus decision: no confirmed or redirected count. See redirect analysis below.
- **Municipal utility listing only — 43, 52–55.** Sigtuna and Sundbyberg have dated, council-adopted documents on their municipal utilities' current sites. The saved municipal-domain pages do not establish the link to these documents or utility listings, unlike Norrtälje's municipal forfattningssamling, which explicitly links NVAA's listing. Under the strict municipality-own-page requirement, hold until the municipality-to-utility publication chain is verified; no evidence of actual repeal or replacement was found. If acceptable as authorized official publishers, these keys should be restored (43,52,54,55 live; 53 typo).
- **Key 58 (Tyresö)** is a real printed wrong-base-number typo (2025:15 → 2020:614). The underlying old §5a definition moved to MB, however; don't publish that as an additional confirmed stale reference or advise simply changing the number. Key 37 (Österåker) likewise proves the wrong number, not that the old §4 definition is correct after 2026:678.
- **Key 27 (Nykvarn)** is a delegation recital predating national repeal, but the municipal regulation was revised as recently as December 2022 and still explicitly cites 2011:927; keep medium as M0-13, not legacy. Key 29's operative sorting-annex definition is separate.
- **Keys 56/57 (Täby)** are two genuinely distinct references in the same definition: an act-only explanatory parenthesis and explicit §13 in the next paragraph, not duplicate extraction. The parent rule incorporates the definitions annex and the April 2026 revision concerns §85 alone.
- **Keys 3, 13, 17, 32, 41** (2000:208) are historical/limited per M0-11. **71** is a correct amendment attribution (not a typo).
- **Key 78 (Solna)** is a printed 1981:372 (employment-law amendment); 1981:1372 was the reprint of the old food ordinance. Corrected number is probable, not explicit; don't portray it as the currently valid successor. Key 77 independently covers the repealed 1971:807.

## Redirect decisions

- **1998:811 §3**: “Om det i en lag eller någon annan författning hänvisas till bestämmelser som har ersatts genom bestämmelser i miljöbalken eller i denna lag, skall i stället de nya bestämmelserna tillämpas.” This does cover municipal författningar on its face; its temporal application beyond the 1999 introduction is unresolved. By 2026:678, 2020:614 5 kap. 18 § and 1 kap. 5 a § were removed, with corresponding rules in MB 15 kap. 27 § and 15 kap. 5 § point 26 through 2026:507. The 2026:507 transition protects pre-July cases and specific old dispensations/plans; 2026:678 does not generally redirect references. Hold exactly as M0-16/25/26 (and note the underlying clause in M1-58). No automatic transfer claimed.
- **2025:820** replaces chapters 3 and 4 of 2020:614 effective 2025-10-01 (exceptions for other paragraphs). Its p.3: “De upphävda 3 och 4 kap. gäller fortfarande för ärenden som har inletts före ikraftträdandet.” P.2 similarly saves specified dispensations until 2027. These are not general reference substitutions. The old 3:4a subject is now 3:9, 3:11a subject now 3:8 last paragraph; textilavfall old 3:3a now 3:2/16; municipal restrictions old 3:1e now 4:14. These replacements are in the ordinance, not moved to MB by 2026:507, so the M0 hold does not extend to them. See M0-23/24. Checked original 2020:614 transition and later amendment transitions including 2026:678, not just index status.
- **2014:1075** repealed by 2022:1276 p.2 (2023-01-01), p.3 recharacterizes specific permits issued under §46 as approvals under §56; not a general redirect for consumers' definitions/sorting. Current definition is at §16. Same M0-01/03.
- **2018:1462** repealed by 2022:1274 p.2(a); limited staged applicability and expired collection transitions, no general substitution. Same M0-07.
- **2000:208** repeal 2021:750 p.2 retains rule for lamps manufactured before 2023; follow M0-11 final (local amendment metadata confirms repeal; precise transition supported by M0 Opus, no original repeal text on disk).
- **2011:927** original 2020:614 p.2 repeals it from 2020-08-01; other original provisions only stage application. Replacement by another ordinance, not generally redirected by 1998:811 §3 (M0-13).
- **1990:1183** repeal 2012:232, no successor to direct a cross-reference to (M0-15/17 final). Original repeal instrument not locally available; medium.
- **1971:511 / 1971:807** repeal 2006:804 / 2006:813 from 2006-07-01. 2006:804 p.2–7 protect specified existing approvals, decisions, pending matters and short-lived fees, not general references. Local 2006:813 transition file starts with 2008:64, not the original 2006 commencement provision; check original on next authorized source review before publication. Current market rules still govern ongoing sales, so these are live, not legacy.
- **1996:67** 2026:408 p.2 repeals from 2026-06-01, p.3 transfers existing individual permissions/rights, not references in municipal regulations.

Primary local evidence: build/sfs_index.json; /home/t3/src/sweden-law/laws.csv; data/amendments.csv in that clone; 1998/811/3.md; 1998/808/overgang.md and kap-15/5.md and 27.md; 2020/614/overgang.md and relevant chapter files; 2022/1276/overgang.md; 2022/1274/overgang.md; 2006/804/overgang.md; 2006/813/overgang.md; 2026/408/overgang.md. Precedent data/kommun/verdicts_M0.csv and opus_check_M0.md.

## Document currency and dates

I independently matched each selected source URL (or leaf under URL decoding) in its locally saved listing HTML, including Sitevision embedded file inventories for Nynäshamn and Solna; Håbo's double-escaped link is a JavaScript popup link explicitly marked from 2026-01-01. A listing is evidence of publication, not proof of absence of any later amendment. PDF date evidence overrides many incorrectly “unknown” fields in dates_M1.csv. Dates below are decision/revision dates (when recoverable from the document), then effective dates. Where exact original publication/adoption dates are absent or illegible, I neither invent dates nor use download timestamps as commencement.

| Municipality, document | Adoption / revision | In force from | Current source check |
|---|---|---|---|
| Botkyrka waste | absent | placeholder xxxx-xx-xx | Municipal listing links draft-looking PDF; hold |
| Danderyd waste | KF latest update 2025-12-01 §139, KS 2025/0312 | 2026-01-01, other clauses have 2026-02-01 and 2026-09-07 exceptions | Municipal regulations list |
| Ekerö waste | 2026-08-25 §78 | 2026-10-01; replaces 2024 | Municipal waste page |
| Håbo waste | decision not printed, document dated 2026-01-01, KS 2025/01212 | 2026-01-01 | municipal page expressly from 2026-01-01 |
| Haninge waste | adoption date not printed | 2026-02-16 | Municipal page links SRV PDF explicitly |
| Huddinge waste | adoption date not printed | 2026-02-02 | Municipal listing links HKF 4400 |
| Järfälla market | 2026-02-16 | 2026-03-01 | Municipal regulations list |
| Järfälla waste | decision day not printed | 2023-12-08 | municipal page labels “nuvarande” |
| Knivsta waste | 2025-11-27 | 2026-01-01 to at most 2029-12-31 | Municipal collection |
| Nacka waste | 2024-06-17 | 2024-06-17 | Municipal styrdokument |
| Norrtälje waste | KF adoption stated, date not shown | 2025-07-20 | Municipal collection links NVAA listing; latter expressly says current from date |
| Nykvarn waste | 2017-12-14 §121; 2021-12-16 §157; **2022-12-15 §169** | original 2018-06-01; latest revision date per current file | Municipal collection explicitly links 2022-12-15 version |
| Nynäshamn waste | adoption date not printed | 2026-01-01 | Municipal collection embedded PDF link |
| Österåker order | 2025-06-16 §4:10 | upon county publication; exact day absent | ÖFS 2025:15 replaces 2025:9, on current list |
| Österåker market | 2012-06-18 §108 | 4 weeks after county printing; printing day absent | ÖFS 2012:20 on current list |
| Österåker waste | 2024-06-17 §4:10 | 2024-08-01 | ÖFS 2024:15 on current list |
| Salem waste | adoption date not printed | 2026-02-19 | Municipal current regulations list |
| Sigtuna waste | 2024-03-21 §25 | 2024-03-21 | Utility current listing only; municipal chain missing |
| Södertälje waste | 2023-12-18 | 2024-01-01 | Municipal collection |
| Solna waste | 2025-02-17 §21 | 2025-02-17 | Municipal page also has 2027 consultation draft, not enacted replacement |
| Solna order | 2023-01-30 §11, supplemented 2025-03-31 §64 | after county approval; exact day absent | Municipal collection embedded current link |
| Solna market | 1996-03-25 §66 | 1996-05-03, day after print of 01FS 1996:99 | Municipal collection embedded link; omtryck gives consolidated wording |
| Sundbyberg waste | 2024-06-17 | 2024-08-01 | Utility current listing only; municipality's collection names company but no link to waste rules |
| Täby waste definitions annex | main rule 2024-02-05, amended 2026-04-27 §60 | main 2024-03-01; amendment §85 only 2026-05-01 | Municipal collection separately links definitions and revised main PDF |
| Tyresö waste | 2025-09-25 | 2026-01-01 | Municipal current waste page |
| Upplands-Bro waste | 2020-06-10, revision 2024-04-24 | 2024-05-01 | Municipal collection |
| Upplands-Bro market | printed cover corrupt even in raster, exact decision uncertain | 1996-01-01 per final provision | Municipal collection current link; [fresh cover render](upplands-bro-torg-1.png), substantive pages legible |
| Upplands Väsby waste | 2023-12-11 | 2024-01-01, tillsvidare | Municipal current list |
| Vallentuna order | 1996-02-05 §7; latest 2026-04-27 §80 | county approval stated; exact date absent | municipal current listing |
| Värmdö waste | 2026-02-11 §13 | 2026-03-01 | Municipal page and collection |
| Värmdö market | 1996-01-31 §5 | upon county publication, printed 1996-04-18 (01FS 1996:88) | Municipal collection current link |
| Vaxholm waste | 2026-05-25 | 2026-05-29 | Municipal collection |

Where exact date is missing but a current municipal listing and a past commencement or dated adopted text independently establish currency, keep at medium as appropriate; no blanket assertion that every exact adoption date has been proved.

## Print and live/legacy check

- Independently opened the raw PDFs with bundled PDFium, checked SHA-256 against each print_check row and pdfs_M1 entry, matched the whitespace-normalized printed quote on the cited PDF page, and visually reviewed saved seven contact sheets plus Botkyrka p.8 (extra key 79) and the new p.19 rendering. All 79 SFS references are physically printed; key 71 is a correct amendment note, not a target error. Botkyrka key 1 and 79 are specifically in §6 A, not §7 (two-column text mixing).
- No solely current-law/information-list item among the 79: the annex references are in operative definitions or sorting instructions (Södertälje 45/46 are supporting footnotes to sorting instructions). SRV introductory informational listing on PDF p.2 is explicitly outside the council decision but none of these keys occurs there. The market provisions are ongoing local order regulations with their own ordningslagen authority; their subject is not an ended national scheme.
- The first-pass coverage gaps are unchanged: Lidingö both, Vallentuna waste, Sigtuna order, Sundbyberg order; no claim that these are zero findings. Värmdö image-only harbour is outside the 79.

## Required Opus/coordinator checks

All medium and low confidence items and every drop per brief. Prioritize:
1. Botkyrka 1–4,79: final approved regulation, not highlighted placeholder.
2. 6,8,22,26,38,44,69,70,75: M0 legal hold; 58 underlying provision also held.
3. 43,52–55: own-domain publication chain or decision to accept municipal utility as official publisher.
4. 35,64,72: 2012:232 original repeal text; 66,74,77: 2006:813 original repeal/transition. 3,13,17,32,41: M0-11 limited application.
5. 27/29 Nykvarn current version, 7 Danderyd fragment, 56/57 Täby separate references, 64–66 Upplands-Bro cover corruption, and 34/50/68 exact effective-date proof if required. 37/58/78 typo wording; 71 correct amendment note.

High keeps only: 19,37,60. Every other keep is medium and requires the Opus check under the brief. CSV verdicts have row-level source links.
