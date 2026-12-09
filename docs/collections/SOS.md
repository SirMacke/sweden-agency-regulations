# SOS: Socialstyrelsen's own regulations in force (SOSFS + HSLF-FS decided by Socialstyrelsen)

Snapshot 2026-12-09. Script: tools/fetch_sos.py (re-runnable, cached in work/SOS/raw/). Details in work/SOS/summary.json.

## How the list was obtained
- Base list: Socialstyrelsen's own "Förteckning över den 1 januari 2026 gällande författningar m.m. som Socialstyrelsen
  beslutat" (publication 2026-4-10238, PDF) = 110 base regulations + 190 amendments in force at 2026-01-01
  (18 c § författningssamlingsförordningen list). 2009:16 is folded into 1999:26.
- Updated to today with HSLF-FS published after the cut-off: Socialstyrelsen webbkarta (publication pages) and the JSON
  embedded in kunskapsguiden.se/gemensam-forfattningssamling (Authority = Socialstyrelsen); each PDF read for
  "träder i kraft" and "upphävs". New: 2025:52, 2025:58, 2026:3, 2026:10, 2026:35, 2026:36, 2026:41; amendments
  2025:54, 2025:57, 2026:27, 2026:31, 2026:32, 2026:42, 2026:44. Not found by any source = not covered (see gotchas).
- Excluded: 11 allmänna-råd-only bases (SOSFS 1982:13, 2001:8, 2006:4, 2007:17, 2008:32, 2011:12, 2012:3, 2013:1,
  2014:2, 2014:6, HSLF-FS 2019:30; incl. 2026:34 which amends 2014:6), pure repeals, and SOSFS 2006:9 (repealed by
  HSLF-FS 2025:52 from 2026-01-15). Other agencies' HSLF-FS excluded.

## Counts
- 104 rows in docs.csv: 101 in force today + 3 decided but NOT YET in force (HSLF-FS 2026:35, 2026:36, 2026:41; marked
  in version_note). 2026:35/36 replace SOSFS 2012:6 and 2002:9 on 2027-03-01 (both still included, noted).
- text_kind: consolidated 57, base+amendments 7, base-only 40. 0 download failures.
- Consolidated = Socialstyrelsen's "konsoliderade föreskrifter" HTML page, used only when its "Ändrad: t.o.m." /
  amendment list covers every amendment in force. 5 consolidated pages were stale and rejected (SOSFS 2005:21,
  2009:15, HSLF-FS 2021:8 etc.) -> base+amendments. Amendments not yet in force (2026:27 on 2023:33) are not in the
  consolidated text; 2026:42 (on 2025:51) and 2026:44 (on 2026:10) are appended as amendments, flagged in version_note.

## Gotchas
- SOSFS 1996:21 PDF is image-only (scanned): no text, needs OCR (none installed); the row exists but is empty.
- HSLF-FS numbers 2026:46+ and any not in webbkarta/kunskapsguiden snapshot could be missing (latest SOS item seen: 2026:45).
- Amendment PDFs contain only the changed provisions; base+amendments texts are not a merged version.

## Scanner (tools/scan.py), verdict x context (974 citations)
ok/live 895, ok/hist 39, actInactive/live 28, actInactive/hist 5, noArt/live 5, unknown/live 1, unknown/hist 1.
