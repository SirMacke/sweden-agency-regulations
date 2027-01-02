# Brief: New Year check, 4 January 2027

Max approved the check and release v0.4.0 after it on 2 January 2027. He wants mainly **Claude Opus 5.6** (high effort) used for it.
He sees the result before anything on the live page changes. No contact with agencies, municipalities or anyone else.

Start from the review of 25 December on the branch `audit/dec25-recheck`:
[jan2027.md](https://github.com/SirMacke/sweden-agency-regulations/blob/audit/dec25-recheck/data/recheck/jan2027.md),
`jan2027_acts.csv` and `jan2027_leads.csv`. The leads were written before the turn of the year, so open every source again.

## Check

1. **Published entries.** P2-STAFS-S1 and P2-SISFS-1 are expected to fall away (STAFS 2026:6, SiSUVFS 2026:1). BFS-1 and BFS-2 need BFS 2026:24 as
   source, P2-MCFFS-3 needs MCFFS 2026:16, and P2-EIFS-1 and P2-SvKFS-1 need new notes. P2-SJVFS-129 and -131 are unknown (SJVFS 2026:21 and 2026:20).
2. **New candidates.** The 48 regulations with open leads, mostly to ellagen (1997:857) and LVU (1990:52); KBVFS 2026:1 23 §; and EIFS 2026:8, which
   `tools/fetch_eifs.py` skips. Leave out moved section numbers, legal-basis clauses and references to old decisions.
3. **Municipalities.** Ödeshög, Eskilstuna, Katrineholm, Alvesta, Kristianstad, Stenungsund and the Sydnärke group (Hallsberg, Laxå, Lekeberg, Askersund) may have
   new rules from 1 January. Then look for late-2026 council decisions behind the published municipal findings.
4. **New series and lists.** MTTAFS, DMYFS and new county lists of rules in force.
5. **Law index.** Update the law snapshot if a newer one exists. `build/sfs_index.json` marks 112 sections without current wording as in force
   (`no_wording_today.csv` on the same branch).

Every removal or new finding needs two independent readers who open the official text. Settle disagreements from the source.

## Then

1. Put the changes on a branch with Lean proofs, one build at a time under the 16 GB cap, and a draft PR.
2. Keep the page simple: no new menu items, boxes or small print. Show Max one before/after image only if the layout changes.
3. Report to Max in plain language: what goes, what is added, what stays on hold. **Wait for his yes before merging.**
4. After the merge, check the live page and publish v0.4.0. It also covers the December corrections and additions, so say that some
   findings were withdrawn.
