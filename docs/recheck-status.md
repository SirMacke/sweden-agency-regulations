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

| Slice | Content | Rows | State at 16:50 |
|---|---|---:|---|
| PA, PK | Published findings with a proposed change | 56 | settled: 28 stay, 23 go, 4 quotes to fix, 1 to the misprint list |
| M1, M2, M3 | New municipal (H1–H4) | 151 | settled |
| C2, C3 | New county (G3, Östergötland, Gotland) | 71 | settled |
| C4 | Örebro, Västmanland | 57 | one reader left |
| C1 | Jönköping, Halland, image-only agency texts, SKOLFS | 35 | both reading |
| C5, C6 | Dalarna; Jämtland, Norrbotten (G5) | 135 | both reading; G5 quotes are standard wordings and must be replaced by the printed words |

Settled so far among new rows: 160 to publish (13 of them after a correction), 20 misprints, 28 on hold, 6 `basis_clause`, 8 dropped.

**Lesson from Dorotea:** the council replaced its waste rules on 7 December 2026 while the website still showed the old text. Check
the late-2026 council minutes for every municipality before publishing, and for the published municipal findings in January.

## To do before anything can be published

1. Finish the open slices above, settle disagreements, and clear the rows on hold.
2. Correct `build/sfs_index.json`: 2020:614 4 kap. 8 § and 3 kap. 15 § have no wording in force until 1 January 2028, and 4 kap. 5 §
   none until 1 January 2027.
3. Prove the accepted findings in Lean, one build at a time.
4. Max approves the changes to the page and the release.
5. New Year, from `jan2027.md`: P2-STAFS-S1 and P2-SISFS-1 fall away on 1 January 2027. P2-MCFFS-3, BFS-1, BFS-2, P2-EIFS-1 and
   P2-SvKFS-1 need new sources or notes. P2-SJVFS-129 and -131 are unknown. SOS-18 lapses on 1 March 2027. KBVFS 2026:1 23 § can
   become a finding on 1 January. The leads must be read again after New Year, because an agency can amend its rules before then.
6. Add EIFS 2026:8 to the corpus: `tools/fetch_eifs.py` skips it.

## Facts settled today

- SFS 2012:232 and SFS 2006:813 were read in saved copies of the print. 2012:232 only repeals 1990:1183. 2006:813 ends with "Genom
  förordningen upphävs livsmedelsförordningen (1971:807)". Neither has a transitional clause that redirects references.
- Still not opened: SFS 2015:1051 and 2002:472. rkrattsdb.gov.se did not answer from this server on 25 December.
