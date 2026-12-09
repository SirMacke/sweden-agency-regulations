# Usage log

Agent time and Claude usage per phase, for the report's cost comparison. Plan: Claude Max, USD 200 a month (stated by
Max). Budget for this project: at most 15% of the weekly limit per week.

Meter: `ssh eu-math-agents tail -1 /srv/oma/state/usage.tsv`. `week=` is the whole account's 7-day usage in %
(it includes Max's other work), sampled every 10 minutes at 1% resolution. A phase's usage is the change in
`week=` across it, so it can only be measured to about ±1 point.

| Phase | Date | Agent wall-clock | Weekly limit used | Model / effort | Notes |
|---|---|---|---|---|---|
| 0 | 2026-12-09 | 19:35–19:49 UTC (≈ 15 min) | under 1 percentage point (meter unchanged at 62% from 19:05 to 20:07 UTC) | Claude Opus 5.5, high, one agent, no subagents | ~160 HTTP requests to ~95 hosts; 18 regulations sampled |

Wall-clock comes from shell timestamps. The workspace was created at 19:35:11 UTC (20:35 CET) and the last commit is in git.

## Meter readings

| Time (UTC) | week= | Week resets | Note |
|---|---|---|---|
| 2026-12-09 19:05–20:07 | 62% | Sat 12 Dec 22:00 UTC | covers all of Phase 0 (reported by Max's main thread) |
| 2026-12-09 20:17:50 | 32% | Sat 12 Dec 22:00 UTC (1797112800) | fell from 62% to 32% with the same reset time |

**Rescale at 20:17 UTC:** the meter fell 30 points without a weekly reset, so the percentages appear to have
been rescaled. Readings before and after 2026-12-09 20:17 UTC are not comparable. Readings are recorded as
read.
