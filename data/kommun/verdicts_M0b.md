# M0b — independent second review, 2026-12-10

Six keys, offline only. I accept the supplied evidence rule for the browser-fetched official PDFs: the original PDF's recorded SHA-256 plus a match in its extracted text layer (no OCR) is sufficient for `found=yes`. No visual page renders or independently recomputed PDF hashes are claimed. The first-pass `unclear` print results can therefore become `yes` under this rule; that does **not** establish legal commencement.

| Verdict | High | Medium | Low | Total |
|---|---:|---:|---:|---:|
| Keep | 0 | 0 | 0 | 0 |
| Drop | 1 | 0 | 5 | 6 |
| Reclass | 0 | 0 | 0 | 0 |
| Total | 1 | 0 | 5 | 6 |

Five `drop/unverified` entries are **held**, not disproved. Four have substantively stale references and no identified redirect (M0-28/30/31/32), but the supplied waste editions have unresolved commencement. M0-29 has that problem and a separate unresolved redirect. M0-33 is a definite scanner misread. None is newly confirmed for publication. No legacy case is established. If the two waste editions are independently established as in force, the four ordinary stale keys can be restored to confirmed/live; M0-29 remains held pending the existing statutory question.

## Print evidence: 6 yes / 0 no / 0 unclear

I read the relevant physical pages directly in `incoming/kommun/{goteborg,arjeplog}/txt/`, using the form-feed page boundaries. Exact words, punctuation and SFS numbers match after normalizing layout whitespace; Göteborg's wide tables require reading the matching column rather than concatenating unrelated adjacent cells. The official PDF URLs and recorded SHA-256 values agree in the candidate, print-check and incoming PDF metadata.

| Key | Document | Page marker (physical PDF page) | Text layer finding |
|---|---|---|---|
| M0-28 | Göteborg waste | `5 (46)` (5) | Yes, one occurrence: “7 § förordningen (2018:1462) om producentansvar för förpackningar”. |
| M0-29 | Göteborg waste | `5 (46)` (5) | Yes, one occurrence: “1 kap. 5a§ avfallsförordning (2020:614)”. |
| M0-30 | Göteborg waste | `7 (46)` (7) | Yes, twice (2 § 9 a/b): “13 § förordningen (2014:1075) om producentansvar för elutrustning”. |
| M0-31 | Göteborg waste | `34 (46)`, `38 (46)` (34, 38) | Yes on both, in the respective sorting table cells: “Enligt förordningen (2014:1075) om producentansvar för elutrustning.” No change of characters; the line-oriented raw extract interleaves adjacent columns, so this is not a contiguous substring of the entire page. |
| M0-32 | Arjeplog waste | physical 2 (provision p. 1, per contents; no visible footer numeral in extracted page) | Yes: “Miljöbalken (1998:808) och avfallsförordningen (2011:927)”. |
| M0-33 | Arjeplog order | printed `1` (3) | Yes: “idrottsarrangemang (5 kap.). Lag (2009:101).” This is reproduced national legislation. |

## Currency: current official link vs established in-force edition

The browser retrieval on 10 December 2026 establishes that these were the documents publicly linked by the municipalities at that time. None of the supplied links, dates or hashes proves that a later decision has not amended the provision. There is no later municipal amendment in the supplied materials; no separate amendment history or promulgation decision was supplied for the two waste texts.

| Edition | Evidence and assessment |
|---|---|
| Göteborg waste | Cover and footers give Kommunfullmäktige 2026-02-26; officially linked as the 2026 rules. But section 9 point 1, p. 21, says “Dessa föreskrifter träder i kraft 2025-MM-DD då föreskrifter för avfallshantering för Göteborg Stad 2022-01-01 upphör att gälla.” The literal date placeholder even precedes the indicated decision year; 2022-01-01 identifies the older rules, not the new commencement. Strong evidence for the latest publicly presented edition, but cannot establish from this text that it has actually replaced the 2022 rules. The phased changes on p. 22 do not cover the reviewed definitions or table 2/3 references and do not resolve general commencement. Hold M0-28/29/30/31 until the council decision, promulgation, or an authoritative statement confirms this edition is in force. |
| Göteborg order (no key) | Cover: 2024-12-12 § 543, tills vidare; p. 13 explicit commencement 2025-01-01 and replacement of prior ordinance. Officially linked post-Länsstyrelsen-review version; sufficiently evidenced as current on these materials. |
| Arjeplog waste | Official link identifies the 2016 version, and appendix headings support that edition. No explicit KF adoption date. Physical p. 9 (contents p. 8) says “Dessa föreskrifter träder i kraft den xxxx-xx-xx då den tidigare upplagan av renhållningsordningen för Arjeplog kommun upphör att gälla.” A year label and an upload directory do not prove adoption or commencement. Hold M0-32 until council adoption/current status is substantiated. |
| Arjeplog order | Cover: originally established 1994-06-20, version 2.1 revised KF 2023-02-27 § 5, Dnr Ks 2020/75, “Tills vidare”, and currently linked. No exact revision commencement date is printed, but good evidence of the presently published in-force edition. M0-33 is misread regardless. |

**Policy recommendation:** An unknown *exact date* need not by itself block publication if an official current listing and adoption/version evidence establish the edition is in force (see M0's Malmö, Stockholm and Uppsala precedent). Here both waste texts affirmatively leave their replacement/commencement clauses unfinished. This is a stronger warning than a merely absent date. Under the strict second-review brief, use `unverified` until independent official evidence establishes their currency; do not call them `not_yet`, `superseded` or `historical` without evidence. In particular Göteborg's known decision date is not its commencement date. The stronger Göteborg evidence makes it a priority, easy potential four-key batch resolution, not automatic proof; if the coordinator accepts official publication alone despite the placeholders, the substantive verdicts for M0-28/30/31/32 would be confirmed/live at medium confidence, while M0-29 would still be held.

## Repeal and redirect questions

Checked `build/sfs_index.json` (2026-10-28 snapshot), `../src/sweden-law/laws.csv`, relevant local successor provisions and transition text, and `data/amendments.csv` in that law repository. The national status index and catalogue agree for the three repealed acts and the catalogue/amendment text establish the relevant dates. No local later national amendment restores these references.

| Keys | Substantive determination, independent of document currency |
|---|---|
| M0-28 | 2022:1274 pts 1–2 repeal 2018:1462 on 2023-01-01; pts 14–19 save specific old provisions/decisions under other predecessor acts, not 7 § of 2018:1462. No general redirect in the successor. Same repeal conclusion as M0-07. Operative definition, not information list. |
| M0-30/31 | 2022:1276 pts 1–2 repeal 2014:1075 on 2023-01-01. Pt 3: “Ett tillstånd som har meddelats enligt 46 § i den upphävda förordningen gäller fortfarande. Tillståndet ska anses vara ett godkännande enligt 56 § i denna förordning.” Only that permit is preserved/converted; neither a definition under 13 § nor the number-only sorting rules are redirected. The current definition is 16 §. Same reasoning as M0-01/03/14/19/27. |
| M0-32 | 2020:614 pts 1–2 repeal 2011:927 from 2020-08-01; pts 3–7 phase in specified rules rather than substituting all citations. No general redirect. The printed § 1 states applicable legislation, not historical legislation; see M0-13. |
| M0-29 | 2020:614 remains in force but 1 kap. 5 a § was removed on 2026-07-01 (2026:678), when 2026:507 placed the garden/park waste definition in MB 15 kap. 5 § pt 26. The specific transitional provisions of both amendments provide no general redirect, but 3 § 1998:811 says “Om det i en lag eller någon annan författning hänvisas till bestämmelser som har ersatts genom bestämmelser i miljöbalken eller i denna lag, skall i stället de nya bestämmelserna tillämpas.” The wording includes municipal regulations and has no express date limit; the introduction-act context suggests 1999. Follow the controlling Opus precedent M0-16/25/26: hold pending temporal-scope decision rather than assuming a stale reference or a redirect. The legal uncertainty alone would be medium confidence; additional unresolved municipal commencement lowers this to low. |
| M0-33 | The national ordningslagen (1993:1617) 1 kap. 1 § ends with precisely the same 2009:101 attribution. The amendment record shows 2009:101 amended that section effective 2009-04-01; the number is absent as a standalone act in the status index. It occurs in the reproduction of national law preceding Arjeplog's own § 1, not as a municipal rule's reference. `drop/misread`, high confidence. |

1998:811 § 3 does not by itself redirect M0-28/30/31/32: those cited acts were replaced by other ordinances rather than a shown direct replacement of the cited material by MB or the introduction act. No historical/specific savings clause applies to the reviewed provision's ordinary wording. Local post-snapshot national amendments to the successors do not change these conclusions. No network requests made.

## Items for Opus / coordinator

1. M0-28/30/31: verify Göteborg's actual promulgation/commencement and whether the 2026-02-26 edition supplants the 2022 edition, despite the contradictory placeholder. Three legally stale keys could be restored together once this is established.
2. M0-29: same municipal currency check; regardless, maintain the 1998:811 § 3 hold per M0-16/25/26 until the 2026 transfer question is decided.
3. M0-32: verify Arjeplog's currently operative adopted waste edition and commencement; the 2016-labelled text lacks an actual adoption date and contains an unfinished commencement clause. Restore only if it is the in-force text.
4. M0-33: check definite misread exclusion (all drops are reviewed under decision 17); no additional date evidence is needed to exclude this attribution.

The companion CSV preserves all six IDs and first-pass statuses/classes. No committed files changed.
