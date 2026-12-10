These notes are for a possible GitHub issue drafted by Max's main thread; nobody has been contacted.

# Upstream fact checks (2026-12-10)

`lake-manifest.json:8` pins SweLaw to `7f2ef8aff53571d3ad2522aa53cec388c7ca513a`.
Its `SOURCE_COMMIT:1` identifies lexifina commit `773972bb09`, matching the local
`/home/t3/src/sweden-law` HEAD (`773972bb09c2e21aa5a7f0007faaa77df7db064c`).
SweLaw paths below are relative to `.lake/packages/SweLaw/`; lexifina paths are relative to that clone.

## 1. SFS 2022:795 — Växtskyddsförordning

Official consolidated text: [Riksdagen](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/vaxtskyddsforordning-2022795_sfs-2022-795/)
and its [source HTML](https://data.riksdagen.se/dokument/sfs-2022-795.html).
The text has nine chapters, with sections as follows (including the explicitly repealed section):

- 1: §§ 1–2; 2: §§ 1–4; 3: §§ 1–3; 4: §§ 1–2;
- 5: §§ 1–10 (also 8 a and 8 b, effective 2027-01-01); 6: § 1;
- 7: §§ 1–4; 8: §§ 1–16, plus 2 a, 2 b and 15 a (§ 8 repealed by 2024:447); 9: §§ 1–2.

Chapter 2 § 3 begins “Skogsstyrelsen får meddela föreskrifter”. The HTML specifies
chapter 2 with `<h3 name="K2">`, but its section anchors are chapterless (`name="P1"`,
`name="P2"`, `name="P3"` etc.) and repeat across chapters.

- **Lexifina:** [`2022/795/index.txt:1–48`](https://github.com/lexifina/sweden-law/blob/773972bb09/2022/795/index.txt)
  lists flat filenames rather than `kap-N/` subdirectories. `2022/795/1.md:1` is the
  chapter 1 heading, `2022/795/1~2.md:1` the chapter 2 heading, and
  [`2022/795/3.md:3`](https://github.com/lexifina/sweden-law/blob/773972bb09/2022/795/3.md#L3)
  contains chapter 2 § 3; `3~2.md:3` is chapter 3 § 3, `3~5.md:3` is chapter 8 § 3.
  `data/unreadable.csv:312–321` flags the collisions as multiple texts of the same filename
  in force together, not as missing chapter designations. `data/amendments.csv:69210`
  correctly identifies 2025:28 as amending 2 kap. 3 §.
- Cause: `tools/build/sfs.py:284–285` obtains the chapter from the heading, but
  `:296–301` overwrites each anchored paragraph's chapter with the optional chapter
  group from its anchor (None for `P3`). `:323–327` then emits `3.md`, not `kap-2/3.md`.
  `tools/build/build.py:272–280` resolves duplicate filenames by adding `~N` suffixes.
- **SweLaw:** [`SweLaw/S/y2022/P0.lean:2559–2578`](https://github.com/GustavFredrikson/lean-swedish-law/blob/7f2ef8aff53571d3ad2522aa53cec388c7ca513a/SweLaw/S/y2022/P0.lean#L2559-L2578)
  defines just 19 flat article IDs (1–16, 2a, 2b, 15a); line 2563 defines a4 with
  ID `"3"`, not `"2:3"`. `tools/sfs_parse.py:172–174` skips `~` files, `:179–185`
  derives chapter only from a `kap-` directory, and `:132` builds the article ID.
  This inherits the source layout mistake and also discards distinct sections.
- **Ours:** `tools/sfs_index.py:15,25–27,37–39` reads and copies Lean article IDs;
  `build/sfs_index.json` has exactly those 19 IDs for `sfs-2022-795` (cat position 88).
  `data/citations/SKSFS.csv:116–117` records `noArt` on SKSFS 2025:2's 2 kap. 3 §;
  `data/verified/SKSFS.csv:3` correctly marks the candidate `misread`.

**Verdict: real upstream error (in lexifina, inherited by Gustav's data).**
The immediate trigger is chapterless official HTML section anchors; the official text itself has the chapters.
Our index reflects SweLaw faithfully.

## 2. SFS 2025:468 — Socialtjänstförordning

The official [printed SFS 2025:468 PDF, p. 19](https://svenskforfattningssamling.se/sites/default/files/sfs/2025-05/SFS2025-468.pdf#page=19),
transitional provision 2, reads exactly:

> 2. Genom förordningen upphävs socialtjänstförordningen (2001:973).

The [Riksdagen consolidated text](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/socialtjanstforordning-2025468_sfs-2025-468/)
and its [source HTML](https://data.riksdagen.se/dokument/sfs-2025-468.html) repeat that wording.
The [old ordinance's official record](https://data.riksdagen.se/dokument/sfs-2001-937.html)
instead says “Upphävd: 2025-07-01” and identifies SFS 2025:468 as repealing 2001:937.

- **Lexifina:** [`2025/468/overgang.md:7`](https://github.com/lexifina/sweden-law/blob/773972bb09/2025/468/overgang.md#L7)
  preserves 2001:973 verbatim. `laws.csv:7214` records 2001:937 as `repealed`,
  date 2025-07-01, `repealed_by` 2025:468. No 2001:973 act row exists; the other
  tracked occurrence is `data/amendments.csv:52440`, identifying 2001:973 as an
  amendment to studiestödsförordningen (2000:655). No explicit typo flag found.
- **SweLaw:** `SweLaw/S/y2001/P0.lean:781` defines 2001:937 as `.repealed`;
  [`SweLaw/Time/T7.lean:219`](https://github.com/GustavFredrikson/lean-swedish-law/blob/7f2ef8aff53571d3ad2522aa53cec388c7ca513a/SweLaw/Time/T7.lean#L219)
  records repeal on 2025-07-01 by `"2025:468"`. `tools/sfs_time.py:59–61` reads
  these fields from metadata, not the repeal sentence. `tools/sfs_parse.py:172–174`
  excludes `overgang.md` from article structure. A tracked-file search for `2001:973`
  or `2001-973` in the pinned SweLaw commit found no matches and no explicit flag.

**Verdict: not an error in upstream dataset transcription or repeal metadata.**
The transposed digits are a real error in the printed official text. Lexifina preserves
that text and the separate correct register metadata; SweLaw uses the correct metadata.
Neither silently rewrites the text, but no dedicated discrepancy flag was found.
