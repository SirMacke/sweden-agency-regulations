# Brief: unchecked texts and held candidates (25 December 2026)

The paths, fetching and safety rules in [recheck-brief.md](recheck-brief.md) apply in full: robots.txt, 1.1 s per host
across all agents with the shared `flock`, User-Agent `Mozilla/5.0 (compatible; research-crawler/0.1)`, no
skatteverket.se, no contact with anyone, no Lean, no subagents, no git changes. Reuse saved copies before fetching.
Never work around a block, a login or a CAPTCHA: write it down and move on.

Nothing you produce is published. It is a proposal that a second reader checks against the official print.

## Part 1. Texts nobody has read (slices G1–G5, S1)

1. Read the coverage note for your collections in `docs/collections/` and any `gaps-*.csv`, then look for what is
   missing: a newer official list of rules in force (18 c § författningssamlingsförordningen), the missing base texts
   and the missing amendments. An archive of what was published does not show what is in force.
2. Save files under `/home/t3/foreskrifter/work/dec25/<SLICE>/raw/` and log URL, time, status and SHA-256 in
   `requests.csv`. Extract the text. Use OCR only for scanned pages and mark it. At most 2 GB per slice.
3. Scan the texts with the project's scanner (`tools/scan.py`; how it is called is in `REPRODUCE.md`; index
   `/home/t3/foreskrifter/build/sfs_index.json`) and read every candidate in context by `docs/verify-brief.md`.
   Apply all five questions in the recheck brief to each one you would confirm.
4. Read the whole text of short rules too. The scanner misses acts that are named without a number.

Write in `data/recheck/`: `<SLICE>-coverage.csv` (`collection,designation,title,in_force_evidence,text_status,source_url,sha256,note`,
one row per missing text looked for, found or not), `<SLICE>-candidates.csv`
(`id,collection,reg,prov,cited_sfs,kap,par,quote,page,printed_doc,printed_url,sha256,class,status,confidence,redirect_checked,note`,
status as in the verify brief) and `<SLICE>.md` (how many texts were missing, found and read; every confirmed row in
one line; what blocks the rest, as concrete items a person with a browser could fetch).

## Part 2. Held municipal candidates (slices H1–H4)

The rows are in `data/recheck/assign_H*.csv`: candidates that earlier reviewers left as `unverified`, with their
reasons. Group them by municipality and document, since most are held for one reason per document (which edition
applies, when it was adopted). For each document:

1. Say what is missing in one line, then try to settle it from the cached material and, if needed, the municipality's
   own open pages (current rules page, council minutes, statute collection).
2. If the document is shown to be adopted and applied now, judge each of its rows by the five questions.
3. Rows held because a section number in an act was **reused** for another subject stay out of scope unless the cited
   section is plainly absent. Give them `out_of_scope` with the present content of that section.
4. Rows held for the D5 question (law moved into miljöbalken, 3 § 1998:811) get `d5` and the rest of the
   evidence made ready. Another agent is studying that question; see `data/recheck/law.md` if it exists.

Write `data/recheck/<SLICE>.csv` (`id,municipality,reg,cited_sfs,section,verdict,confidence,reason,quote,page,document_url,sha256,adoption_evidence`,
verdict one of `confirm`, `typo`, `out_of_scope`, `d5`, `drop`, `still_unverified`), one row per assigned row, and
`<SLICE>.md` with counts and the documents that could be settled by one page or protocol.

Final message in both parts: at most 12 lines.
