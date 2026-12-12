# sweden-agency-regulations

Swedish agency regulations (myndighetsföreskrifter) checked for references to SFS acts and sections that are no
longer in force, with every published agency finding proved in Lean 4. Built on Gustav Fredrikson's
[lean-swedish-law](https://github.com/GustavFredrikson/lean-swedish-law), which does the same for the statute book
itself.

Across central agencies, the Riksdag and county boards, 78 of the 91 regulation collections have been checked
(3,283 regulations, 19,764 citations). They contain
**406 references to law that is no longer in force**, in 254 regulations. **256** of them are in provisions that
still apply; the other 150 are in regulations for schemes that have ended. One example: Finansinspektionen's
FFFS 2007:17 says an exchange's disciplinary board votes "according to 18 § förvaltningslagen (1986:223)", an act
repealed in 2018. The check also found 48 misprinted SFS numbers and 5 places where an agency's consolidated
version differs from the printed regulation.

Browse the findings on the [page](https://sirmacke.github.io/sweden-agency-regulations/), or read the report:
[RAPPORT.md](RAPPORT.md) (svenska) or [REPORT.md](REPORT.md) (English).

**Status: pilot, Phase 2 complete, municipal review complete, 12 December 2026.** No lawyer has reviewed the
results, and no agency or municipality has been contacted.

## Municipalities

Separately, we have investigated local waste and public-order regulations in all 290 Swedish municipalities.
**289/290** yielded source text (Karlstad is missing), with **574 confirmed live references**, **88 misprints**
and **1,029 candidates held** pending further evidence or interpretation. The municipal findings have passed
independent second review. The [municipal map](https://sirmacke.github.io/sweden-agency-regulations/#kommun-karta)
links to the [records](https://sirmacke.github.io/sweden-agency-regulations/#kommuner). Municipal results have
no Lean proofs and are excluded from agency and county totals. Coverage is partial. See the
[municipal audit summary](docs/municipal-summary.md) and [boundary source](docs/review/municipal-map.md).

## How a published agency finding is made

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

- **Published findings** ([`results/findings.csv`](results/findings.csv)). The Lean kernel proves that the quoted
  words cite the SFS number, and that the cited act or section is not in force (or doesn't exist) in the SFS data.
  It doesn't prove that the agency acted unlawfully, or that the regulation has no legal effect.
- **Candidates not published** ([`results/candidates.jsonl`](results/candidates.jsonl)). Misreadings, historical
  references, redirected ones and the like, each with its reason.
- **Waiting** ([`docs/browser-queue.md`](docs/browser-queue.md)). Findings whose printed PDF the server can't fetch,
  and collections that need a browser.

## Coverage

| | Collections |
|---|---|
| Checked | 78, including 14 county boards (some only in part; see the "Alla samlingar" tab on the page) |
| Skipped | AGVFS (robots.txt disallows the printed regulations, and lagar has only metadata) |
| Waiting for a browser | SKOLFS (in-force status not established) |
| No list online | the county boards 05, 09, 18, 19, 20, 23 and 25 (not checked) |
| Not yet checked | FRAFS and UBMFS (no register found), DMYFS and MTTAFS (from 2027) |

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
lake build   # check the proofs; GitHub Actions runs the same on every push
```

[REPRODUCE.md](REPRODUCE.md) has the full pipeline, from fetching to the page.

## Releases

Releases mark milestones. The minor number marks a phase: v0.1.0 is the pilot (Phase 1) and v0.1.1–v0.1.3 are
Phase 2 batches 1–3 (first published as v0.2.0–v0.4.0, renumbered on 10 December 2026); v0.2.0 marks the end
of Phase 2 (all reachable agency collections), and v1.0.0 a settled method. The next milestone
release waits until the separate municipal section is live. There is no data-only municipal release.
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
