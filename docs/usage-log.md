# Usage log

Agent time and Claude usage per phase, for the report's cost comparison. Plan: Claude Max, USD 200 a month (stated by
Max). Budget for this project: at most 15% of the weekly limit per week.

Meter: `ssh eu-math-agents tail -1 /srv/oma/state/usage.tsv`. `week=` is the whole account's 7-day usage in %
(it includes Max's other work), sampled every 10 minutes at 1% resolution. A phase's usage is the change in
`week=` across it, so it can only be measured to about ±1 point.

| Phase | Date | Agent wall-clock | Weekly limit used | Model / effort | Notes |
|---|---|---|---|---|---|
| 0 | 2026-12-09 | 19:35–19:49 UTC (≈ 15 min) | under 1 percentage point (meter unchanged at 62% from 19:05 to 20:07 UTC) | Claude Opus 5.5, high, one agent, no subagents | ~160 HTTP requests to ~95 hosts; 18 regulations sampled |
| 1 | 2026-12-09 | 20:25–21:00 UTC (≈ 35 min; up to three subagents in parallel) | VM meter 62% → 64% (start → end, incl. follow-up); T3 reading pending (baseline 63%) | lead Claude Opus 5.5 (high); 3 Sonnet fetch subagents, 2 Opus verification subagents (high) | 220 regulations fetched; 77 candidates checked; 42 findings proved |

Wall-clock comes from shell timestamps. The workspace was created at 19:35:11 UTC (20:35 CET) and the last commit is in git.

## Meter readings

| Time (UTC) | Reading | Source | Note |
|---|---|---|---|
| 2026-12-09 19:05–20:07 | 62% | VM meter (`week=`), reported by Max's main thread | covers all of Phase 0 |
| 2026-12-09 20:17:50 | 32% | VM meter | **bad reading**, not a rescale: T3's Limits page showed 63% used at about the same time |
| 2026-12-09 ~20:40 | 63% used (37% left) | T3 Limits page (Max) | **Phase 1 baseline** |
| 2026-12-09 20:28:20 | 62% | VM meter | Phase 1 start |
| 2026-12-09 20:38:24 | 63% | VM meter | |
| 2026-12-09 20:48:34 | 63% | VM meter | no newer line at 20:57 |
| 2026-12-09 23:33:37 | 63% | VM meter | after Phase 1; the meter did not move (1% resolution), so confirm on T3 |
| 2026-12-09 23:44:08 | 64% | VM meter | after printed-text check (Codex), cap work and HSL fix |
| 2026-12-09 23:54:14 | 64% | VM meter | still the latest line at 00:05 UTC 10 Dec, after the Fable session: the meter has not sampled since; confirm on T3 |

The VM meter is unreliable at the moment. Its readings are still logged, but a jump or drop of more than 3 points
between two reads is treated as suspect. The T3 Limits page is the reference.

Phase 1 budget: hard ceiling 15 points (63% → 78%); target about 8, pause and report at an estimated 7 (Max, 9 Dec). Earlier rule was: pause at about 12 points
by its own estimate, or after 8 agent hours, whichever comes first.

## Codex usage

Max allowed his remaining ~5% of Codex (resets 10 Dec morning) for bulk work in this project. Model gpt-6.2-sol,
reasoning effort high.

| Date | Task | Notes |
|---|---|---|
| 2026-12-10 | check all 42 findings and 5 typos against the printed PDFs -> `data/verified/print_check.csv` | delegated via T3 `delegate_task`; 47 rows: 36 yes, 11 no (10 findings withdrawn); lead spot-checked FFFS 2024:8 |
| 2026-12-10 | public page data (`site/data/*.json`, `tools/build_site_data.py`), plain draft page, `tools/screenshot.py`; SOS-25 print check | delegated via T3 `delegate_task`; Codex allowance raised to 35% of its weekly limit (Max, 10 Dec) |

## Public page design

One Claude Fable 5.2 session (high effort), look and layout of `site/index.html` only, on 2026-12-10 (Max's rule: UI work only by Fable, one session). Data unchanged from Codex. Run: about 6.5 min, 125k tokens, 16 tool calls. Review images: `docs/review/site-2026-12-10-{light,dark}.png` (top 1,900 px of desktop and phone).

## Phase 2 (started 10 Dec, ~01:30 CET; Max approved overnight work)

| Date | Task | Agent | Notes |
|---|---|---|---|
| 2026-12-10 | batch 1: 10 collections fetched, scanned, verified, print-checked | Codex gpt-6.2-sol (high) | 8 done, 2 skipped (ELSÄK-FS, NFS: JavaScript listings); 209 regulations, 137 candidates, 43 confirmed + 1 typo, all print yes; after the Opus second review 42 published (KBMFS 2003:3 dropped: redirected by lagen (2010:111)) |
| 2026-12-10 | repo structure: results/, SOURCE_COMMIT, CI | Codex | |
| 2026-12-10 | README top, REPORT.md, REPRODUCE.md, RAPPORT updates | Claude Opus (high) | Max: Opus for anything important |
| 2026-12-10 | Swedish wording review of the page | Codex | |
| 2026-12-10 | page design v2–v4 | Claude Fable 5.2 (high), 3 sessions | v4 approved by Max |
| 2026-12-10 | second review of batch 1 findings | Claude Opus (high) | |
| 2026-12-10 | generalise publishing scripts for any collection | Codex | |

| 2026-12-10 | prose for v0.2.0 (RAPPORT, REPORT, README, release notes) | Claude Opus (high) | |
| 2026-12-10 | page design v5 (approved, live) | Claude Fable 5.2 (high), 1 session | English text and notes by Claude Opus |
| 2026-12-10 | batch 2: 10 collections | Codex gpt-6.2-sol (high) | started 01:30 UTC |
| 2026-12-10 | batch 2 second review | Claude Opus (high) | 84 kept; 31 PMFS reclassified legacy; 1 typo -> consolidation |
| 2026-12-10 | batch 2 English notes, prose, v0.3.0 notes | Claude Opus (high) | v0.3.0 released 02:40 UTC: 19 collections, 159 findings |
| 2026-12-10 | batch 3: 10 small collections | Codex gpt-6.2-sol (high) | started 02:42 UTC; 8 checked, 2 skipped (AFFS, AGVFS: robots.txt) |
| 2026-12-10 | batch 3 review, notes, prose, v0.4.0 notes | Claude Opus (high) | v0.4.0 released 03:00 UTC: 27 collections, 804 regulations, 161 findings |

VM meter: 66% at 00:55 UTC, 67% at 01:26, 02:38 and 03:00 UTC 10 Dec (Phase 1 baseline 63%; checkpoint at about 70%).

Codex weekly meter (from local Codex session logs): 95% at 00:41, 97% at 02:01, 99% at 03:40 local (02:40 UTC) 10 Dec; resets 07:47 UTC 10 Dec. Phase 2 paused after batch 3 because Codex was spent.
| 2026-12-10 | batch 4: 10 central collections | Codex gpt-6.2-sol (high) | 7 checked, 3 skipped; 4 findings |
| 2026-12-10 | batch 4 second review; English notes | Claude Opus (high) | all 4 kept |
| 2026-12-10 | batch 4 report numbers | Codex | |
| 2026-12-10 | page v6 | Claude Fable 5.2 (high), 1 session | English by Claude Opus; draft PR #1 |
| 2026-12-10 | batch 5: 11 collections with lagar text | Codex gpt-6.2-sol (high) | 196 regs, 34 confirmed + 2 typos, 26 print yes; not yet published |
| 2026-12-10 | scanner fix + TSFS | Codex gpt-6.2-sol (high) | started 13:45 UTC |

VM meter 13:00 UTC 69%, 13:30 UTC 71% (past the ~70% checkpoint; Claude work paused pending Max). Codex weekly meter 4% at 13:30 UTC (reset 07:47 UTC).
| 2026-12-10 | batch 5 + TSFS second reviews | Claude Opus (high) | full reviews |
| 2026-12-10 | batch 6: 13 central collections; evidence file | Codex gpt-6.2-sol (high) | |
| 2026-12-10 | batch 6 verdicts from evidence | Claude Opus (high) | ~190k tokens; split saved less than expected |
| 2026-12-10 | SKOLFS scan, county batch 7, report text | Codex gpt-6.2-sol (high) | |

VM meter 72% at ~14:30 UTC, 76% after the batch 6 verdicts (10 Dec). Claude work paused until the weekly reset (Sat 12 Dec 22:00 UTC), plan item 15.

Releases v0.2.0, v0.3.0 and v0.4.0 above were renumbered on 10 Dec to v0.1.1, v0.1.2 and v0.1.3 (plan item 16).

## Municipal site section

GPT-6.3 Astra (high), UI trial approved by Max 11 Dec. Draft PR and composite review follow plan item 27.

## County and central collection follow-up, 12 December 2026

GPT-6.3 Astra (high) for source recovery, scanning and independent review. No Claude calls.
