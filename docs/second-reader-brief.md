# Brief: second readers (25 December 2026)

Two fresh readers check every proposed change and every likely new finding, without seeing each other's work. You are one
of them. A false finding on the public page is the worst outcome; report what the source shows, with no quota either way.

## Your files

- Your slice: `/home/t3/foreskrifter-dec25/data/recheck/second_<SLICE>.csv`. It deliberately leaves out all verdicts.
- You write only `data/recheck/second_<SLICE>_<READER>.csv` and `.md` in the same folder, and scratch under
  `/home/t3/foreskrifter/work/dec25/second_<SLICE>_<READER>/`.
- **Until every row of yours has a verdict, open nothing else in `data/recheck/`** except `law.md`, and nothing in
  `data/pending/` or `data/kommun/*verdicts*`. Never open the other reader's files.

## How

Follow the five questions, paths and rules in [recheck-brief.md](recheck-brief.md) (print, current, cited law, redirect,
purpose), including its network note and machine limit. In addition:

- **Open the official source for every row**: the PDF of the regulation at the cited page, and the repealing act with
  all its transitional provisions. `local_file` or the caches (`work/<COLL>/`, `work/dec25/*/`, `work/dec25/sfs-cache/`)
  usually hold a saved copy; check that its sha256 matches when one is given. A saved copy with the same sha256 counts
  as the official file. If the text layer is missing, look at the page image.
- `law.md` is a review of the cited acts. You may use it to find the clause, but read the clause itself.
- `kind` = `published`: is the finding right and still current today? `kind` = `new`: would it be right to publish it?
- Also say whether the quote stands exactly as printed, and whether the date and content show that the document
  is the adopted, current one.
- The machine is overloaded. Reading one file with a short command is fine. Anything that goes through many files or renders
  many pages goes through `heavy`. Do not start subagents or make git changes.

## Output

`second_<SLICE>_<READER>.csv`: `slice_id,verdict,confidence,issue,reason,quote_ok,source_opened,law_opened,current_checked`

- `verdict`: `right`, `wrong` (should not stand or not be published), `fix` (right after a stated correction: quote, class, section,
  misprint instead of finding), or `doubt`.
- `reason`: one or two sentences with the deciding words and page. `issue` as in the recheck brief.
- `quote_ok`, `source_opened`, `law_opened`, `current_checked`: `yes`, `no` or `partly`. Never `yes` for something you did not open.

Append each row as soon as it is judged. **Stop at 17:50 CET at the latest** even if rows remain, list the unjudged ids in the
`.md`, and leave no job running. The model quota may run out soon after that, so take the hardest-to-check rows last.

`second_<SLICE>_<READER>.md`: counts, each row that is not `right` in one line, open legal questions, and gaps. Final message: at most
10 lines.
