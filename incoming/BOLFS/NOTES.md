# BOLFS partial browser fetch

Listing: https://bolagsverket.se/omoss/varverksamhet/styrochplaneringsdokument/bolagsverketsforeskrifterbolfs.2161.html
The dedicated Chrome profile displayed the agency's Gällande föreskrifter list,
last updated 2025-09-03. Saved the in-force section and its PDF link text/URLs
in `listing.txt` and `listing-links.txt` (includes consolidated versions and one
allmänna råd-only item, BOLFS 2012:1, excluded from the regulation count).
12 bases and 7 printed amendments listed; 0 PDFs fetched; image-only unknown.
Direct robots.txt yielded an explicit CAPTCHA. Stopped on this site without
attempting to solve or bypass it, and did not download the PDFs by other means.

## Printed PDFs, 2026-12-10 (main thread, Max's Chrome)

In Max's everyday Chrome the listing and PDFs load without a CAPTCHA. The 19 printed PDFs above (12 bases,
7 amendments; consolidated versions and the allmänna råd-only BOLFS 2012:1 excluded) were fetched in-page,
1.5 s apart, packed into one file that Max saved once, then extracted with `pdftotext -enc UTF-8 -layout`.
All have a text layer. `docs.csv` and `pdfs.csv` list them; each amendment's number was checked in its text.
