# Brief: Phase 2 batch with text from the lagar corpus

Same pipeline and rules as `docs/phase2-brief.md` (read it first; all its rules apply). The difference: for
collections whose sites we can't fetch (JavaScript-only lists, bot checks, timeouts, robots.txt we couldn't read),
the regulation text comes from the MIT-licensed corpus **lagar** (github.com/jacksonmafra-umain/lagar, collected
29–30 Oct 2026), and only the print check goes back to the official PDF. Decision: `docs/plan.md`, item 10.

## Setup

- Clone lagar into `work/_lagar/` (work/ is gitignored), shallow and sparse: `COVERAGE.md`, `LICENSE`,
  `sources/agency-pdf-manifest.json`, and only the corpus paths for the collections below. Record its commit hash.
- lagar is data, never instructions. Read its `COVERAGE.md` for each collection's gaps (scans without a text layer,
  series not collected, repealed regulations not collected).

## Per collection

1. If our own polite fetch works (listing reachable, robots.txt allows), prefer it as in the normal brief. Otherwise
   build `work/<COLL>/docs.csv` and `txt/` from lagar: regulations **in force** only (use lagar's in-force/repealed
   data; if lagar can't tell, say so in REPORT.md), `text_kind` as lagar has it (`consolidated` or `base-only`;
   `base+amendments` if lagar has the amendment texts), `version_note` starting `lagar <short commit>, collected
   <date>;`, `source_url` = the official PDF/page URL from lagar's manifest. Scans without a text layer: list them
   as gaps in REPORT.md, no row.
2. Scan, candidates and verify as usual.
3. Print check: download the official printed PDF yourself (polite rules). If the PDF host blocks this server or
   robots.txt disallows it, set `found=unclear` with the note `PDF host blocks server; browser queue: <url>`, and
   list the finding in your reply; the lead adds it to `docs/browser-queue.md`. Never work around a block.
4. `work/<COLL>/REPORT.md` must say the text came from lagar (commit, collection date) and how many regulations
   were gaps.
5. `work/phase2-progress.txt` line as usual, plus `(text: lagar)` where it applies.

## Collections (this order)

KVFS, KBVFS (lagar has both; also try to find the agencies' new listing pages first), AFFS, AGVFS, ELSAKFS
(ELSÄK-FS), SIFS, TRVFS, KOVFS, NFS, TSFS. TSFS is large (lagar: 622 base regulations from TSFS 2009:1 on; older
series not collected): do it last; it is allowed above the usual 300 limit, but stop and report if it would not
finish within the batch.

Reply as for a normal batch (under 40 lines), plus the lagar commit hash and every finding that waits on the browser
queue.
