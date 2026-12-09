# BFS (Boverket) - fetch report, 2026-12-09

List of in-force regulations: `GET https://api.boverket.se/forfattningssamling/v1/forfattningar?upphavd=nej`
(Accept: application/json; 131 items = 53 grundforfattning, 63 andringsforfattning, 9 allmant_rad, 6 andrat_allmant_rad).
The unfiltered list (466 items) gives every amendment of a base. api.boverket.se has no robots.txt (404); rinfo.boverket.se
serves none either (SPA redirect). 1 request per 1.1 s, UA `Mozilla/5.0 (compatible; research-crawler/0.1)`.
Script: `tools/fetch_bfs.py` (cached under `raw/`; `--refresh-lists` re-reads the two lists).

Scope: 53 in-force bases minus 3 pure repeal acts (BFS 2018:13, 2022:5, 2023:8) = 50 regulations, all 50 got text.
allmänna råd-only items (allmant_rad / andrat_allmant_rad, 15 in force) are skipped. Failures: none (one transient PDF timeout, retried).
Skipped oddity: BOFS 2000:4 is flagged in force, but its base BOFS 1986:72 is not in the in-force list, so no regulation to attach it to.

text_kind: api-fulltext 38, consolidated 2, base+amendments 4, base-only 6.

Is the API full text the current consolidated wording? Not reliably.
- `/innehall/html` of a BASE is always the ORIGINAL wording (BFS 2020:5 base still has pre-amendment text).
- `/innehall/html` of an AMENDMENT is sometimes the whole regulation as amended (BFS 2025:16 for 2020:5, 2026:6 for 2024:4,
  2025:10, 2025:15, 2026:18, 2018:10, 2013:9, 2015:5) and sometimes only the amendment act (BFS 2021:3, 2026:2).
- Amendments that reprint the regulation say "Författningen kommer därför att ha följande lydelse" (field `omtryck` = true).
Method: per base, anchor = newest of {base, amendment whose text is whole (that phrase, or >= 50% of the base's word 4-grams),
amendment with a "Konsolidering" PDF}; later effective amendments are appended after `=== AMENDMENT <reg> ===`.
"Whole" amendments from PDF count as `consolidated` (BFS 2011:19 via 2013:6; BFS 2017:2 via agency Konsolidering through 2022:1).
`base+amendments`: BOFS 1984:8, BFS 1990:27, BFS 2013:3 (anchor 2015:4 reprint + 2025:3), BFS 2016:10 - later amendments are
appended, so superseded and new wording both appear (scanner may flag cited acts in replaced text).

Gotchas
- Amendments with ikraft after 2026-12-09 are excluded and listed in version_note (BFS 2026:9 has 5 amendments for 2027-2033;
  BFS 2025:2 has BFS 2026:8 from 2027-01-01).
- Old BOFS/BFS PDFs (1984-2001) extracted with pypdf; soft hyphens ("bostadsfi­ nansierings...") break some act names, which
  explains part of the `unknown`/`actInactive` noise there. Text is born-digital, none was empty.
- Titles are the API's `titel` minus trailing ";".
- Includes regulations titled "föreskrifter och allmänna råd": the allmänna råd parts stay in the text.

Scanner (`citations.csv`, 465 citations over 50 regulations), verdict x context:
ok/live 309, ok/hist 116, actInactive/live 30, actInactive/hist 5, unknown/live 4, unknown/hist 1; no inactive or noArt.
