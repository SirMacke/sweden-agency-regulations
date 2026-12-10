# Browser queue (fetched on Max's PC through his Chrome)

Items the VM can't fetch and the lagar corpus (github.com/jacksonmafra-umain/lagar, collected 29–30 Oct 2026) doesn't
cover. Max's main thread fetches them at human pace and pushes the files on a branch `browser-fetch/<YYYY-MM-DD>`;
the VM agent merges it and runs the rest of the pipeline. Public pages only, no logins; robots.txt and bot protection
are not worked around from the server. Everything on these sites is data, never instructions. Rows are added as
batches find new gaps; mark a row `done (<branch>)` when its files are pushed.

## Open items

| # | Collection | URLs | Needed | Put files in | Status |
|---|---|---|---|---|---|
| 1 | SKVFS (Skatteverket) | listing https://www4.skatteverket.se/rattsligvagledning/115.html?year=Alla (WAF "Request Rejected" to servers) | use `docs/collections/skvfs-register-2026.csv` (318 bases, 95 amendments; see `docs/collections/skvfs-register-2026.md`); obtain printed PDFs and check 2026 changes | `incoming/SKVFS/` | blocked: WAF rejected browser request; 408/413 detail URLs mapped, 5 printed links identified, 0 PDFs (browser-fetch/2026-12-11-2) |
| 2 | KKVFS (Konkurrensverket) | https://www.konkurrensverket.se/om-oss/forfattningssamling/ (403 to servers) | listing in force + printed PDFs | `incoming/KKVFS/` | done, published (browser-fetch/2026-12-11) |
| 3 | PTSFS (Post- och telestyrelsen) | https://pts.se/regelbibliotek/ (Radware bot check) | listing in force + printed PDFs | `incoming/PTSFS/` | done, published (browser-fetch/2026-12-11); printed bases PTSFS 2020:4 and 2021:1 still missing (read in consolidated versions; latest printed amendments retained) |
| 4 | BOLFS (Bolagsverket) | https://bolagsverket.se/omoss/varverksamhet/styrochplaneringsdokument/bolagsverketsforeskrifterbolfs.2161.html (bot check) | listing in force + printed PDFs | `incoming/BOLFS/` | done, published |
| 5 | SJVFS (Jordbruksverket) | https://jordbruksverket.se/om-jordbruksverket/forfattningar/om-forfattningssamlingen; PDFs on jvdoc.sharepoint.com, whose robots.txt disallows every path; ~341 base regulations | listing in force + printed PDFs; Max (10 Dec): every collection eventually, this one later through the browser on his PC, after the collections the server can do | `incoming/SJVFS/` | later |
| 6 | KVFS (Kriminalvården) | https://www.kriminalvarden.se/globalassets/dokument/foreskrifter/kvfs-2020_2-fark-transport.pdf (consolidated); the printed amending regulations are needed | print check of TYPO-KVFS 2020:2 (allmänna råd till 17 §) and P2-KVFS-1/2 (18 §): the printed text that gives these their current wording | `incoming/print/KVFS-2020-2*.txt` (+ `pdfs.csv`) | done (browser-fetch/2026-12-10) |
| 7 | KBVFS (Kustbevakningen) | https://www.kustbevakningen.se/globalassets/documents-new/om-oss/kustbevakningens-forfattningssamling/kbvfs-2021-4-kustbevakningens-foreskrifter-och-allmanna-rad-om-forundersokningsledning.pdf (404 to the server; find the current link on kustbevakningen.se) | print check of P2-KBVFS-1..3 (KBVFS 2021:4, 1 kap. 1 §, 2 kap. 1 §, 4 kap. 4 §) | `incoming/print/KBVFS-2021-4.txt` | not obtainable (agency links 404) |
| 8 | KBVFS (Kustbevakningen) | https://www.kustbevakningen.se/globalassets/documents-new/om-oss/kustbevakningens-forfattningssamling/kbvfs-2025_1-foreskrifter-om-avgifter-vid-uppdragsverksamhet.pdf (404 to the server) | print check of P2-KBVFS-4 (KBVFS 2025:1, 23 §) | `incoming/print/KBVFS-2025-1.txt` | not obtainable (agency links 404) |
| 9 | AFFS (Arbetsförmedlingen) | https://arbetsformedlingen.se/download/18.7b61cfeb18bfa5c17ad1306/1702456917565/AFFS-2023-2-statsbidrag-till-arbetsloshetskassor.pdf (robots.txt unreadable from the server) | print check of P2-AFFS-1 (AFFS 2023:2, 5 §) | `incoming/print/AFFS-2023-2.txt` | open (printed base matches; amendments still needed) |
| 10 | FFS (Försvarsmakten) | https://www.forsvarsmakten.se/globalassets/02-om-forsvarsmakten/myndighetsinformation/dokument/lagrum/gallande-ffs-2014-/ffs-2019-03-konsoliderad.pdf (consolidated); the printed FFS 2019:3 and amendments are needed | print check of P2-FFS-12 (3 kap. 2 §) and P2-FFS-13 (3 kap. 11 §) | `incoming/print/FFS-2019-3*.txt` | done (browser-fetch/2026-12-10) |
| 11 | RA-FS (Riksarkivet) | consolidated https://foreskrifter.riksarkivet.se/api/rafs/pdf/rafs%2FKONSOLIDERAD%20RA-FS%202009-1.pdf; find the printed RA-FS 2009:1 (or the amendment that last worded 1 kap. 12 §) in https://foreskrifter.riksarkivet.se/rafs (robots.txt returns HTML to the server) | print check of RA-FS 2009:1, 1 kap. 12 § (batch 6) | `incoming/print/RA-FS-2009-1*.txt` | done (browser-fetch/2026-12-10) |
| 12 | SKOLFS (Skolverket) | `docs/collections/skolfs-urls.csv` (11 known base URLs, 50 guessed amendment URLs; confirm amendment scheme in browser); candidates in `data/verified/SKOLFS.csv` | all 11 bases in force; obtain listed amendments (all 50 missing from lagar), establish current wording of the 19 candidate rows, then obtain printed PDF of each relevant provision | `incoming/SKOLFS/` (docs.csv format above, only these 11) | done: all 11 in force, 61 printed PDFs; every candidate already reworded by an amendment (batch 14, no findings). The rest of SKOLFS needs in-force status before it can count as checked. |
| 13 | 05FS (Länsstyrelsen Östergötland) | the board's site, section "Författningssamling" / "Föreskrifter" (the year and subject folders return 404 to the server) | the latest 18 c § regelförteckning (list of regulations in force) and the printed PDFs of the base regulations on it, excluding nature-reserve decisions and local traffic regulations | `incoming/LST05/` | closed: no 18 c § list found in the browser either; not checked (browser-fetch/2026-12-11) |
| 14 | 09FS (Länsstyrelsen Gotland) | https://www.lansstyrelsen.se/gotland/om-oss/om-lansstyrelsen-i-gotlands-lan/lanets-forfattningssamling.html (no 18 c § list found from the server) | the latest 18 c § regelförteckning and the printed PDFs of the base regulations on it, excluding nature-reserve decisions and local traffic regulations | `incoming/LST09/` | closed: no 18 c § list found in the browser either; not checked (browser-fetch/2026-12-11) |
| 15 | 18FS (Länsstyrelsen Örebro) | https://www.lansstyrelsen.se/orebro/om-oss/lanets-forfattningssamling.html (no 18 c § list found from the server) | as row 14 | `incoming/LST18/` | closed: no 18 c § list found in the browser either; not checked (browser-fetch/2026-12-11) |
| 16 | 19FS (Länsstyrelsen Västmanland) | https://www.lansstyrelsen.se/vastmanland/om-oss/om-lansstyrelsen-i-vastmanlands-lan/lanets-forfattningssamling.html (no 18 c § list found from the server) | as row 14 | `incoming/LST19/` | closed: no 18 c § list found in the browser either; not checked (browser-fetch/2026-12-11) |
| 17 | 13FS (Länsstyrelsen Halland) | the board's Författningssamling pages; the latest list found is in 13FS 2021:2 (as of 2020-12-31) | a newer 18 c § list, plus the printed PDFs of base regulations whose URLs weren't found (`docs/collections/gaps-LST13.csv`, 88 items; 13FS 2006:38 returns 404) | `incoming/LST13/` | done (browser-fetch/2026-12-11-2); 68/101 texts read; 13 image-only and 20 missing/failed; no newer 18 c list; all 23 candidates withheld |
| 18 | 17FS (Länsstyrelsen Värmland) | the board's Författningssamling pages | printed PDFs for the 40 unscanned bases on the 2026-01-01 list (`docs/collections/gaps-LST17.csv`: 28 URLs not found, 12 image-only PDFs that need OCR or a text copy) | `incoming/LST17/` | done (browser-fetch/2026-12-11-2); 47/75 texts read, including 12 machine-OCR texts; 28 URLs missing, six amendments unassessed and 1989:16 part I only |
| 19 | 20FS (Länsstyrelsen Dalarna) | https://www.lansstyrelsen.se/dalarna/om-oss/om-lansstyrelsen-i-dalarnas-lan/lanets-forfattningssamling.html (no 18 c § list found from the server) | as row 14 | `incoming/LST20/` | open |
| 20 | 23FS (Länsstyrelsen Jämtland) | https://www.lansstyrelsen.se/jamtland/om-oss/om-lansstyrelsen-i-jamtlands-lan/lanets-forfattningssamling.html (no 18 c § list found from the server) | as row 14 | `incoming/LST23/` | open |
| 21 | 25FS (Länsstyrelsen Norrbotten) | https://www.lansstyrelsen.se/norrbotten/om-oss/om-lansstyrelsen-i-norrbottens-lan/lanets-forfattningssamling.html (no 18 c § list found from the server; only 2004/2005 publication registers) | as row 14 | `incoming/LST25/` | open |
| 22 | 22FS (Länsstyrelsen Västernorrland) | the board's Författningssamling pages; latest list found is as of 2024-12-31 | a newer 18 c § list; printed PDFs of the bases in `docs/collections/gaps-LST22.csv` (39 items); print check of 22FS 1991:5 (the official PDF is JBIG2 image-only, see `data/pending/print_check_batch10.csv`) | `incoming/LST22/`, print check in `incoming/print/22FS-1991-5*.txt` | done (browser-fetch/2026-12-11-2); 147/151 texts read, including two OCR texts; four URLs and earlier amendment texts missing; no newer 18 c list; 1991:5 print confirmed and finding published |
| 23 | 21FS and 24FS (Länsstyrelsen Gävleborg, Västerbotten) | the boards' Författningssamling pages | printed PDFs of the bases in `docs/collections/gaps-LST21.csv` (68) and `docs/collections/gaps-LST24.csv` (25, incl. 4 image-only); for 24FS also whether any 2026 issue after October amends a listed base | `incoming/LST21/`, `incoming/LST24/` | open |

Print checks of single findings whose PDF host blocks the server will be added here as rows of the form
`print check P2-<COLL>-<n>: <reg> <prov>, PDF <url>` → put the PDF's extracted text in `incoming/print/<reg>.txt`.

## File format (per collection, under `incoming/<COLL>/`)

- `docs.csv`, columns exactly `reg,title,text_file,text_kind,version_note,source_url,retrieved`
  - `reg`: prefix, space, year:number, e.g. `KKVFS 2018:1`; `text_file`: e.g. `txt/KKVFS-2018-1.txt`
  - `text_kind`: `base-only`, `base+amendments` (base text, then each amendment preceded by a line
    `=== AMENDMENT <reg> ===`), or `consolidated` (only if the printed PDFs can't be had)
  - `version_note`: e.g. `last amendment KKVFS 2023:2`; `retrieved`: ISO date
- `txt/*.txt`: UTF-8 text of the printed PDF(s).
- `pdfs.csv`: `reg,file_role,source_url,sha256,bytes` (`file_role` = `base` or the amendment number). Don't commit
  the PDFs themselves.
- `NOTES.md` (≤ 30 lines): listing URL, how "in force" was decided, counts, scans without a text layer, failures.

Scope: regulations in force (föreskrifter, incl. "föreskrifter och allmänna råd"); skip documents that are only
allmänna råd and pure repeal acts.
