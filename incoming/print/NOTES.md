# Browser fetch 2026-12-10: print checks, browser-queue rows 6–11

Located in Max's Chrome (standard profile) on 10 Dec 2026; once each URL was known, the PDFs were fetched once
from his PC, sequentially, 1.5 s apart, after checking robots.txt (none disallow these paths). Text via
`pdftotext -enc UTF-8 -layout`. Multi-file texts: base first, then each amendment after a line
`=== AMENDMENT <reg> ===`. Hashes and sources in `pdfs.csv`; PDFs not committed.

| Row | File | Result |
|---|---|---|
| 6 KVFS | `KVFS-2020-2.txt` | Base KVFS 2020:2 + amendments 2024:7, 2024:13, 2025:1, 2026:7, 2026:20 (the full list on kriminalvarden.se, category Transport). Note 2026:7 and 2026:20 are new this year; check whether they reword 17 § or 18 §. |
| 7 KBVFS 2021:4 | none | **Not obtainable.** The agency's collection page links it to `stage.kustbevakningen.se/...`, which returns 404 (also the old `www` path). Site search finds no other copy. Their register (dated 2026-01-01, `globalassets/register-over-kustbevakningens-forfattningssamling.pdf`) lists 2021:4 as in force. |
| 8 KBVFS 2025:1 | `KBVFS-2026-1.txt` | 2025:1 itself is **not obtainable** (same broken stage link). New: **KBVFS 2026:1** on the same subject (fees for commissioned work), decided 23 Nov 2026, in force 1 Jan 2027; it probably replaces 2025:1. Check its repeal clause and whether the finding's reference carries over. |
| 9 AFFS | `AFFS-2023-2.txt` | Printed AFFS 2023:2 + AFFS 2025:2 (in force 2025-10-01, rewords only 2 §); 5 § unchanged. The [current collection](https://arbetsformedlingen.se/om-oss/var-verksamhet/styrning-och-resultat/forfattningssamling-affs) lists this one amendment. Printed amendment retrieved directly on 2026-12-10 after checking robots.txt. |
| 10 FFS | `FFS-2019-3.txt`, `FFS-2019-3-konsoliderad.txt` | Base FFS 2019:3 + amendments FFS 2019:8 and 2022:5 (the consolidated version names exactly these two). |
| 11 RA-FS | `RA-FS-2009-1.txt`, `RA-FS-2009-1-konsoliderad.txt` | Base RA-FS 2009:1 + amendments 2018:7, 2024:3, 2026:3 (Riksarkivet's register lists these three). 2018:7 is image-only (no text layer). 1 kap. 12 § carries no amendment reference in the consolidated text, so the base print should give its wording. |

| 22FS 1991:5 | 22FS-1991-5.txt | Image-only official PDF rendered with PDFium; visually confirmed 6 § on physical page 2 cites miljöskyddsförordningen (1989:364). Manual transcription of the provision only; status not reassessed. |
