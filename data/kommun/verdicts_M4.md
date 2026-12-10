# M4 adversarial second review (2026-12-10)

Scope: all 86 keys, bijectively joined by municipality, regulation, SFS, chapter and paragraph, retaining print_check IDs. No publication approval and no new web requests.

| Verdict | High | Medium | Low | Total |
|---|---:|---:|---:|---:|
| Keep | 6 | 59 | 0 | 65 |
| Drop | 4 | 13 | 0 | 17 |
| Reclass | 0 | 4 | 0 | 4 |
| Total | 10 | 76 | 0 | 86 |

Final statuses: **57 confirmed live**, **12 typos** (2 information-only), **12 unverified/held**, 4 historical/non-operative, 1 superseded; no legacy and no redirected. The four proposed Båstad reclasses are the only increase in operative confirmed count over first pass (53); Opus must check the interpretation before release. Separate M3-chain results in M3-chain-verdicts.csv and M3-chain-verdicts.md.

## Print and currency

- All 86 raw PDF hashes independently recomputed and matched, all print results yes. Candidate keys and verified rows match 1:1; saved native text on each reported PDF page contains the SFS number or the actual named-reference quotation. Checked the six high-confidence typo pages visually (typo-visual-check.png); use the individual print images for full size. No attempt to retrieve blocked documents or to treat missing regulations as zero findings.
- Used municipal collection/official linked provider, manifest, dates and raw text together. Gotland (cover May 2026/body February 2026), Karlshamn (cover 2024/body 2022), Kävlinge (November 2026 adoption, October effect) and Skurup (February 2026 adoption, January effect) differ in printed dates, but all dates have passed. Deferred Borgholm/Bromölla collection and Skurup §56 requirements do not affect the reviewed references. Older market texts accepted at medium where directly listed and no evidence of a competing revision (M0b-32).
- NÅRAB common 2026 regulation (§147: 2026-01-01) and specific municipal links for Örkelljunga, Klippan and Perstorp meet the publication-chain requirement; individual adoption dates not independently established, medium. Sysav Lomma/Svedala and NSR Bjuv have documented municipal→operator links and printed commencement. Hörby is a municipal-published joint text; this does not clear the Höör block.
- **29/30 Olofström:** 2014 PDF explicitly an extract of former general order, 2024 KF §19 consolidated text supersedes 2022 order and contains the market identification rule in §21. Keep 29, drop 30 as superseded, not two separate findings.
- Missing coverage: Karlskrona verification challenge, Staffanstorp/Höör robots disallow, Vellinge current waste, Östra Göinge order/market, Lomma order/market/harbour, Perstorp order/market and the other source gaps documented in coverage. No circumventing blocks. Published candidates should not imply complete coverage.
- **39** refers to waste-plan review, not the adopted waste regulation in the combined Östra Göinge PDF. **50/54** are source amendment attributions, not operative citations. **55** is a genuinely obsolete packaging citation but appears in Tomelilla's introductory information expressly excluded from council adoption; retain exclusion (contrast an adopted annex such as M0 Bjurholm). **56/57** printed SFS errors in that same information-only introduction; keep as qualified non-operative typos, separately flagged; do not claim these are errors in adopted provisions. **48** Ronneby prints 2018:939 for 2018:1939, itself repealed by 2026:311; still one typo only. All other confirmed references are in ongoing regulatory schemes, including §1 enabling recitals and integral sorting annexes.

## Redirect and scope determinations

- **6/15/62/64/71 held on D5** (Borgholm/Gotland 5:18, Kävlinge/Lomma/Svedala 1:5a). 2026:678 repeals the cited provisions from 2026-07-01 and 2026:507 moves them into MB 15:27 and 15:5 p.26 respectively. 1998:811 §3 directs replacement where the old provisions “har ersatts genom bestämmelser i miljöbalken eller i denna lag”. Its temporal application to 2026 remains undecided; same as M0-16/25/26 and subsequent batches. Do not release.
- **76/77/78/86 Båstad: proposed reclass to live, medium.** Appendix A §1 cites 1979:596 §§18 first para and 1 third para for footway cleaning and owner definition, §7 cites §§24 second para and 23 for penalties and execution. The actual successor counterparts are 1998:814 §§2–3, 1, 14 and 12, respectively. 1998:811 §3 expressly limits its redirect to replacements in MB or 1998:811, not 1998:814. 1998:814 transition pt 3 preserves old local regulations: “Föreskrifter som gäller vid lagens ikraftträdande skall anses meddelade med stöd av motsvarande bestämmelser i lagen”; it does not say printed references are redirected. This supports a continuing local rule with obsolete citations, not a dead scheme. Opus should confirm the distinction and the inclusion of the appended street-cleaning regulation in municipal scope; old 1979:596 original section text unavailable locally, but Båstad's printed provisions specify the subjects and the counterpart texts match. This also supplies a concrete counterpart for the unresolved specific penalty question M3-88, without modifying that earlier verdict here. The generic renhållningslagen mention M3-89 is distinguishable.
- **79–85 Tomelilla:** 2025:820/2026:678 replaced or altered the text of 2020:614 §§3:2–5, 5:15, 4:8–9, but their numbers are present in build/sfs_index.json. No absent-number finding can be released under existing scope. 79–83 are information only (outside council adoption). 84/85 are operative §9 harbour reporting references, not information. 85 is particularly anomalous: replacement 4:8 is expressly deferred to 2028-01-01 in 2025:820 pt 1, whereas the structural SFS index labels it inForce. Do not infer confirmation or use it in Lean pending scope/index check; 84 cites a current number for a different legal subject. These are outside the D5 set.
- **13/14/45/46/47/59/60/61/63/65/68/69/70:** 2025:820 pts 1–3 replace chapters 3–4 from 2025-10-01, save specified dispensations and already-open proceedings (“De upphävda 3 och 4 kap. gäller fortfarande för ärenden som har inletts före ikraftträdandet”), not ongoing sorting or enabling rules. Former 3:4a/11a/3a/1e absent. Garden/park-waste 3:1e successor is 4:14 of same ordinance, not MB; no D5 hold. Same as M3-2/3/4/106 and M2-13.
- **2014:1075:** 2022:1276 transitions save §46 permits as §56 approvals, not definitions or current sorting instructions (M3-93). **2011:927:** 2020:614 transition pt 2 repeals without general redirect, not replacement by MB (M3-58). **2014:1073/1074** follow M0-05 and Opus M0-04: intermediates 2018:1462/1463 missing locally, but prior review established limited transitional provisions only. **1997:645** 2008:834 repeal, pt 2 saving earlier paid funds only. **1943:459** 2007:1150 pt 3 saves individual decisions, not general reference. **1998:514** 2011:1244 pt 21 saves old tax controls, not ongoing seller identification. **1971:511/807** 2006:804/813 repeal, no general redirect (2006:813 original transitions missing locally; M3-32). **1990:1183** repealed by 2012:232 without successor (Opus M0-15/17, repeal instrument not read locally). These are medium, not fresh independent proofs of the missing intermediate texts.

## Opus review queue

All drops, reclasses and medium keeps. Six high-confidence typo keeps only are nonmandatory.

- Reclass, medium: 76, 77, 78, 86 (priority).
- Drop, medium: 6, 15, 55, 62, 64, 71, 79–85 (D5, non-operative stale information, reused sections and 4:8 index discrepancy).
- Drop, high: 30, 39, 50, 54.
- Keep, medium: 3–4, 7–14, 17–29, 31–38, 40–48, 52–53, 56–61, 63, 65–70, 72–75. Priority: 48, 56/57, 66/67, 72/73, 74; version/adoption chain for shared waste texts.
- Keep, high: 1, 2, 5, 16, 49, 51.

The CSV is the authoritative per-key record. No tracked data edited.
