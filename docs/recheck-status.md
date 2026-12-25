# Recheck of 25 December 2026: status and next step

Everything here is on the branch `audit/dec25-recheck`. The public page, the releases and `main` are unchanged. Nothing is
scheduled, and no crawl runs without an agent.

## Finished

| Part | Result | Files in `data/recheck/` |
|---|---|---|
| First fresh check of the 1,003 published findings | 56 proposed changes | `A1`–`A4`, `B1`–`B3`, `proposals.csv` |
| Review of the 54 most cited old acts | no clause points the references to law in force | `law.csv`, `law.md` |
| Held municipal candidates, 1,049 rows | 130 likely findings, 21 misprints | `H1`–`H4` |
| Law changes around 1 January 2027 | 48 regulations go out of date unless amended first; seven rows for published findings to update | `jan2027.md`, `jan2027_*.csv` |
| Unread county texts, nine counties and Kalmar | 61 likely findings, 12 misprints | `G1`, `G2`, `G3` |
| Agency texts that exist only as images | 5 likely findings, 1 misprint | `G6` |
| SKOLFS | one text ready for a print check; the collection stays "not audited" | `S1` |

## Rules proposed for Max

1. **Counting.** One finding per provision and cited act, as in the agency register. The same act in the main text and in an
   annex gives two findings, because both places need correcting. The same act twice in one provision gives one.
   Effect on the 17 municipal documents with repeated acts: K-2584-3, K-2584-4 and K-1382-3 go (already proposed), and
   K-0160-2 (Täby) and the four Båstad rows K-1278-3 to -6 need a look at which provision each belongs to. The others stay.
2. **D5** (does 3 § lagen (1998:811) reach law moved into miljöbalken after 1999?): keep these rows held. See `law.md`.
3. **"Med stöd av".** A clause that only names the basis of the regulation is shown separately, as in the agency register, unless the
   law was clearly gone when the regulation was adopted (K-1060-6 Olofström: 2011:927, re-adopted in 2025). For 3 kap. 1 e §
   avfallsförordningen even a decision after 1 October 2025 may be correct, since SFS 2025:820 point 3 keeps the old chapter for
   "ärenden som har inletts före ikraftträdandet". Effect on published findings:
   - 15 move: K-0684-1, K-0685-2, K-0760-1, K-0880-2, K-0885-2, K-1060-3, K-1261-1, K-1262-1, K-1263-1, K-1264-1, K-1265-1, K-1293-1,
     K-1315-1, K-1383-1, K-1487-1.
   - 9 stay with another quote, given in `B2.csv` and `B3.csv`: K-0140-1, K-0617-4, K-0665-1, K-0683-2, K-0860-1, K-0861-1, K-0884-1,
     K-1382-2, K-2584-1.
   - New candidates of this kind are marked `basis_clause` in `settled.csv`.

## Second readers

Two fresh readers per slice, blind to all verdicts: [second-reader-brief.md](second-reader-brief.md). Slices are in
`second_<SLICE>.csv`, results in `second_<SLICE>_<a|b>.csv`. `compare_second.py` joins them in `second_result.csv` (not committed;
run it again). The decision per row, with the reason, is in **`settled.csv`**. The 13 EU items are kept in a private folder.

**All slices are read and settled.** (State at 17:30 on 25 December 2026.)

| Slice | Content | Rows |
|---|---|---:|
| PA, PK | Published findings with a proposed change | 56 |
| M1, M2, M3 | New municipal (H1–H4) | 151 |
| C1 | Jönköping, Halland, image-only agency texts, SKOLFS | 35 |
| C2, C3 | Östergötland, Gotland (G3) | 71 |
| C4 | Örebro, Västmanland (G4) | 57 |
| C5, C6 | Dalarna; Jämtland, Norrbotten (G5) | 135 |
| L1 | Late leads from the extra searches | 57 |
| W | Water decisions in Dalarna and Norrbotten, 57 documents | 2 |

Published findings: 28 stay, 23 go, 4 quotes to fix, 1 to the misprint list.

| New rows | Agency and county | Municipal | Total |
|---|---:|---:|---:|
| Ready to publish | 284 | 95 | 379 |
| Ready after a correction given in `settled.csv` | 17 | 6 | 23 |
| Misprint list | 27 | 14 | 41 |
| Shown as a basis clause (rule 3) | 0 | 6 | 6 |
| On hold | 20 | 24 | 44 |
| Dropped | 7 | 8 | 15 |

If Max approves everything, including rule 3, the page goes from 429 to 715 agency and county findings (−15, +301) and from 574
to 651 municipal findings (−9, −15 moved to basis clauses, +101). Misprints go from 50 to 77 and from 88 to 103.

Rows on hold, and what would release them:

| Rows | What is missing |
|---|---|
| Sydnärke: Hallsberg, Laxå, Lekeberg, Askersund (8) | Were the rules replaced on 1 January 2027? Look in January. |
| Sollefteå (5), Linköping (2), Trosa (1) | Someone must open the PDF in a browser. robots.txt or redirects stop this server. |
| Arvika (4) | The rules exist only as a web page. |
| Fagersta (2), Botkyrka (1), Gislaved (1) | The council decision, or which text is the current one. |
| 1985:836 in Jönköping and Jämtland (4) | The printed closing clauses of SFS 1998:947. |
| 1983:788 in Jönköping (1); LMVFS 1994:4 (2) | The printed closing clauses of SFS 1998:1388 and SFS 2002:472. |
| 22FS 1982:10 (2) | Amendment 22FS 1983:4. |
| 18FS 2011:19 and 2015:12 (2) | Rule 2 (D5) above: held by choice. |
| 25FS 2026:9 (1) | It prints that it expires the day before it starts. Only the county board can settle that. |
| SKOLFS 2024:317 (1) | The PDF. |
| 21FS 1983:25, 21FS 1983:26, XLK 1976:33 (3) | Have the newer rules for the same place replaced them? Only the county board in Gävleborg can say. |
| Two water court judgments from 1966, Dalarna (2) | Sunnansjö: the operative part. Nyhammar Stakheden: did 20FS 2020:5 replace it? |
| Y LK 1974:59 and 1974:62 (2) | What 22FS 1988:16 left in force, and the amendment Y LK 1974:115. |

**Lesson from Dorotea:** the council replaced its waste rules on 7 December 2026 while the website still showed the old text. Check
the late-2026 council minutes for every municipality before publishing, and for the published municipal findings in January.

## To do before anything can be published

1. Max decides on the rules and on the additions and removals. Then clear the rows on hold where that is possible.
2. Correct `build/sfs_index.json`: 2020:614 4 kap. 8 § and 3 kap. 15 § have no wording in force until 1 January 2028, and 4 kap. 5 §
   none until 1 January 2027. The full list of 112 such sections is in `no_wording_today.csv`.
3. Prove the accepted findings in Lean, one build at a time.
4. Max approves the changes to the page and the release.
5. New Year, from `jan2027.md`: P2-STAFS-S1 and P2-SISFS-1 fall away on 1 January 2027. P2-MCFFS-3, BFS-1, BFS-2, P2-EIFS-1 and
   P2-SvKFS-1 need new sources or notes. P2-SJVFS-129 and -131 are unknown. SOS-18 lapses on 1 March 2027. KBVFS 2026:1 23 § can
   become a finding on 1 January. The leads must be read again after New Year, because an agency can amend its rules before then.
6. Add EIFS 2026:8 to the corpus: `tools/fetch_eifs.py` skips it.
7. Before publishing G4-047 (19FS 1989:33), name both boards: Västmanland and Kopparberg decided it together.

## Extra searches: 57 leads, all read

All three searches have run. Nothing is queued or running. The leads are in `late_leads.csv`. Two blind readers
have read all 57 (slice L1): 47 are ready, 5 on hold, 5 dropped. They are in the numbers above.

- **Law sections with no wording in force today:** 112, in `no_wording_today.csv` (law snapshot of 28 October 2026).
  `build/sfs_index.json` marks all of them as in force. Matched against 45,744 saved citations they gave three leads: NFS 2020:7,
  Karlshamn and Sölvesborg.
- **Old citation form**, "förordningen den 1 december 1961 (nr 568) om brandfarliga varor": the ordinary search does not read it.
  `scan_old_form.py` went through 11,509 saved texts and gave 54 leads, all to 1961:568: Gävleborg 27, Stockholm 15, Västernorrland 9 and
  Uppsala 3. The county lists they came from count them as in force, but that must be checked again.
  The 872 municipal texts were searched the same way: no hits (Klippan and Lund cite ordningslagen correctly).
- **Published regulations that print their own end date:** 264 checked by pattern. No new case found. SJVFS 2000:71 and SJVFS 2015:40 have expired, and
  their findings are already on the removal list. In SJVFS 2007:42 the date concerns only the amendment SJVFS 2008:50.

## Are the county rules still in force?

The late leads showed that **neither the county list nor the national register is reliable alone**: both still list 21FS 1979:25 and
1979:28, repealed in 2022. So the 226 county regulations behind the published findings that stay and the new ones that are ready were searched
for in 7,282 saved texts, by number (`check_county_repeals.py`) and by decision date (`check_county_repeals_by_date.py`). No later
regulation repeals the part we cite. 04FS 1989:22 has lost points 2, 3 and 4, and 18FS 1982:21 has lost Fanthyttan and Mårdshyttan; the findings
concern other parts.

Limits: the date was found for only 117 of the 226, a repeal that names only the area is not caught, and regulations from after
10 December 2026 are mostly not saved. Before publishing, look through each county's newest issues once more.

## The 57 water decisions: nothing to publish

31 from Dalarna and 26 from Norrbotten, listed in `second_W.csv`. Two blind readers agree on every document: 55 have no finding, two are on hold.
22 of the 55 (Norrbotten 1973–1982) rest on one legal reading: 2 § hälsovårdsstadgan (1958:663) was redirected to hälsoskyddslagen (1982:1080
p. 4) and from there to miljöbalken (3 § lagen 1998:811). The clause was read in the bill (prop. 1981/82:219), not in the printed act.
If that reading is ever rejected, those 22 need a new look. No published or new finding cites these acts.

## Not read

28 older texts in Östergötland, Gotland and Kalmar and 11 in
Jönköping and Halland that mostly exist only at the county boards, Kalmar's 85 boat-traffic rules, 18 SKVFS issues from 2026,
59 amending acts, and SKOLFS.

## Facts settled today

- SFS 2012:232 and SFS 2006:813 were read in saved copies of the print. 2012:232 only repeals 1990:1183. 2006:813 ends with "Genom
  förordningen upphävs livsmedelsförordningen (1971:807)". Neither has a transitional clause that redirects references.
- SFS 2006:311 and SFS 1998:941 were read in saved official prints: commencement and repeal only, no clause on references.
- Still not opened: SFS 2015:1051, 2002:472, 1998:947 and 1998:1388. rkrattsdb.gov.se did not answer from this server on 25 December.
