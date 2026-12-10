# Phase 1 checkpoint

Resume from here after an interruption. Update this file at each step.

Started 2026-12-09 20:25 UTC. Baseline 63% of the weekly limit (T3). Budget: 15 points; pause at about 12.

| Step | State |
|---|---|
| 1. Usage-log correction | done |
| 2. Toolchain and upstream clones (elan, lean-swedish-law, lexifina/sweden-law) | done: Lean 4.35.0 via elan in ~/.elan; clones in /home/t3/src; `lakefile.toml` pins SweLaw at 7f2ef8a; `tools/sfs_index.py` -> build/sfs_index.json; `tools/scan.py`; `AgencyLaw/Kernel.lean` (test proof built OK) |
| 3. Fetch current texts: BFS, FFFS, Socialstyrelsen | done: BFS 50, FFFS 69, SOS 101 (+3 not yet in force) regulations; tools/fetch_*.py re-create work/<COLL>/ |
| 4. Extract citations (numbered, named, paragraph level) | done: data/citations/{BFS,FFFS,SOS}.csv |
| 5. Check against SFS structure; classify context | done: candidates BFS 19, FFFS 31, SOS 27 (tools/candidates.py) |
| 6. Manual verification of candidates | BFS done -> data/findings.csv BFS-1..11 (2 live, 9 legacy); also BFS 2013:6/2013:7 ingress cites 'plan- och byggförordningen (2011:388)' (should be 2011:338), recorded in report only. FFFS, SOS verified by Opus subagents -> data/verified/*.csv; 42 confirmed findings in data/findings.csv |
| 7. Lean proofs reusing the lean-swedish-law kernel | done: AgencyLaw/F/{BFS,FFFS,SOS}.lean, 42 findings, `lake build` OK |
| 8. Swedish report | draft done: RAPPORT.md (tables from tools/report_tables.py) |

Note: the first negative Lean test (a false finding against SweLaw.S.y2017) grew to 43 GB and stalled the server. Max killed it at 23:39 UTC. Replacement: `AgencyLaw/Test.lean`, negative tests on a tiny stub catalogue (not imported by AgencyLaw.lean). Built and passing under the 16 GB cap Max chose (10 Dec); now imported by AgencyLaw.lean.

| 9. Printed-text check (Codex) | done: data/verified/print_check.csv, 36 yes / 11 no -> 10 findings withdrawn (BFS-4..11, FFFS-2, SOS-13); 32 confirmed, all proved (later: SOS-25 added, so 33 confirmed and 37 yes) |
