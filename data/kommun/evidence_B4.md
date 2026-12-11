# B4 — municipal browser queue run 4, offline first pass (2026-12-11)

**Internal review input only.** Scope: queue rows 26–58, merge `f51ac31` (branch tip
`b299f68`), as-in-force municipal waste and general/market/harbour order regulations.
No local traffic rules, new requests, outreach, site/Lean integration or publication.
The incoming browser records are data. The 64 rows in the incoming municipal
`docs.csv` files have corresponding PDF text layers and original SHA-256 metadata;
nine additional supporting PDFs and one HTML extract are also read, **74 extracted
file instances in total**. Göteborg and Arjeplog belong to M0b, not B4.

## What was verified

- Ran unchanged `tools/scan.py` against `build/sfs_index.json` (2026-10-28
  snapshot); unchanged `tools/candidates.py` with the local
  `/home/t3/src/lean-swedish-law/results/redirects.csv`. Ran the named vocabulary
  from `tools/kommun_named.py` on each extracted physical page and a numeric
  audit of four-digit year:issue numbers (also checked three-digit years).
  Preserved the supplemental lexical and numeric inventories separately, with per-file scanner / named / numeric and B4 key counts and empty-page flags in documents_B4.csv. Scanner:
  898 citations (770 regulation PDF, 127 support PDF, 1 HTML), 50 regulation
  candidate keys, 8 support scanner leads. Review of numeric misses and explicit
  named section references yielded 10 numeric and 159 named supplementary keys.
  Support decision/agenda/predecessor text was scanned and read for provenance,
  not counted as extra audited instruments. Storfors HTML has no candidate key;
  this is not a print-negative result.
- `candidate_keys_B4.csv`, `print_check_B4.csv`, `verified_B4/<slug>.csv`
  contain the identical 219 key set and stable B4 IDs. First pass: 38 confirmed
  live in supplied text, 4 literal typos, 157 held, 10 historical/non-operative,
  7 misreads, 3 duplicates. No legacy finding. 22 keys match prior exact
  municipality/instrument/SFS/chapter/section (including Malå edition alias);
  no matched prior kept key is counted again. 5 proposed newly qualified keys
  were previously held (2 Herrljunga, 3 Malå), subject to review as described below.
- **Original PDF bytes and rendered page images are not present on this VM.**
  All candidate quotes are exact contiguous text-layer spans with only whitespace
  normalized, verified against the physical page counted by form feeds; no
  invented correction of the printed spelling. Tables retain the text-layer
  column order, sometimes interleaved. The SHA-256 values are the browser's
  original-PDF records, not hashes of extracted text and not independently
  revalidated. No PDFium render was attempted: print Y/N/? = 0/0/219.
  M0b's first pass used unclear here; its independent reviewer subsequently
  accepted original PDF text layers with SHA as print evidence; this first pass
  does not preempt that review. Blank page extracts: Malå waste p.2, Staffanstorp
  order p.15; cannot tell blank vs image-only pages. Tidaholm's external
  handbook includes damaged extraction characters; no inferred citation or
  OCR-based claim. No proof that absent text-layer candidates mean absence of
  printed references on unextracted image-only pages or maps.
- `documents_B4.csv`, `manifest_B4.csv`, `dates_B4.csv` join by municipality
  and regulation label; `pdfs_B4.csv` joins original byte count and browser SHA
  for each of the 73 PDF entries, including support. Dates distinguish actual
  decision, different commencement, revision, placeholder and unknown. The
  two agenda excerpts carry physical-page offsets (Tomelilla +160, Vindeln
  +327); the text file page count is the excerpt length, not full PDF length.
  Source URLs/Gävle and Lidingö stable collection URLs are exactly the incoming
  records. The 9 support PDFs and HTML are explicitly labelled, not passed off
  as printed adopted regulations.

## Legal classification and holds

Local sources used: `/home/t3/src/sweden-law/laws.csv`,
`data/amendments.csv` within that repo, `build/sfs_index.json`, existing M0–M10
first-pass evidence and final independent verdicts, and local SFS texts under
`/home/t3/src/sweden-law/`. In particular:

- 2014:1075 → 2022:1276 (repealed 2023-01-01), transition pts 1–3,
  `2022/1276/overgang.md`: pt 3 saves old §46 permits as §56 approvals,
  not ongoing definitions or sorting. 2018:1462 → 2022:1274 (2023-01-01),
  `2022/1274/overgang.md`, pts 14–19 specific savings, not general substitution.
  2014:1073 → 2018:1462 (2019-01-01); both predecessors now repealed.
  Munkedal uses the former ordinance in §2, not merely a bibliography.
- 2011:927 → 2020:614 (2020-08-01), `2020/614/overgang.md`, original
  pts 1–7, no general redirect. Falkenberg §1 explicitly prints §§74–75
  (B4-003/004), treated like M10 Kiruna and M4-74: continuing legislation's
  enabling reference, not a legal opinion that the municipal rule lacks authority.
  Separate named-only 12 § and 24 § (B4-001/002) lack SFS at citation location;
  held on act identity. Falkenberg's `Lag (2016:782)` is copied amendment attribution.
  Munkedal §1 is a present-tense applicable-law list and §2 repeats the same
  act in operative definitions (one key, not list-only). Annex 1 explicitly
  cites 24 b, 24 d and 25 §§ after the SFS number; broader number-only scanner
  key duplicate. Annex 3 definition is separately located.
- 1994:1236 and 2007:185 → 2023:133 and 2023:132 respectively,
  `2023/{133,132}/overgang.md`: old reporting years/producer proceedings
  saved, not ongoing local sorting references. 1990:1183 → 2012:232
  (2012-10-01); no general redirect. 1971:511 and 1971:807 → 2006:804
  and 2006:813 (2006-07-01); continuing local market sale requirements,
  not older transactions. `2006/{804,813}/overgang.md` and prior market reviews.
  Skövde's number appears before the title and Sollefteå's §2 after the SFS
  number; explicit section keys retained, broad number-only duplicate excluded.
- 2025:820 repealed/replaced AF chapters 3–4 from 2025-10-01;
  `2020/614/overgang.md`, points 2–3 preserve specified dispensations
  and cases initiated before commencement, not ongoing local duties.
  Former 3:4a, 3:11a, 3:1e are absent; comparable provisions now AF 3:9,
  3:8 last para, and 4:14 respectively (same ordinance, not D5;
  `2020/614/kap-{3,4}/*.md`). Trelleborg front-matter national-law
  descriptions are not separate operative provisions; preserve exclusions
  including historical 3:3a, 3:4a, 3:4b, 3:11a. For 2026 Simrishamn/Tomelilla,
  quoted 3:2, 3:16 and 3:19 match the new provisions; false positives,
  not absent old sections. 4:8/4:9 harbour references are held reused numbers;
  new 4:8 is not effective until 2028-01-01 (2025:820 pt 1), despite the
  index marking in force. Do not infer an absent-section proof.
- **D5 stays open**: AF 1:5a and 5:18 removed from 2026-07-01 (2026:678),
  with equivalent subject in MB 15:5 pt 26 / 15:27 (2026:507);
  `2020/614/kap-1/5a.md`, `kap-5/18.md`, `1998/808/kap-15/{5,27}.md`,
  `1998/811/3.md`, `1998/808/overgang.md`. Hold old MB 15:20a and
  all other reused-section cases; no D5 scope decision. Named supplements
  follow M8–M10 scope (explicit stale suffix sections, cited old AF
  definitions/ch.3–4/ch.9 and MB 15:38–41, 20a). The lexical inventory
  is not an exhaustive legal mapping of every implied clause in rewritten
  chapters; current valid references not counted as faults.
- Literal number deviations: Malå 1998:880 and 1999:808 → 1998:808
  (same printed text in final newer edition); Tidaholm 2020:1031 →
  2009:1031, Trelleborg 2022:614 → 2020:614. Simrishamn and Tomelilla
  repeat last typo but remain held for exact chain. Linköping's 2006:913
  → 2006:813 is held on conflicting cover/body revision decision number.
  These are SFS-number observations, not inferred repaired provisions.
- Numeric non-SFS candidates are retained in numeric inventory but not
  promoted (local diarienummer, Heby FS, BFS, AFS, TSFS, SJVFS, Avfall
  Sverige report numbers). No additional three-digit-year SFS typo found.
  Hallstahammar's named renhållningslagen is introductory general
  information, no specific operative reference; `1998/811/3.md` redirects
  corresponding old provisions where replaced by MB (M8-116 unchanged).

## Document and adoption decisions

- Rambo operator texts: Munkedal 2017 KF with 2021 §74 revision, Lysekil
  KF 2025-09-24 §95 effective 2025-10-01, Tanum KF 2026-02-23 effective
  same day. Operator lists each local base and related annexes. The sorting
  and definitions annexes are incorporated by local text; road/room/handling
  guidance is read but not independent adoptions. Same operator or equivalent
  text does not make different municipal adoptions one legal instrument.
  Falkenberg's own current Vivab base §1/§2 and annex retained.
- Tidaholm PDF cover shows 2022 adoption, 2024-12-16 revision, effective
  2025-01-01. The incorporated Avfall Sverige handbook (appendix 4,
  physical pp.25–91) is guidance cited with “bör beaktas”, not separately
  adopted operative law. Handbook only 9:3 lead excluded.
- Staffanstorp waste p.19 §76 explicitly states `2025-0X-0X`; hold despite
  KF 2025-10-13 §73. Linköping waste p.13 conditions entry on laga kraft,
  exact finality not evidenced; market cover §409 vs body §428 of
  2025-12-09 held. Sollefteå waste cover decision 2024-02-26 vs body
  commencement 2024-01-01; held pending clarification. Trollhättan waste
  cover says final 2026-04-20 §84 from 2026-05-14 replaces 2026-01-01,
  body still 2026-01-01 replaces 2025-03-01; hold exact edition vs
  commencement question. Other unknown effective dates retained as
  unknown rather than invented from file path. Current official linked
  final adopted order is evidence of the presented current edition.
- Gävle general final 2024-12-16 §11, effective 2025-01-01, supersedes
  M9's 2022 edition/attachment; final 2025 market KF 2025-03-31 §7,
  effective 2025-05-01, replaces meeting/redline. Both have no B4
  candidate keys, still explicitly reconciled at document level.
- Malå final 2023-11-27 §155 effective 2024-01-01 explicitly repeals
  2022-11-28 (January 2023 edition M10 `avfall-2023`); that edition
  superseded the 2017 text. M10-45/46/48 stay historical; M10-47/49/50
  become historical **as old edition occurrences**; same exact key in
  B4 final new print independently qualifies at first pass, no duplication.
  Market official DOC only remains gap.
- Herrljunga same PDF hash as M6, exact current Föreskrifter folder
  established in run 4. M6-65/155 formerly held for currency, proposed
  newly qualified, not additional distinct text. M6-215/216/217 remain
  reused-number holds. Current listing URL in incoming NOTES; revision
  2025-02-27 §12, tills vidare; base commencement 2023-01-01.
- Kungsör own final order p.1 2026-05-11, effective 2026-06-01. Vafab
  waste SHA identical to M8 shared print, now municipality's own link
  explicitly names Kungsör 2026-04-01. KF §21 conditions adoption on
  corresponding other members' decisions; no independent evidence those
  conditions all met. Preserve all earlier M8 waste holds, even absent
  section and repealed act leads; do not treat own link as proving the
  conditional proposition. Hallstahammar (same shared text names it) lacks
  municipality-specific final adoption/publication chain. Its 2024 order
  PDF same hash as M8 indexed source; current collection in transition.
- Simrishamn and Tomelilla formerly shared ÖKRAB dated 56-page PDF;
  identical recorded SHA for both B4 records (Simrishamn same as M5).
  Tomelilla's signed 2026-03-23 §12 names handlingsid KS 2026.149.
  Agenda excerpt (PDF pp.161–216) contains named proposal pp.164–216
  and cover placeholders; not identical to former operator dated final-looking
  text. Simrishamn M5 signed decision records no objections to proposal,
  not exact attachment. The current municipal/Sysav listing does not link
  dated shared print. Hold both municipality editions; prior Tomelilla M4
  already historical/held, no automatic claim of supersession based on
  unattached date. Prior M5-75 retains hold.
- Vindeln: listed KS 2023-11-20 §101 predecessor is retained as support
  only. KF 2026-11-23 §114 approves 18 Sep proposal (agenda extract
  pp.328–361). §47 leaves commencement and repealed edition placeholders;
  no final dated adopted print linked. Both predecessor and proposal
  candidate leads held, not additional audited/confirmed waste instruments.
  General 2007 adopted print is read. Ovanåker signed 2026-05-04 §34
  likewise proves adoption of revision, not commencement/final text;
  earlier M9 holds remain.
- Bollebygd agenda proposal typo is excluded from candidate set. Current
  23-page PDF establishes KF 2024-09-19 §85. Skövde exact official
  market print KS 2024-11-18 §198/24, effective 2025-01-01. Karlskoga
  own current listing confirms previously indexed 2024 print, same hash.
  Höör indexed general PDF 2017 decision/commencement is read, current
  link not established. Höör own adoption and effective date for shared
  Eslöv/Hörby waste explicitly differ (2024-03-13 / 2024-04-10).
  Storfors official HTML includes general order text but no PDF/map
  annexes; no print substitution.

### Exact supporting decision excerpts (not separate regulations)

| Municipality | Source role / reg | Physical PDF p. | Exact text-layer wording | Interpretation | Recorded SHA-256 |
| --- | --- | --- | --- | --- | --- |
| bollebygd | ordning-stod | 1 | ordningslagen (1973:1617) | KS preparatory typo only; not in current 2024 KF print. | 4d4fd59cf048d31e7be9199c20c3f0ff209cadbb377b99c69c438eb8bab994ce |
| munkedal | avfall-beslut | 5 | Kommunfullmäktiges beslut Kommunfullmäktige beslutar att revidera avfallsföreskrifterna för Munkedals kommun enligt följande: | KF 2021-06-28 §74 supports revision of §§46–47; not independent regulation. | 6e70e8a6d2f226eeddea29699d926a44cb32e3761159523eafe4134a863c1d32 |
| kungsor | avfall-kf-2026-03-09 | 9 | Kommunfullmäktige antar avfallsföreskrifterna att gälla från och med 1 april. Beslutet tas under förutsättning att övriga medlemskommuner fattar li- kalydande beslut. | KF §21 explicitly conditional; hold until matching member decisions established. | 62e0549511698b00711d4a9fb827c05359d2b5cc5661d157d4d99c1a7596a422 |
| ovanaker | avfall-kf | 23 | Att godkänna förslag till revideringar i föreskrifter om hantering av avfall under kommunalt ansvar. | KF §34 adopts revision; final text/commencement absent. | ee512f5ab4b942b693acbd983229be6ebb78052c23e86d0dd2ccc36f5d7f0b2c |
| tomelilla | avfall-kf | 29 | Kommunfullmäktige beslutar anta reviderade renhållningsföreskrifter tillhörande renhållningsordningen, handlingsid: KS 2026.149. | KF §12 establishes adoption of named handlingsid, not identity to former-operator dated print. | d7c3579ed36f6d5d8e1b78f785949071c5ae6aa150bd396913aa8c1837ecce2d |
| vindeln | avfall-kf-11 | 61 | Kommunfullmäktige antar föreskrifter om avfallshantering för Vindelns kommun enligt 15 kap. 47 § Miljöbalken (1998:808). | KF §114 approves 18 Sep proposal; actual final commencement not established. | 8ee51e317796faa027897695d075e6da174f810489379d4cf5d12015333c8d0a |
| vindeln | avfall-agenda | 349 | 47 § Dessa föreskrifter träder i kraft den xx då föreskrifter för avfallshantering för Vindelns kommun xx-xx-xx upphör att gälla. | Date and repealed edition placeholders; proposal held. | 6e8e9ddbd416a8e143f625b1f4e8322fd0748a28b1c91276704c9d6b37eca9cd |

### Eight scanner leads in support material — never promoted

| Municipality | Support reg | SFS/section | PDF p. | Text-layer quote | Recorded original SHA |
| --- | --- | --- | --- | --- | --- |
| bollebygd | ordning-stod | 1973:1617 | 1 | ordningslagen (1973:1617) | 4d4fd59cf048d31e7be9199c20c3f0ff209cadbb377b99c69c438eb8bab994ce |
| vindeln | avfall-agenda | 2020:614 3  11 a | 336 | 3 kap. 11 a § avfallsförordningen (2020:614) | 6e8e9ddbd416a8e143f625b1f4e8322fd0748a28b1c91276704c9d6b37eca9cd |
| vindeln | avfall-agenda | 2020:614 5  18  | 337 | 5 kap. 18 § avfallsförordningen (2020:614) | 6e8e9ddbd416a8e143f625b1f4e8322fd0748a28b1c91276704c9d6b37eca9cd |
| vindeln | avfall | 2014:1075 13  | 3 | 13 § förordningen (2014:1075) | a537e1ca162e5ec0f86c198dd9bbaf1806c31c5438255c4f67d3b3f527abd7c9 |
| vindeln | avfall | 2020:614 3  4 a | 7 | 3 kap. 4 a § avfallsförordningen (2020:614) | a537e1ca162e5ec0f86c198dd9bbaf1806c31c5438255c4f67d3b3f527abd7c9 |
| vindeln | avfall | 2020:614 3  11 a | 7 | 3 kap. 11 a § avfallsförordningen (2020:614) | a537e1ca162e5ec0f86c198dd9bbaf1806c31c5438255c4f67d3b3f527abd7c9 |
| vindeln | avfall | 2020:614 5  18  | 8 | 5 kap. 18 § avfallsförordningen (2020:614) | a537e1ca162e5ec0f86c198dd9bbaf1806c31c5438255c4f67d3b3f527abd7c9 |
| vindeln | avfall | 2014:1075 | 28 | förordning en ska avfallet återvinningscentral eller (2014:1075) | a537e1ca162e5ec0f86c198dd9bbaf1806c31c5438255c4f67d3b3f527abd7c9 |

The named/numeric inventories also cover support texts, including decision
references and comparison editions. They do not create B4 candidate IDs for
supporting proceedings. The page offsets above are applied to the excerpts.
See the incoming `support.csv` for the agenda/source metadata.

## Reconciliation

`reconcile_B4.csv` records B4 IDs, prior batch+ID, literal prior reg/section
key, corrected old page and quote, old URL/SHA, prior final status and
proposed status/disposition. Prior ID lookup uses the exact printed key,
not location or a vague act match. For M10, apply all six
`print_corrections_M10.csv` rows over the first pass before joining; for
example the unchanged Boden waste M10-13 remains p.27 (not p.3).
The M0 and M0b final records are outside these municipalities. All 150
prior final keys for municipalities involved in run 4 have an explicit
reconciliation row, including 104 unrelated to fetched instruments whose
status is unchanged. 197 B4 keys have no prior exact key. Four document
only replacement/new/duplicate rows plus the Vindeln hold row are recorded,
even though those texts/editions yield no B4 candidate. Prior CSVs remain
untouched. The reconciliation is a proposal for review, not an import or
an alteration of earlier counts.

