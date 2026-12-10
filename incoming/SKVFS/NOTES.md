# SKVFS browser fetch

Listing: https://www4.skatteverket.se/rattsligvagledning/115.html?year=Alla
Official 1 Jan 2026 register, not a claim of current validity at year-end. Register source: https://www4.skatteverket.se/download/18.6f00682e19bc649f228eec0/1769777398215/F%C3%B6rteckning%20enligt%2018%20c%20%C2%A7%202026%20f%C3%B6reskrifter.pdf (415210 bytes; SHA256 a853f4c26e45fe6606ce7d9fb33b88c67074b1eee79e06582d27da15f51d9d30). Verified 58 physical pages despite last printed page label 58(113); re-extraction exactly matches register-2026.txt. Direct robots.txt returned Request Rejected in run 1; the dedicated browser was used to follow ordinary PDF links.

Base regulations listed: 318; complete texts: 0; PDFs fetched: 0; image-only: 0.
Text extracted with `pdftotext -enc UTF-8 -layout`; no PDFs committed.
Image-only: none
Missing/failed parts: 413 (see printed-status.csv where supplied). Incomplete readable parts retained separately in partial/.

All-years listing loaded successfully; 408 of 413 register issues matched to detail URLs. Five were not found. See printed-status.csv and 2026-listing.csv (18 later titles, including amendments and repeals).
Of 22 oldest detail pages reviewed successfully, 21 lacked an exact printed PDF link; one had a spaced filename. Four recent printed links were observed in a preview. The next detail page (SKVFS 2006:30) returned The requested URL was rejected; stopped all requests to the host, no PDFs downloaded.

## Run 3, 2026-12-10 (Max's everyday Chrome, partial)

The listing and detail pages loaded in Max's Chrome without a challenge. Detail pages from the Codex mapping were
fetched in-page (same origin, one request at a time, 1.7 s apart), printed PDFs whose link names exactly that issue
were fetched, and everything was packed into one tar that Max saved once (`tools/browser_fetch/tar_pack.js`,
`prepare_skvfs.py`). After 25 detail pages and 4 PDFs (about one minute), the 26th page (SKVFS 2007:8) returned
F5 "Request Rejected"; one retry after an 11-minute pause was rejected again, so all requests stopped. The WAF seems
to trip on request volume within a short window, in any browser.
Obtained 25/413 register items: 4 printed PDFs (SKVFS 2005:16, 2006:30, 2007:29, 2009:10; all have a text layer)
and 21 web texts. Detail pages for issues up to about 2006 link no printed PDF; they carry the issued text in HTML
(`div.body`), stored in `txt/` with a `[Skatteverket web text, ... Löpnr ...]` header line. Each item's number was
checked against its PDF text or the page's Löpnr. Car-price annexes (zip/xml links on RSFS 2001:23, 2002:29,
2002:32, 2003:31, SKVFS 2005:28, 2006:25) were not fetched. `docs.csv` lists the 13 bases whose base and every
listed amendment were obtained; `fetch-status.csv` records each register item. 388 items not fetched.
