# Municipal pilot (plan item 19) — 2026-12-10

**Decision basis, not a report for publication.** The current municipal listings yielded 27
regulations from eight municipalities (26 PDFs and one directly published HTML regulation);
two municipalities could not be downloaded. 25 candidate keys from the standard scanner
and two extra keys from checking the printed text were resolved: **22 confirmed live
references (17 in operative provisions or sorting/definition annexes; 5 solely in a
current-law information list), 4 distinct SFS typos, 1 limited transitional case, 0 legacy,
0 redirected**. The 4 typos account for 5 printed occurrences (Stockholm repeats one).
Every reviewed key was visually checked in the published PDF. No results enter the main
dataset, Lean proofs, reports, or site before the decision.

## Coverage and counts

Document scope: waste regulations (not standalone waste plans or tariffs), general local
public-order regulations, and separate ordinances under the Ordningslagen, including
market and harbour regulations; no traffic rules. Ydre publishes an alcohol-specific
ordinance but no general ordinance on its current collection page. It was manually
transcribed from its two-page scanned PDF (second page is a map). Stockholm publishes the
current general ordinances (KFS 2026:16) as HTML rather than a linked PDF; there were no
scanner candidates in that text. The older KFS PDF is not substituted for the current text.
The current municipality listing and the published version are the evidence for currency,
not a guarantee that an unlisted later decision does not exist. Map-only appendices
linked separately were excluded; mixed PDFs were read as supplied. Dals-Ed's waste
regulation also names three other Dalsland municipalities; count only Dals-Ed here.

| Municipality | Docs | Scan citations | Scan candidates | Extra | Confirmed live | Legacy | Redirected | Typos | Other | Print checked | Named-only | Requests | Fetch/extract wall (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Stockholm | 4 | 47 | 1 | 1 | 1 | 0 | 0 | 1 | 0 | 2/2 | 33 | 7 | 35.2 |
| Göteborg | 0 | — | — | — | — | — | — | — | — | — | — | 6 | 5.7 |
| Malmö | 4 | 26 | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 2/2 | 16 | 7 | 13.4 |
| Uppsala | 4 | 42 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 1/1 | 36 | 14 | 37.2 |
| Umeå | 4 | 56 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 1/1 | 33 | 8 | 30.6 |
| Arjeplog | 0 | — | — | — | — | — | — | — | — | — | — | 3 | 1.9 |
| Bjurholm | 3 | 80 | 12 | 0 | 9 | 0 | 0 | 2 | 1 | 12/12 | 22 | 6 | 19.8 |
| Ydre | 2 | 40 | 4 | 1 | 5 | 0 | 0 | 0 | 0 | 5/5 | 22 | 6 | 17.5 |
| Dals-Ed | 3 | 19 | 3 | 0 | 3 | 0 | 0 | 0 | 0 | 3/3 | 15 | 6 | 9.2 |
| Gnesta | 3 | 30 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 1/1 | 30 | 7 | 17.1 |
| **Total** | **27** | **340** | **25** | **2** | **22** | **0** | **0** | **4** | **1** | **27/27** | **207** | **70** | **187.6** |

The candidate unit is (municipality, regulation, SFS, chapter, paragraph), not each
occurrence; scanner citation rows include duplicates and named balkar. Six of Bjurholm's
candidate keys concern its bilaga 5 alone: five are confirmed stale general entries in
the current-law list, and one is not counted as confirmed because SFS 2021:750 point 2
preserves 2000:208 for incandescent bulbs manufactured before 2023. It is classified
'historical' for the pilot and is not a general reference redirect. Bjurholm's 2014:1075
appears both as an operative definition and in a table/list; the number-only candidate
includes occurrences in both appendices. The five list-only items should not be equated
with substantive obligations. Confirmed includes missing and repealed *paragraphs* of
an active act (six keys: Umeå one, Gnesta one, Ydre four).

The scanner's 340 rows are **not** a census of legal pointers: the conditional named
recognition, spaced PDF words, chapter references after rather than before the law
title, and three-digit SFS-year typos are limitations. Supplementary named-act inventory
uses an explicit vocabulary (tools/kommun_named.py) and counts names not immediately
followed by SFS digits; counts overlap with named balkar recognized in scan.py and
must not be added to 340. Named references were mostly miljöbalken, ordningslagen and
avfallsförordningen; no occurrences of renhållningslagen in the retrieved text. The
named-only lexical pass does not resolve every implied paragraph or ambiguous title.
A secondary audit of four-digit SFS numbers against the status index found a split
word in Ydre; the visual check found the corresponding old elutrustning rule. Stockholm's
three-digit year error was separately found in the extracted text.

## Concrete examples (printed, links directly to source)

1. [Dals-Ed, avfallsföreskrifter](https://www.dalsed.se/media/pizfsisk/renhallningsforeskrift-reviderad-antagen.pdf),
   1 §, p. 4: “miljöbalken (1998:808) och avfallsförordningen (2011:927)”.
   SFS 2011:927 was repealed 2020-08-01; the original transitional provisions of
   2020:614 (points 1–7) do not redirect general references. The PDF was revised shortly
   before the repeal. It remains the linked regulation on the collection page.
2. [Malmö, torghandelsstadga](https://malmo.se/download/18.7413819a18bf1f2a7976493/1700832665110/torghandelsstadga%20-%20tillg.pdf),
   7 §, p. 2: “enligt 2 § lagen (1990:1183) om tillfällig försäljning”.
   Repealed 2012-10-01, through 2012:232. The same provision also cites the old
   marknadsföringslagen (1995:450), repealed 2008-07-01; Dals-Ed's 6 § repeats the first reference.
3. [Stockholm, avfallsföreskrifter KFS 2026:12](https://start.stockholm/globalassets/start/om-stockholms-stad/politik-och-demokrati/styrdokument/kommunal-forfattningssamling/kfs-2026-12-foreskrifter-for-avfallshantering-for-stockholms-stad.pdf),
   2 § 1 f, p. 2: “13 § förordningen (2014:1075) om producentansvar för elutrustning”.
   Repealed 2023-01-01 by 2022:1276, point 2. The same PDF prints 202:614 twice
   instead of 2020:614 (pp. 1 and 2).
4. [Bjurholm, avfallsföreskrifter](https://www.bjurholm.se/download/18.7d99aaa718ab7ea8b91642b/1704262496735/Renh%C3%A5llningsordningens%20lokala%20f%C3%B6reskrifter%20f%C3%B6r%20avfallshantering.pdf),
   bilaga 1 p. 28: “Enligt förordning (2014:1074) om producentansvar för returpapper”.
   Superseded in 2019 by 2018:1463, itself repealed from 2022. The PDF also contains
   a cluster of obsolete acts in its bilaga 5, a list headed “Gällande författningar”.
5. [Ydre, avfallsföreskrifter](https://www.ydre.se/download/18.29a12e5819ed466c2af9880/1782736532980/Avfallsf%C3%B6reskrifter%20f%C3%B6r%20Ydre%20kommun%20fastst%C3%A4llda%202026-06-15.pdf),
   30 §, p. 12: “Enligt 5 kap. 18 § avfallsförordningen (2020:614)”.
   The paragraph was repealed on 2026-07-01 by 2026:678, between the council decision
   on 2026-06-15 and its commencement on 2026-10-01.

## Legal verification and reproducibility

- Verified rows: `data/kommun_pilot/verified/<municipality>.csv`. Redirects checked
  against the project catalogue and relevant successor transitional provisions.
  In particular 3 § 1998:811 redirects references to replaced provisions in a law or
  another regulation; there was no renhållningslagen case to classify here. Original
  2020:614 transitional points contain no general redirect for the repeal of 2011:927.
  The 2025:820 and 2026:678 transitional provisions also do not redirect the reviewed
  current Ydre/Gnesta definitions and sorting references. 2022:1276 preserves specific
  old permits, not the cited 13 § definition. 2022:1274 has limited transitional
  approvals and other provisions, not a general reference rule.
- Status evidence: `build/sfs_index.json` (2026-10-28 snapshot),
  `~/src/sweden-law/laws.csv`, relevant act files/övergångsbestämmelser; for repeal
  instrument missing in the local corpus, [2012:232 legislative proposal](https://www.regeringen.se/contentassets/643390b87fb34b3c939261d23c738777/upphavande-av-lagen-om-tillfallig-forsaljning),
  [SFS 2021:750](https://svenskforfattningssamling.se/sites/default/files/sfs/2021-06/SFS2021-750.pdf).
- `data/kommun_pilot/manifest.csv` records the selected source pages and PDF URLs
  with decision/effective dates (unknown dates kept explicitly unknown, not inferred
  from upload timestamps). `documents.csv` contains the actual successful documents,
  `pdfs.csv` contains hashes of the published PDFs. Per-municipality files are in
  `work/kommun/<municipality>/`: docs.csv, txt/, pdfs.csv, citations.csv, candidates.csv,
  raw/, requests.csv, time.csv, print/. `data/kommun_pilot/print_check.csv` contains
  27 visually checked keys, pages, source URL, PDF SHA256 and the saved PDFium rendering.
  For absence of candidates, no per-page print claim is made. The HTML-only Stockholm
  ordinance has no print edition in the linked current source.
- Fetcher: `.venv/bin/python -I tools/fetch_kommun.py discover` (or `more` from
  a list in work/kommun/more.csv), then `fetch` from the reviewed manifest; `offline`
  uses cached bytes only. Robots.txt checked before network requests; at least 1.1 s
  wait after each request per host, prescribed UA. PDF native text extraction uses
  pypdf; image-only Ydre manually transcribed in work/kommun. PDFium (installed in
  work/kommun/vendor) independently renders pages using tools/kommun_print_pages.py.
  Standard scan.py and candidates.py ran unmodified. Manual secondary keys and
  adjudications are in the pilot verified CSVs; the scanner outputs are kept unchanged.

## Costs and blocked sites

- **70 actual municipal HTTP requests** (including robots, redirects and failed requests).
  Search-index discovery queries excluded from this count; no crawling behind a
  block. The host request log and per-phase wall time are separately preserved in
  `data/kommun_pilot/requests.csv` and `timings.csv`; the aggregated wall seconds above
  include fetch, source inspection requests, extraction and the first failed extractor
  attempt (missing pdftotext, recovered using pypdf). The workers ran up to five
  municipalities in parallel, so these 188 s are a sum of municipal task times,
  not elapsed real time. Manual discovery, adjudication and visual checking were
  interleaved, not reliably timed per municipality. Pilot overall elapsed roughly
  10 minutes, including building tooling, checking the legal text and drafting.
  Agent token count not available.
- At the pilot rate, all 290 would require about **2,030 municipal HTTP requests**
  (70 × 29) and **1.5 hours summed fetch/extract time** (187.6 s × 29). Naive scaling
  of ~10 min elapsed per 10-municipality pilot gives roughly **5 hours of agent
  work** before dealing with gaps. Plan **5–10 hours** for retrieval + adjudication
  in batches, assuming similar citation density and a reusable fetcher; the high
  estimate allows 5–10 min of extra manual work per one of ~29–58 exceptional
  municipalities (plus shared or revised documents). This is a planning estimate,
  not a priced quote; API tokens not measured and no monetary cost attempted.
- **Göteborg**: current portal waste page and search-indexed 2026 waste PDF both
  returned HTTP 503. A general permissions page succeeded, but did not expose all
  regulations. Queue for a normal human browser; domain: goteborg.se.
- **Arjeplog**: current collection index fetched successfully, but robots.txt
  disallowed both linked PDFs under /wp-content/uploads/. No automated fetch or
  bypass was attempted. Human manual retrieval only if appropriate; domain: arjeplog.se.
- Browser/manual exceptional share: 1/10 (503) plus 1/10 (robots), i.e. 20% require a
  different/manual route for completion; not evidence that a browser will resolve them.
  Another 1/10 needed manual reading of one short image-only ordinance (Ydre).
  Small sample, not a random survey. Do not infer missing findings as zero in
  Göteborg or Arjeplog.

**Recommendation:** coverage is promising: there are real, often duplicated outdated
references even in recently adopted regulations (seven of eight retrieved municipalities
have confirmed live findings, plus Uppsala has a typo and Stockholm both). Prioritize
the dated waste and market regulations; preserve the distinct information-list and
operative categories. Scale up in batches with a human exception queue, a secondary
numeric audit, a better named-act pass, and PDF print checks. Keep out of the main site
until Max approves the municipal method and coverage.

## Addendum 2026-12-10 — browser retrieval (M0b)

The two previously unavailable municipalities yielded four officially linked
PDF texts. Unchanged scan/candidate tools and offline named/numeric audits give:

| Municipality | Docs | Citations | Candidates | Extra | Confirmed live (first pass) | Legacy | Redirected | Typos | Held | Misread | Print yes/no/unclear | Named-only |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Göteborg | 2 | 46 | 4 | 0 | 3 | 0 | 0 | 0 | 1 | 0 | 0/0/4 | 35 |
| Arjeplog | 2 | 17 | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0/0/2 | 15 |
| **Increment** | **4** | **63** | **6** | **0** | **4** | **0** | **0** | **0** | **1** | **1** | **0/0/6** | **50** |

Both waste texts have placeholder commencement dates; Göteborg's KF date is
2026-02-26 and Arjeplog's 2016 version has no established decision date. Treat
both commencement dates as unknown. The four confirmed references are first-pass
legal/text-layer assessments of the officially linked version, not cleared for
publication: PDF bytes were not supplied for independent visual checks, and
formal commencement needs verification. The held key is the 2026:507 / 3 §
1998:811 question; the misread is an amendment attribution. See
`data/kommun/evidence_M0b.md` and `data/kommun/candidates_M0b.csv` (M0-28–33).
