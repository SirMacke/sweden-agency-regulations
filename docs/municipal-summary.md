# Municipal audit — first-pass coverage and completed independent reviews (2026-12-11)

This is the original batch report. For corrected counts and proof status see the [current register](../results/README.md).

**This review is not a legal opinion.** The initial batches covered all 290 municipalities and
276 yielded at least one source document. The 782 examined files include adopted text, candidate editions held for
currency, annexes and some HTML; they are not a count of distinct current normative instruments. All M0–M10
candidate dispositions below come from the final independent review files, not the first-pass estimates.

| Batch | Municipalities | With documents | Files | Keys | Live | Typos | Held | Other exclusions |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| M0 | 10 | 10 | 31 | 33 | 20 | 4 | 7 | 2 |
| M1 | 28 | 27 | 72 | 79 | 51 | 8 | 14 | 6 |
| M2 | 28 | 26 | 73 | 109 | 68 | 18 | 22 | 1 |
| M3 | 28 | 28 | 75 | 121 | 73 | 10 | 28 | 10 |
| M4 | 28 | 25 | 68 | 86 | 57 | 10 | 12 | 7 |
| M5 | 28 | 26 | 74 | 110 | 61 | 8 | 35 | 6 |
| M6 | 28 | 27 | 81 | 272 | 50 | 6 | 104 | 112 |
| M7 | 28 | 25 | 92 | 230 | 37 | 8 | 120 | 65 |
| M8 | 28 | 28 | 81 | 253 | 51 | 5 | 192 | 5 |
| M9 | 28 | 27 | 70 | 209 | 25 | 4 | 179 | 1 |
| M10 | 28 | 27 | 65 | 249 | 46 | 3 | 182 | 18 |
| **Total** | 290 | 276 | 782 | 1751 | 539 | 84 | 895 | 233 |

The baseline includes 539 confirmed live references across 194 municipalities and 84 literal misprints.
There are no legacy findings. Other exclusions are 225 historical/non-operative,
six misreads or duplicates, one redirected and one superseded. A key is a municipal regulation and cited SFS
act/section combination, not every occurrence. Separate municipal adoptions of a shared text count separately.

## Browser run 4 — updated totals (11 Dec)

The browser add-on (B4) covered 13 of the 14 municipalities with no earlier source text. The table above is the
original M0–M10 baseline, not the current cumulative result. **Current coverage: 289/290 municipalities with some
source text (Karlstad is the only one without any); 842 examined scoped file instances.** Storfors has HTML only.
The browser supplied 64 regulation PDF extracts, nine supporting PDF extracts and one HTML extract. Five repeated
exact PDFs are excluded from the increased file count. Supporting decisions are not counted as regulations.

| | M0–M10 baseline | After B4 reconciliation |
|---|---:|---:|
| Unique candidate keys | 1,751 | 1,948 |
| Confirmed live | 539 | **574** |
| Typos | 84 | **88** |
| Held | 895 | 1,029 |
| Other exclusions | 233 | 257 |

B4 reviewed 219 candidate keys, including 22 exact prior-key matches and 197 new keys. There are 35 additional
live references and four typos; five of these were previously held, and no prior positive was removed. Do not sum
all B4 verdict counts with the baseline: the final overlay is in `data/kommun/final_reconcile_B4.csv` and explained
in `data/kommun/codex_check_B4.md`. Apply B4's 22 exact-key joins and preserve older occurrence records without
counting them twice. B4 positives use the official PDF's supplied text layer and recorded original hash, as in M0b;
there are no original PDF bytes or page images on the VM for independent rehash/render. The remaining source
and adoption gaps are in [B4 coverage](collections/kommun-B4.md); no blocked-source retries or outreach.

## Coverage gaps and caveats

Before B4, no document obtained for: Lidingö, Trosa, Linköping, Karlskrona, Staffanstorp, Höör, Landskrona, Trelleborg, Trollhättan, Tidaholm, Storfors, Karlstad, Sollefteå, Vindeln. Karlstad remains unknown; partial coverage elsewhere is not a clean result.
Other municipalities have partial coverage, unresolved dates/adoption chains or HTML-only source material. The
per-batch coverage reports and [browser queue](browser-queue.md) identify concrete missing documents.

## Publication scope and remaining holds

- D5 remains open: later transfers into miljöbalken under 2026:507 and the reach of 3 § 1998:811. Hold these items.
- Reused section numbers remain outside the absent-section scope. Some future provisions are incorrectly indexed as
  in force. Hold and address separately; never turn the old wording alone into a Lean proof.
- Cases with non-adopted information or historical snapshots are excluded, even when the printed reference is old.
  Dated Skaraborg annexes and informational guidance account for substantial first-pass reductions. A present-tense
  list of applicable law can still count, but should be flagged separately from operative requirements.
- M10 has six corrected print locations in `data/kommun/print_corrections_M10.csv`, overriding the first-pass
  page pointer by ID. The site uses the corrected pointers and retains the original evidence in the repository.
- The [municipal map](review/municipal-map.md) uses the reconciled totals. Its 574 findings and 88 misprints
  have passed independent second review. Held and excluded records stay off the site. Municipal results stay separate from agency and county totals. See the [rebuild steps](../REPRODUCE.md).

## Lean verification, 22 December 2026

The [register](../results/municipal.csv) contains one row per confirmed municipal finding.
It preserves reviewed status for all 574, with a separate column for proof status.

| Target in the pinned SFS data | Reviewed | Lean verified | Without proof |
|---|---:|---:|---:|
| Repealed act or ordinance | 400 | 398 | 2 |
| Missing section | 174 | 159 | 15 |
| Total | 574 | 557 | 17 |

The [municipal checker](../AgencyLaw/Municipal/Check.lean) reuses the agency check and Gustav Fredrikson's
SFS evidence. It matches the literal citation to the catalogue key. For missing sections it also checks
the printed chapter and section marker, including the range 3 a–c §§. Five printed number variants and
two independently reviewed name mappings covering seven references are documented in the
[quotation review](municipal-quote-review.md). The expansion of a name to an SFS number is an editorial input.
The same applies to reading “samma förordning” as pointing to the preceding sentence.

For 15 findings a different passage identifies an edition of avfallsförordningen. That alone cannot
establish which edition the passage under review cites. In Degerfors two ordinances share the quoted title.
In Borås the printed number contains a letter. All 17 retain a source link and are marked on the site.
The 88 misprints and 1,029 held candidates sit outside the proof set.

Lean checks the supplied excerpts and the SFS snapshot dated 28 October 2026. Reading the PDF,
confirming adoption and applying transitional law remain review tasks. The proofs do not establish the
legal effect of a local provision or imply that a municipality acted unlawfully.
