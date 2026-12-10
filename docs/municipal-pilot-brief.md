# Brief: municipal pilot (plan item 19)

Goal: measure how many references to repealed SFS law municipal regulations contain, and what it costs to check
them, so Max can decide whether to cover all 290 municipalities. **Nothing from the pilot goes on the site or into
`data/findings.csv` until Max has seen the pilot summary.**

## Scope

- About 10 municipalities of different size and region: Stockholm, Göteborg, Malmö, Uppsala, Umeå, and five small
  ones from different parts of the country (suggested: Arjeplog, Bjurholm, Ydre, Dals-Ed, Gnesta; replace one if
  it has no författningssamling online and say why).
- Two document types only, as currently in force: **avfallsföreskrifter / renhållningsordning** and **lokala
  ordningsföreskrifter** (allmänna lokala ordningsföreskrifter and any separate ones under ordningslagen 1993:1617,
  e.g. for fireworks or begging). Skip local traffic rules (they are in RDT).
- Source: each municipality's own författningssamling or regulation page. Current text including amendments; note
  the decision date (KF beslut) and the in-force date.

## Pipeline (as Phase 2)

1. Fetch: `tools/fetch_kommun.py` → `work/kommun/<kommun>/docs.csv` + `txt/` (+ `pdfs.csv` with URL and sha256).
   Polite rules in `AGENTS.md`. Sites that block the server: list them for `docs/browser-queue.md`.
2. Scan: `tools/scan.py` + `tools/candidates.py` (scanner as of 50258ed; titles without SFS numbers are common in
   municipal texts, so also record named acts without a number, e.g. "renhållningslagen", for the summary).
3. Verify per `docs/verify-brief.md` into `data/kommun_pilot/verified/<kommun>.csv`; print check against the
   municipality's published PDF into `data/kommun_pilot/print_check.csv`.
4. Redirect rule as always: a clause covering "lag eller annan författning" covers municipal regulations too.
   Known: renhållningslagen (1979:596) was repealed by 1998:811 on 1 Jan 1999, and 3 § 1998:811 redirects references
   in "en lag eller någon annan författning" to miljöbalken, so such references are redirected, not findings (still
   worth counting). Avfallsförordningen (2011:927) was repealed on 1 Aug 2020 by 2020:614; check its transitional
   provisions for a redirect before treating references as findings.
5. Lean and report only after Max's go-ahead.

## Output: the pilot summary (`docs/municipal-pilot-summary.md`)

- Per municipality: documents found, citations, candidates, confirmed (live/legacy), redirected, typos, print-check
  results, named-act references without numbers.
- 3–5 concrete examples, quoted.
- Cost: requests and wall time per municipality, agent tokens if known, share of sites needing a browser; an estimate
  for all 290, with its assumptions.
