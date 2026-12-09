# Pilot choice and estimates (Phase 0 output)

## Recommended pilot agencies

| # | Collection | Why | Access |
|---|---|---|---|
| 1 | Boverket (BFS) | open JSON API with an in-force filter; 53 base regulations; finding S1 already | difficulty 1 |
| 2 | Finansinspektionen (FFFS) | consolidated PDF per regulation; dense SFS citations (237 in 8 documents); finding S2 already | difficulty 1 |
| 3 | Socialstyrelsen and the health agencies (HSLF-FS + older SOSFS) | well known; the new socialtjänstlag (2025:400) replaced 2001:453 on 1 July 2025, so many references are due for update | difficulty 2 (PDF per publication page) |

The first choices, Skatteverket (SKVFS) and Transportstyrelsen (TSFS), could not be reached from this VM. See D2 in
the handback. Arbetsmiljöverket (AFS) is a fallback for slot 3: it is well known, but it rewrote its whole
collection for 2025, so it will probably yield few findings.

## Phase 1: pilot end to end (3 collections)

Steps: fetch the current text (consolidated versions, or base text plus amendments), extract citations
(numbered acts, named acts such as "miljöbalken", and paragraph pointers), check each one against lean-swedish-law's
structure (act, chapter and paragraph status), classify the context (live, transitional, historical), verify each
candidate against the official PDF by hand, generate Lean files that reuse Gustav's kernel, and write the Swedish
report.

*Estimate (assumption, based on Phase 0's pace):* 3–5 agent sessions, about 4–8 hours of agent wall-clock, and
**10–15% of the weekly limit**. That fits in one week under the 15% cap. Most of the risk is in PDF text quality and
in the paragraph-level matching.

## Phase 2: all collections

About 90 collections on roughly 15–25 distinct site platforms. The 21 county collections share one platform
(lansstyrelsen.se). Scrapers are the main cost. Some sites block bots (Skatteverket) or need JavaScript.

*Estimate (assumption):* 4–8 weeks at ≤15% a week, so 40–100% of one weekly limit in total, plus Max's time for
access questions. Text volume is small: perhaps 3,000–5,000 documents of 5–200 pages each. Verifying findings by
hand will cost more than the scan itself.

## Decisions (Max, 2026-12-09)

- D1: pilots approved: Boverket (BFS), Finansinspektionen (FFFS), Socialstyrelsen and the health agencies (HSLF-FS/SOSFS).
- D2: Skatteverket (SKVFS) and Transportstyrelsen (TSFS) are left out of the pilot; retry them in Phase 2.
