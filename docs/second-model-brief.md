# Brief: second model check (Gemini)

> Withdrawn on 25 December: the Gemini allowance is used up. The second check is done by another fresh Opus 5.6
> agent under the same rules of independence, with output in `<SLICE>-second.csv`.

You are the second of two independent checkers. Another model checks the same rows. **Do not open** any file in
`data/recheck/` other than your own `assign_*` file and your own output, so that the two checks stay independent.
Do not read the earlier verdicts (`data/pending/`, `data/kommun/*verdicts*`, `*_check_*`) before your own verdict is written.

Follow [recheck-brief.md](recheck-brief.md) in full: the paths, the five questions, the output columns and the rules.
Differences:

- Output files: `data/recheck/<SLICE>-gemini.csv` and `data/recheck/<SLICE>-gemini.md`.
- Open the official source text for every row (the PDF or its extracted text for the regulation, the official SFS
  text or the snapshot for the cited law). Quote in `reason` the words you read, with the page.
- Judge from the source only. If a file is missing, write `doubt` with `printed_checked` = `no`. Never guess.
- Work in this session only: no subagents, no paid credits, no git changes, no edits to other files.
