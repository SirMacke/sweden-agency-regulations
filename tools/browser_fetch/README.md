# PC browser fetch

Use only public agency pages. The dedicated Chrome helper launches a separate,
unsigned-in profile at `%LOCALAPPDATA%/agency-fetch-chrome` with a fresh loopback
DevTools endpoint and closes that instance at the end. It does not attach to the
everyday browser or change its settings. Downloads are sent to a staging folder
outside the repository, without Save As dialogs. Do not use it to solve or
work around a CAPTCHA or bot challenge. Stop on a blocked or challenged site.

`node tools/browser_fetch/browser_pages.mjs jobs.json result.json staging-dir`
reads an array of jobs with `url` and, where already observed on a public page,
`downloadLinks`: an array of objects with `href` (exact link) and `name` (local
PDF filename). The result contains page text, links and any downloaded paths.
For the public SKOLFS search only, jobs can specify `search` (a year:number),
`filterCurrent: true` to select Gällande, and `nextPage: true` to inspect the
next results page. This uses the site's visible search and filter controls.
For länsstyrelsen.se folder lists, `openFolders: ["2026"]` clicks the visible
folder control and records its resulting links. Use a new job per sibling
folder, since opening a folder replaces its directory listing.
Keep jobs, results, and PDFs in a temporary directory. The helper processes
jobs sequentially and spaces top-level navigations/downloads by 1.5 s per host.

`python tools/browser_fetch/fetch_printed.py manifest.json --pdftotext PATH`
extracts browser-discovered printed PDFs into the queue's format. Direct
requests require a readable, permissive robots.txt; the script stops direct
requests to an origin after a rejection. Supply a `local` path on documents
and amendments downloaded in Chrome, and use `--local-only` to avoid any direct
requests. See the script docstring for manifest structure. No PDFs are committed.

For the SKOLFS public printed-file API, checklist URLs may set `knownPublic`
on `downloadLinks` with the ordinary same-origin site as the job URL. For
SKVFS, a detail-page job with `reg` and `downloadPrinted` selects only an
unambiguous exact issue-number PDF link. Empty completed downloads are
recorded as broken files, not retried; nonempty non-PDF or challenge stops
the host.

`prepare_checklist.py SKOLFS|SKVFS staging-dir` builds local extraction
manifests from the checked-in checklists; `--make-jobs` generates browser jobs
instead. SKVFS additionally requires `--listing-capture` and, for the result,
`--detail-results`. The SKVFS listing captured in run 2 matched 408 of 413
issues; no further requests were made after the WAF rejection.

`prepare_county.py LSTxx staging-dir capture.json ...` joins observed archive
PDF filenames to gap CSV issue numbers. `--download` fetches only permissible
direct PDFs; `--make-browser-jobs` prepares ordinary observed-link downloads
for the remaining matches. `fetch_printed.py` with `--local-only` then extracts
the manifest in staging-dir/LSTxx. Gap-fill bases are not a new in-force list.

For image-only PDFs, `ocr_scans.py LSTxx staging-dir runtime-dir` uses local
PDFium (pypdfium2/Pillow) rendering at 300 DPI and Tesseract.js Swedish OCR.
Install `tesseract.js` and `@tesseract.js-data/swe` into a temporary runtime
directory (`npm install --prefix runtime-dir --ignore-scripts --no-audit
--no-fund tesseract.js @tesseract.js-data/swe`). No PDF images are uploaded.
OCR text and confidence metadata are separate `ocr/` and `ocr.csv` evidence,
not trusted `docs.csv` texts or independent verification of printed wording.

For SJVFS, `sjvfsPages: 7` follows the visible Next link of the public search
results. `prepare_sjvfs.py` records the catalog and selects printed issues
from it, without inventing SharePoint URLs. Its generated `viewerDownload`
jobs navigate to the exact public link; the ordinary Chrome PDF reader's
visible Download button saves the original document. No direct SharePoint
requests, sign-ins, private APIs, or challenge workarounds are used. The
June 18 c register and the current-search catalog are separate evidence;
an amendment without a printed reprint is retained but not a full base text.

Municipal queue jobs may use `publicPdf: true` with `viewerDownload` for
an exact previously recorded or observed public HTTPS PDF URL. The same
ordinary PDF reader download action is used; HTML, access denial, and
interactive challenges are not solved or worked around.

The municipal run also used `openFolders: ["Samhällsbyggnad"]` on Tidaholm,
`skovdeMarketSearch: true` on Skövde's public document search, and
`clickLabels: [{"label": "<exact visible label>", "name": "file.pdf"}]` on
Gävle and Lidingö's public document widgets. These perform normal visible UI
actions, retaining the stable official list/folder URL (rather than temporary
signed download URLs) in provenance. No private APIs are used. The Storfors
order accordion yielded HTML, not a downloadable print.

In Max's everyday Chrome (approved per run), `tar_pack.js` packs files fetched
in-page into one uncompressed tar and triggers a single download, so he sees
one Save dialog. `prepare_skvfs.py UNPACK_DIR REGISTER_CSV OUT_DIR --pdftotext
PATH` turns an SKVFS tar (pdf/, html/, meta.json) into `incoming/SKVFS/`:
printed PDF text where one was linked, otherwise the detail page's issued text.
Skatteverket's WAF rejected the run after about 25 page requests in a minute.

## SKVFS slow loop (run 4)

`skvfs_slow.mjs` fetches the SKVFS register items still missing, newest first, in
the dedicated Chrome profile: one request at a time, at least 30 s apart (Max's
rules of 10 Dec 2026). Each run starts with one normal load of the all-years
listing; after it renders, CDP interception fails every request the script did
not issue itself. Detail pages and exact-issue printed PDFs are then read with
single same-origin `fetch()` calls. The first rejection (403/429/5xx, F5
"Request Rejected", a challenge page, or a page that does not render) stops the
loop for good and is recorded in the state file; later runs refuse to start.
`--clear-stop` removes a recorded stop and is only for Max's explicit decision.

State: `%LOCALAPPDATA%\agency-fetch\skvfs-state.json` (done items, hashes,
request times, stop reason); raw HTML/PDFs and the text cache:
`%LOCALAPPDATA%\agency-fetch\skvfs\`. Every 25 items (`--batch`) and at the end,
`skvfs_build.py` merges everything into `incoming/SKVFS/` (keeping run 3's
items), and the script commits and pushes to `browser-fetch/2026-12-10-skvfs`
(`--no-push` to keep it local). It runs from a worktree of that branch:

    git worktree add ../sweden-agency-regulations-skvfs browser-fetch/2026-12-10-skvfs   # once
    cd ../sweden-agency-regulations-skvfs
    node tools/browser_fetch/skvfs_slow.mjs > "$LOCALAPPDATA/agency-fetch/skvfs.log" 2>&1

The same command resumes after a shutdown; the dedicated Chrome is closed by
PID when the loop stops. When the runner limits a background job to 2 hours
(Claude Code's Bash tool), add `--max-minutes 100` so the run stops cleanly
before then (stop kind `limit`), and start the same command again. About 380 items at one or two requests each take
roughly 5-6 hours. Run 4's first probe (10 Dec, 20:25 UTC) was served F5's
script-check interstitial (TSPD) and the script stopped; see NOTES.md.
