# FFFS (Finansinspektionen) fetch report, run 2026-12-09

List of regulations in force
- URL: https://www.fi.se/sv/regler/fis-forfattningssamling-fffs/sok-fffs/ (old /sv/vara-register/fffs/sok-fffs/ redirects).
- The default view is Status = "Gällande" and the whole result (410 hits) is on ONE page, no paging.
  Type "Grundförfattning" = 132 base regulations in force; "Ändringsförfattning" = 278 amendments, each linking its base.
- Query parameters (canceled, active, year, categoryId, ...) via GET are ignored by the server, so the default view is used.
  Repealed regulations are therefore not enumerated (not needed).
- The 132 include 49 repeal acts and 14 allmänna-råd-only acts (still "gällande" as acts); these were skipped (skipped.txt).

Result: 69 regulations (föreskrifter, incl. "föreskrifter och allmänna råd") processed, 69 with text, 0 failures.
- consolidated: 33 (consolidated PDF, first-page "Ändringar:" list covers the newest amendment on the page)
- base+amendments: 15 (7 have no consolidated PDF on the page; 8 have a consolidated PDF that is stale and was not used:
  2010:3, 2010:7, 2011:1, 2014:1, 2014:12, 2015:1, 2023:12, 2024:5)
- base-only: 21 (no amendments listed on the search page)
- docs.csv version_note records the consolidated-through id and the newest amendment on the page.

Method / gotchas
- Script: tools/fetch_fffs.py (re-runnable, cached in raw/, 1 request per 1.1 s, fixed UA). fi.se has no robots.txt (404).
- Consolidated PDF = link text "(konsoliderad version)"; the file name alone is unreliable (fs1114k.pdf is the ORIGINAL
  of 2011:14, fs1114k-2024.pdf is the consolidated one). Some consolidated PDFs say "Ändring:" (singular) or list
  Celex ids first; the parser handles these.
- Amendments for base+amendments come from the amendment list on the page (fsYYNN.pdf) and the search page; none missing.
- FFFS 2010:3 PDFs are AES-encrypted: needed `pip install cryptography` in /home/t3/foreskrifter/.venv.
- The stale-consolidated rule: consolidated is used only if its amendment list reaches the newest amendment on the page.
- FFFS 1991:1 is a very short act (583 chars); text is complete.

Scanner verdicts (verdict x context), 2098 citations
- ok: live 1688, hist 297
- actInactive: live 53, hist 7
- noArt: live 25, hist 2
- inactive: live 2, hist 5
- unknown: live 5, hist 14
