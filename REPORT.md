# References to repealed law in Swedish agency regulations: a pilot of three collections

Draft, December 2026. Short English version of [RAPPORT.md](RAPPORT.md), which is the full report and has every
finding with its note. No lawyer has reviewed the results, and no agency has been contacted.

## Summary

- **33 references to SFS law that is no longer in force**, in 23 regulations. Each was checked against the current
  text and against the printed regulation, and each is proved in Lean.
  - **30 are in provisions that still apply** (20 regulations). These are editorial errors that the agency can fix
    at its next amendment.
  - **3 are in regulations that serve a scheme or act that has ended** (3 regulations). Here the question is rather
    whether the regulation is still needed.
- **6 misprinted SFS numbers** (for example "inkassolagen (1974:82)" for 1974:182). They cannot be proved in Lean and
  are listed separately.
- **3 places where the agency's consolidated version differs from the printed text**: the consolidated version keeps
  a reference that a printed amending regulation has already removed.
- **10 earlier findings were withdrawn** after the check against the printed text (see Reliability).
- Candidates reviewed: 78 (BFS 19, FFFS 31, Socialstyrelsen 28). The rest were set aside as transitional provisions,
  provisions already amended, or law that enters into force after 28 October 2026.

| Collection | Wording error in a provision that applies | Regulation for a scheme that has ended |
|---|---|---|
| Boverket (BFS) | 2 | 1 |
| Finansinspektionen (FFFS) | 5 | 1 |
| Socialstyrelsen (SOSFS, HSLF-FS) | 23 | 1 |

Some examples:

- FFFS 2007:17, 4 kap. 11 §: votes in an exchange's disciplinary board follow "18 § förvaltningslagen (1986:223)".
  That act was replaced by förvaltningslagen (2017:900) on 1 July 2018.
- BFS 2011:14, 9 § (as amended by BFS 2025:4): lists the act and the ordinance on shelters (2006:545 and 2006:638),
  which were replaced on 1 June 2026.
- Five Socialstyrelsen regulations refer to 6 kap. 7 § patientdatalagen (2008:355). The whole chapter was repealed on
  1 January 2023; the rules are now in lagen (2022:913).
- Four Socialstyrelsen regulations still refer to socialtjänstlagen (2001:453), replaced by socialtjänstlagen
  (2025:400) on 1 July 2025.

The purpose is to help. Every finding is something the agency can correct itself, often as part of its next
amendment.

## What was checked

| Collection | Agency | Base regulations in force, with text | Source |
|---|---|---|---|
| BFS | Boverket | 50 | Boverket's open API and PDFs on rinfo.boverket.se |
| FFFS | Finansinspektionen | 69 (of 132 in force; 49 pure repeal acts and 14 general-advice-only documents left out) | fi.se, consolidated versions where they cover the latest amendment |
| SOSFS / HSLF-FS | Socialstyrelsen | 101 | Socialstyrelsen's list of regulations in force, updated to 9 December 2026 |

220 regulations in all, with 3,538 citations read by the scanner. The text read is the current wording: the agency's
consolidated version if it covers the latest amendment, otherwise the base regulation followed by every amending
regulation. Texts were fetched on 9 December 2026.

## Method

1. **Citations.** Fixed rules (no language model) read "lagen (2011:1244)", "förordningen (2007:1244)",
   "SFS 1987:10", codes named without a number such as "miljöbalken", and paragraph pointers directly before the
   act ("3 kap. 5 § lagen (...)").
2. **Status.** Each citation is looked up in the SFS structure from lean-swedish-law (Gustav Fredrikson, CC0). It is
   built from Riksdagen's open data via [lexifina/sweden-law](https://github.com/lexifina/sweden-law), with the text
   as in force on 28 October 2026.
3. **Review.** AI agents read each candidate in context, against the regulation text and the statute. Transitional
   provisions, deliberate references to earlier law, provisions already amended, and law that enters into force
   after 28 October 2026 were set aside.
4. **Printed text.** Each finding was compared with the printed regulation: the base regulation, or the amending
   regulation that gave the provision its current wording. Only findings found in the printed text are published.
5. **Proof.** Each published finding is written as Lean 4 code. The Lean kernel checks that the quoted words contain
   the act's number, and that the act (or paragraph) is not in force according to the structure. The kernel and the
   structure are Gustav Fredrikson's, reused unchanged (pinned at commit `7f2ef8a`).

## Reliability

**Proved findings and candidates are kept apart.** A published finding (`results/findings.csv`) has passed all
three checks: confirmed on reading, found in the printed regulation, and proved in Lean. Everything else the scanner
flagged is in `results/candidates.jsonl` with its status. Those rows are not findings, including the ones an agent
has read and judged.

**What a proof shows.** It shows that the reference, as the fixed rules read it, points at an act or paragraph that
is not in force in the SFS structure. It does not show that the rules read the words right; that is what the review
step is for. Nor does it show that the provision has no legal effect: transitional rules or general redirect rules
can still give it effect. The report notes such cases.

**The check against the printed text.** Most texts were read from consolidated versions, which are not official.
All 33 published findings were therefore checked against the printed PDF. That check withdrew 10 findings that had
been confirmed and proved earlier:

- 8 in BOFS 1984:8 (Boverket). The printed amending regulation BFS 1993:50 had replaced the agency provisions, and the
  cited acts appeared in quoted statute text or explanatory information, not in the agency's own rules.
- FFFS-2 (FFFS 2007:17) and SOS-13 (SOSFS 2009:31). A printed amendment had already removed or corrected the
  reference, but the consolidated version kept the old wording. These two are reported as differences between the
  consolidated and the printed text, not as findings.

The misprinted numbers and the consolidation differences are not proved in Lean. A misprint points at a number that
is not the intended act, and a consolidation difference is about which text is right, not about the SFS structure.

## Limits

- **A pilot.** Three collections out of 91. No lawyer has reviewed the findings, and each one needs to be read by
  someone at the agency before it is corrected.
- **References by name only are not checked**, except for the codes (balkar). "socialtjänstlagen" without a number
  is not read.
- **Paragraph references** are checked only when the chapter is written directly before the act.
- **Consolidated versions vs the printed text.** The scan read consolidated versions where they existed. Published
  findings were checked against print, but there may be other differences between the two versions beyond the three
  reported.
- **Snapshot dates.** The SFS structure is the text in force on 28 October 2026. Law changed after that date can
  give both missed and false findings; the false ones were removed in the review.

## Data and reproduction

- Findings: `results/findings.csv` (33 rows). Candidates not published: `results/candidates.jsonl`. Counts:
  `results/summary.json`. Lean proofs: `AgencyLaw/F/*.lean` (one theorem `findings_ok` per collection), with data in
  `data/findings.csv`. Printed-text check: `data/verified/print_check.csv`.
- Steps and commands: [REPRODUCE.md](REPRODUCE.md).
- Phase 2, which runs the same pipeline on more collections, is under way. Its results are not in this report.

## Sources and credit

SFS data: Sveriges riksdag via lexifina/sweden-law. Proof kernel and SFS structure: Gustav Fredrikson,
[lean-swedish-law](https://github.com/GustavFredrikson/lean-swedish-law) (CC0). The regulations were fetched from
Boverket, Finansinspektionen and Socialstyrelsen; they are not covered by copyright (1 kap. 9 § upphovsrättslagen).
The code and results of this repository are under the MIT licence ([LICENSE](LICENSE)).
