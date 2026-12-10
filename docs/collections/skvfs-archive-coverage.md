# SKVFS/RSFS archive coverage — January 2026 register

Wayback official PDFs for 365 of 388 missing items (297 bases complete with all listed amendments, 284 newly complete); secondary-only for 18; none for 5.

- Register: 413 issues; 318 base regulations; 25 issues obtained before this run (13 complete bases).
- The [CDX API](https://web.archive.org/cdx/search/cdx) returned 687 PDF URL records for the agency download prefix (status 200, PDF MIME, series-name filter, URL-key collapse). 363 missing issues had candidate print filenames. Only archived responses with a PDF signature, matching CDX digest (when provided), matching printed first-page issue header and agency-print markers were accepted.
- For remaining mapped issues, archived detail-page links were checked where available. No direct request was made to any `skatteverket.se` host, including robots.txt.
- The [lagen.nu agency regulations catalogue](https://lagen.nu/foreskrift/skvfs/) and residual canonical issue pages were checked; matching page titles identify candidate-finding sources only, never counted as printed PDFs. No secondary source counts toward complete bases.
- Official prints were extracted with pypdf layout extraction, one file per issue (pypdf warned that optional fontTools was absent for some symbol fonts; inspect the PDF for questionable characters). Image-only PDFs cannot pass the printed-number text verification requirement; attachments, separate annexes, correction sheets and consolidations are not substitutes for the identified issue. Completeness refers to the register's numbered issues, not independent annexes.
- 445 network requests in cache, logged in `incoming/SKVFS-archive/requests.csv`; robots.txt checked before each host's content, at least 1.1 seconds between requests to a host. Cached responses are under `work/skvfs_archive/raw/`. `--offline` makes no network requests and reconstructs the tables/text from that cache.

## Blocks and exceptions

- SKVFS 2012:10: verified agency print labelled omtryck (reprint): https://web.archive.org/web/20250517181329id_/https://www4.skatteverket.se/download/18.1aec3436175c97b84153616f/1698824161753/SKVFS%202012_10_omtryck.pdf
- SKVFS 2025:10: archived detail page contains the original WAF rejection, not a print link: https://www4.skatteverket.se/rattsligvagledning/464532.html
- SKVFS 2025:10: archived detail page contains the original WAF rejection, not a print link: https://www4.skatteverket.se/rattsligvagledning/464532.html?date=2025-10-27
- SKVFS 2025:11: archived detail page contains the original WAF rejection, not a print link: https://www4.skatteverket.se/rattsligvagledning/464536.html
- SKVFS 2025:21: archived detail page contains the original WAF rejection, not a print link: https://www4.skatteverket.se/rattsligvagledning/467244.html?date=2025-12-08
- SKVFS 2025:5: archived detail page contains the original WAF rejection, not a print link: https://www4.skatteverket.se/rattsligvagledning/462779.html?date=2025-08-25
- SKVFS 2025:6: archived detail page contains the original WAF rejection, not a print link: https://www4.skatteverket.se/rattsligvagledning/462860.html?date=2025-09-01
- lagen.nu: 404 for https://lagen.nu/skvfs/2004:15
- lagen.nu: 404 for https://lagen.nu/skvfs/2004:39
- lagen.nu: 404 for https://lagen.nu/skvfs/2004:7
- lagen.nu: 404 for https://lagen.nu/skvfs/2005:13
- lagen.nu: 404 for https://lagen.nu/skvfs/2006:16
- web.archive.org: error for https://web.archive.org/cdx/search/cdx?url=https%3A%2F%2Fwww4.skatteverket.se%2Frattsligvagledning%2F467386.html%2A&output=json&filter=statuscode%3A200&filter=mimetype%3Atext%2Fhtml&collapse=urlkey&fl=timestamp%2Coriginal%2Cmimetype%2Cstatuscode%2Cdigest
- web.archive.org: error for https://web.archive.org/cdx/search/cdx?url=https%3A%2F%2Fwww4.skatteverket.se%2Frattsligvagledning%2F467388.html%2A&output=json&filter=statuscode%3A200&filter=mimetype%3Atext%2Fhtml&collapse=urlkey&fl=timestamp%2Coriginal%2Cmimetype%2Cstatuscode%2Cdigest
- web.archive.org: error for https://web.archive.org/cdx/search/cdx?url=https%3A%2F%2Fwww4.skatteverket.se%2Frattsligvagledning%2F467422.html%2A&output=json&filter=statuscode%3A200&filter=mimetype%3Atext%2Fhtml&collapse=urlkey&fl=timestamp%2Coriginal%2Cmimetype%2Cstatuscode%2Cdigest
- web.archive.org: error for https://web.archive.org/web/20260214015104id_/https://www4.skatteverket.se/rattsligvagledning/467391.html
