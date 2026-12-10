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
