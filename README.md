# sweden-agency-regulations

**Local draft.** Lean ran out of memory checking Jämtland (LST23) under the 16 GB limit.
The new proof totals are provisional. Keep this draft offline until verification and visual review.

Swedish agency regulations (myndighetsföreskrifter) checked for references to SFS acts and sections that are no
longer in force, with all 711 references in the [agency register](results/findings.csv) proved in Lean 4. Built on Gustav Fredrikson's
[lean-swedish-law](https://github.com/GustavFredrikson/lean-swedish-law), which does the same for the statute book
itself.

Across central agencies, the Riksdag and county boards, 85 of the 91 regulation collections have been checked at least in part
(3,720 regulations, 20,488 citations). They contain
**711 references to law that is no longer in force**, in 484 regulations. **567** of them are in provisions that
still apply; the other 144 are in regulations for schemes that have ended. One example: Finansinspektionen's
FFFS 2007:17 says an exchange's disciplinary board votes "according to 18 § förvaltningslagen (1986:223)", an act
repealed in 2018. The check also found 77 misprinted SFS numbers and 5 places where an agency's consolidated
version differs from the printed regulation.

Browse the findings on the [page](https://sirmacke.github.io/sweden-agency-regulations/), or read the report:
[RAPPORT.md](RAPPORT.md) (svenska) or [REPORT.md](REPORT.md) (English).

**Pilot with partial coverage, 25 December 2026.** All 21 county boards are represented. Six central collections are still
outside the published counts. A red or green box can cover just part of a collection. No lawyer has reviewed the
results, and no agency or municipality has been contacted.

## Citation review (24–25 December 2026)

The [new section](https://sirmacke.github.io/sweden-agency-regulations/#lagstod) lets you compare each citation with its source.
A [separate review in Swedish](docs/hanvisningsfel.md) identifies **27 decisions** that misstated or
incompletely cited the power to issue regulations. It also examines **two fisheries rules** where the
EU articles changed later. One Swedish rule still quotes a daily amount in euros where the EU article
now uses weight or a count of salmon. The [citation register](results/reviewed-citations.csv) links
each observation to its printed page. It also covers **11 citations of repealed EU rules**. These assessments have no Lean proofs and leave the totals unchanged.

## Municipalities

Separately, we have investigated local waste and public-order regulations in all 290 Swedish municipalities.
**289/290** yielded source text (Karlstad is missing), with **614 confirmed live references**, **97 misprints**
and **17 separate statements of legal basis**. The municipal findings have passed
independent second review. The [municipal map](https://sirmacke.github.io/sweden-agency-regulations/#kommun-karta)
links to the [records](https://sirmacke.github.io/sweden-agency-regulations/#kommuner). Lean checks **599 of 614** municipal findings. The
[proof register](results/municipal.csv) marks the other 15 as unproved because the quotation alone cannot
identify the edition. Municipal totals are separate from agency and county totals. Coverage is partial. See the
[municipal audit summary](docs/municipal-summary.md) and [boundary source](docs/review/municipal-map.md).

## How an agency finding reaches the Lean register

1. **Text.** The current text of each regulation in force, from the agency's site. Where the site can't be read by a
   script, the text comes from the [lagar](https://github.com/jacksonmafra-umain/lagar) corpus.
2. **Scan.** Fixed rules, no language model, find every SFS citation and look it up in lean-swedish-law's structure
   of the statute book.
3. **Verify.** An AI agent reads each candidate in context and drops quotations, transitional clauses and
   references that a later act redirects. Since Phase 2, a second review checks every confirmed finding: from batch 7 a fresh Codex agent gives the
   verdict, and Claude Opus checks the uncertain items, every drop and every redirect question.
4. **Print check.** Each finding is checked against the official printed regulation. Only matches are published.
5. **Proof.** Each finding becomes Lean code, and the Lean kernel checks it.

## Proved vs. not proved

- **Lean-verified agency references** ([`results/findings.csv`](results/findings.csv)). The Lean kernel proves that the quoted
  words contain a number or title and that the cited act or section is not in force (or doesn't exist) in the SFS data.
  Reviewers identify the act behind a title. These checks do not establish that a rule is invalid.
- **Outside the Lean register** ([`results/candidates.jsonl`](results/candidates.jsonl)). Misreadings, historical
  references, redirected ones and the like, each with its reason.
- **Waiting** ([`docs/browser-queue.md`](docs/browser-queue.md)). Findings whose printed PDF the server can't fetch,
  and collections that need a browser.

## Coverage

| | Collections |
|---|---|
| At least partly checked | 63 central collections, the Riksdag and all 21 county boards |
| No current list located | Östergötland, Gotland, Örebro, Västmanland, Dalarna, Jämtland and Norrbotten. Their [archives](docs/collections/county-archive-screen.md) include repeals and expired rules. |
| Missing official texts or amendment history | AGVFS and SKOLFS. [Eleven selected SKOLFS bases and 50 amendments](docs/collections/batch14-coverage.md) were checked. That selection does not establish coverage of the series. |
| No numbered issue located | FRAFS and UBMFS. We could not verify that either series is empty. |
| Future series | MTTAFS from 1 January 2027 and DMYFS from 2 January 2027 |

We read 1,145 of 1,343 selected entries on the 14 county lists we located. For the other seven, [selected archive texts](data/recheck/README.md) establish only partial coverage.
See the [county breakdown](docs/collections/county-coverage.md) and [central collection checks](docs/collections/central-gaps-2026-12.md).

## What is in it

| Where | What |
|---|---|
| `AgencyLaw/Kernel.lean` | a place in an agency regulation, and `Finding.ok`: the quoted words contain the cited number, and lean-swedish-law's `Evidence.check` holds |
| `AgencyLaw/F/*.lean` (generated) | one module per collection with its findings and a theorem `findings_ok`, proved by `decide +kernel` |
| `data/findings.csv` | the findings, with quoted words, version of the text read and source link |
| `data/verified/` | every candidate's verdict and the printed-text check (`print_check.csv`) |
| `data/checked.csv` | each collection: what was checked, from where, and why anything was skipped |
| `data/kommun/` | separate municipal evidence and verdicts, including held candidates excluded from the site |
| `site/` | the agency and county results, plus the separate municipal map and reviewed records |

## Build

You need Lean 4.35.0 (installed by `elan` from `lean-toolchain`).

```sh
export LEAN_NUM_THREADS=1
MALLOC_ARENA_MAX=2 timeout 30m prlimit --as=16000000000 lake build AgencyLaw
```

[REPRODUCE.md](REPRODUCE.md) has the full pipeline, from fetching to the page.

## Releases

Releases mark milestones. The minor number marks a phase: v0.1.0 is the pilot (Phase 1) and v0.1.1–v0.1.3 are
Phase 2 batches 1–3 (first published as v0.2.0–v0.4.0, renumbered on 10 December 2026); v0.2.0 marks the end
of the initial agency and county review, and v1.0.0 a settled method. Coverage work continues after v0.2.0.
[v0.3.0](docs/releases/v0.3.0.md) adds the municipal map, reviewed records and proofs.
[v0.3.1](docs/releases/v0.3.1.md) adds the separate review of rule-making powers and fisheries references.
Notes are in [`docs/releases/`](docs/releases/).

## Credit

- Kernel and SFS structure: [GustavFredrikson/lean-swedish-law](https://github.com/GustavFredrikson/lean-swedish-law)
  (CC0), used unchanged as the Lake dependency `SweLaw`, pinned at commit `7f2ef8a`.
- SFS status data: [lexifina/sweden-law](https://github.com/lexifina/sweden-law) (source: Sveriges riksdag).
- Regulation text for collections whose sites couldn't be read:
  [lagar](https://github.com/jacksonmafra-umain/lagar) (MIT, commit `17d82d3`, collected 29–30 October 2026).
  Scanned PDFs without a text layer are gaps in coverage.

## Licence

MIT for the code and results (see [LICENSE](LICENSE)). The regulation texts are public documents and not covered by
copyright (1 kap. 9 § upphovsrättslagen).

## Working on this repository

Rules for agents (Lean memory cap, polite fetching): [AGENTS.md](AGENTS.md). Decisions and backlog:
[docs/plan.md](docs/plan.md). Time and usage: [docs/usage-log.md](docs/usage-log.md). Phase 0 notes (prior work,
inventory, feasibility sample, gotchas): [docs/phase0-notes.md](docs/phase0-notes.md). Phase 1 checkpoint:
[docs/phase1-checkpoint.md](docs/phase1-checkpoint.md). Per-collection notes: [docs/collections/](docs/collections/). Municipal work:
[docs/municipal-summary.md](docs/municipal-summary.md) and [docs/municipal-brief.md](docs/municipal-brief.md).
