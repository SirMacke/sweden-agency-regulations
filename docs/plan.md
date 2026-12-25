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

## Decisions (Max, 2026-12-10)

1. **Going public:** approved in principle, after the printed-PDF check. Only findings confirmed against the
   printed text go out, labelled "pilot, not reviewed by a lawyer", crediting and linking Gustav Fredrikson's
   lean-swedish-law. Prepare it, but the repo stays **private** and nothing is deployed until Max has seen the page
   and says go.
   - One simple static page (GitHub Pages-ready): a treemap coverage map (idea from Harald Schilly's Austrian
     law-in-Lean map, dev.harald.schil.ly/austrian-law-lean/karte.html) and the findings table. Each of the 91
     collections is a box sized by regulations in force (estimates marked as such), coloured grey = not checked,
     green = checked with no findings, red = findings. In Swedish, with a short English summary.
   - Visual design only by Claude Fable 5.2, in one Fable session at high effort for look and layout. Data prep,
     treemap data and the findings table are done beforehand by Codex or Sonnet.
   - Hand-back: one composite screenshot (desktop plus one phone width).
2. **Codex budget:** up to 35% of Max's Codex weekly limit for this project (resets 10 Dec morning). Use Codex for
   bulk work first. Claude stays within the ~8-point target and 7-point checkpoint this week.
3. **Next week:** the Claude split between this project and the math fleet will be decided with Max later. Don't
   plan around more than 15%.

4. **Page review (later on 10 Dec):** the first design looked AI-made (colours, fonts, cards with coloured edges,
   small bylines). It is being redone in one more Fable session, with GOV.UK design principles as inspiration and no
   branding borrowed. Max won't review the Swedish wording himself: a second agent reviews it instead.
5. **Going public:** "sure, once the design is done." Max sees the redone page first; the repo is made public and
   GitHub Pages turned on after he okays it.
6. **Licence:** MIT for code and results ("Copyright (c) 2026 Maximilian Helmersson"). The regulation texts are
   public documents not covered by copyright (1 kap. 9 § upphovsrättslagen); the dependency lean-swedish-law is CC0
   (Gustav Fredrikson). Going public is unblocked once Max approves the design.
7. **Published (10 Dec, ~01:55 CET):** Max approved design v4 ("a yes for now, can be refined later"). History was
   rewritten once to the GitHub noreply address before going public (Max's one-time exception to the no-force-push
   rule); the repo is public and the page is at https://sirmacke.github.io/sweden-agency-regulations/. Later
   refinement noted by Max: more separation between the pipeline graphic and the map.
8. **Phase 2 continues (10 Dec, ~14:00 CET):** after the Codex reset, continue with the remaining central
   collections in batches, then the county collections.
9. **No lawyer review:** not affordable; skipped. The print check and the Opus second review stay the safeguards.
   The page, README and REPORT already say no lawyer has reviewed the results; release notes say it too from v0.5.0.
10. **Blocked sites:** first use the MIT-licensed lagar corpus (github.com/jacksonmafra-umain/lagar, collected
   29–30 Oct 2026; credit it in README/REPORT) as the text source for collections we can't fetch; scanned PDFs
   without a text layer are gaps. Every finding is still print-checked against the official PDF; if that PDF host
   blocks the server, the finding waits in the browser queue instead of being published. What neither we nor lagar
   have goes in `docs/browser-queue.md`; Max's main thread fetches it in his Chrome and pushes a
   `browser-fetch/<date>` branch for this thread to merge.
11. **Claude budget:** stays near the logged stop point (~70%); bulk work on Codex (35% of its weekly limit).
12. **Releases (Max, 10 Dec):** too many versions. No release per batch; findings go to `main` and the page
   without one. Next release at a real milestone (end of Phase 2) or at most once a week, summarising all batches
   since. Existing releases stay. See README, "Releases".
13. **Page v6 (Max, 10 Dec):** stat grid (2×2 on phone), no "Pilot – inte granskad av jurist" line in the hero; the
   caveat is one short clause ("Inte juridiskt granskat.") in the footer, and in the method section only if it fits;
   roomier grouped findings list, consistent spacing. Colour: red stays for findings; Swedish blue (~#006AA7) as the
   UI accent, yellow (~#FECC02) only as a thin accent; AA contrast in both themes; no flag, crown or agency logos. One Fable 5.2 pass on branch `design/v6`; deploy only after Max's OK on the composite.
14. **Second review split (Max, 10 Dec, D9a):** from batch 6, Codex gathers an evidence file per batch
   (`docs/review-evidence-brief.md`) and Opus reads it and decides keep / drop / reclassify. Saves Claude time while
   keeping a second model on the judgement calls (redirects, live vs legacy). Page v6 + v6.1 approved and merged
   (PR #1) the same day.
15. **Claude pause (Max, 10 Dec, D10b):** Claude meter at 76% after batch 6. Until the Claude weekly reset (Sat 12 Dec,
   23:00 CET) only Codex works: fetch, scan, verify, print check and the evidence files for the remaining collections.
   Opus verdicts and publishing wait for the reset; nothing is published without the second review.
16. **Versioning (Max, 10 Dec, D11a):** the minor number marks a phase, patches mark batches and corrections within it.
   The batch releases v0.2.0, v0.3.0 and v0.4.0 were deleted and re-created on the same commits as v0.1.1, v0.1.2 and
   v0.1.3 (notes renamed in `docs/releases/`). v0.2.0 = end of Phase 2; v1.0.0 = settled method.
17. **Codex verdicts, Opus checks the hard cases (Max, 10 Dec):** Max did not want to wait two days for the Claude
   reset (item 15). Codex now gives the second-review verdicts from the evidence file
   ([`docs/review-verdict-brief.md`](review-verdict-brief.md)); Opus reads only the verdict file and checks the
   `low`/`medium` items, every drop or reclassification and every redirect question. Import, Lean build and site data
   run on Codex; Opus edits the English notes. Claude meter 78% at 16:06 UTC on 10 Dec.
18. **Rest of Phase 2 and the next release (Max, 10 Dec, D1/D2):** everything the server can reach is published
   (73 of 91 collections). The main thread fetches the open browser-queue rows (1–5, 12–23) on Max's PC and pushes
   `browser-fetch/<date>` branches; this thread merges, checks and publishes them. v0.2.0 is released when the browser
   queue is done; if it isn't done by 17 Dec 2026, a weekly roll-up v0.1.4 is released that day instead.
   **Resolved:** v0.2.0 was released; the fallback v0.1.4 date no longer applies (see item 26).
19. **Next phase: municipalities, pilot first (Max, 10 Dec, via the main thread):** about 10 municipalities of
   different size and region, two document types only (avfallsföreskrifter/renhållningsordning and lokala
   ordningsföreskrifter; no local traffic rules). Same pipeline as Phase 2, sources from each municipality's own
   författningssamling. Goal: findings per municipality and fetch cost, so Max can decide on all 290. Codex where
   possible; polite-crawler rules; blocked sites to the browser queue. **Pilot findings are not published on the site
   until Max has seen the pilot summary** (counts, examples, cost estimate for 290). Phase 2 browser rows keep
   priority. Brief: [`docs/municipal-pilot-brief.md`](municipal-pilot-brief.md).
20. **SKVFS after the WAF block (Max, 10 Dec, via the main thread):** no retry from the server and no request to
   Skatteverket except as a last resort. First, from the server with the polite-crawler rules, look for third-party
   copies: web.archive.org snapshots of Skatteverket's own PDFs count as the official print (record snapshot URL and
   date); lagen.nu and other re-publications are secondary, used only to find candidates, and findings resting on
   them are marked unverified. Whatever is still missing is fetched by a slow overnight run in Max's own Chrome: one
   request per minute, a manual check first that the earlier block has lifted, stop for good at the first rejection,
   and not in a week when Max files anything with Skatteverket. No VPN, no switching browsers or clearing cookies to
   get around a block. This thread hands the main thread the list of remaining items with detail-page URLs.
21. **Municipalities, all 290 (Max, 10 Dec, D1–D4 after the pilot summary):** D1 check all 290 municipalities in
   batches of about 30, same scope and pipeline as the pilot, each batch with a Codex second review and an Opus check
   of the hard cases; Phase 2 browser rows keep priority. D2 municipal findings get a separate section on the site,
   published only after second review; the section is UI work (Fable, composite image, Max's OK before deploy).
   D3 Göteborg and Arjeplog go to the browser queue (rows 24–25). D4 Skatteverket's HTML web text is not print
   evidence; the nine SKVFS items that rest on it stay unpublished. Brief: [`docs/municipal-brief.md`](municipal-brief.md).

22. **Codex-only pause (Max, 10 Dec, via the main thread):** Claude weekly allowance is nearly exhausted.
   Until Saturday 12 Dec 2026 at 22:00 UTC, no new Claude, Opus or Fable runs; continue municipal first passes,
   independent second reviews and hard-case checks on Codex (high). Item 27 authorizes an immediate municipal
   UI trial. Other UI work waits until the reset.

23. **Municipal batch audit complete (11 Dec):** all 290 investigated, 276 with documents, 782 files examined.
   M0–M10 final independent verdicts: 539 confirmed live references, 84 typos, 895 held, 233 other exclusions.
   See [`docs/municipal-summary.md`](municipal-summary.md). Browser queue rows 26–58 remain open, including the
   14 municipalities with no retrieved document at that stage. Municipal publication and Lean integration
   await approval of the site section (item 27).

24. **Municipal browser queue run 4 (11 Dec):** merged f51ac31, 64 regulation PDF extracts, 9 supporting PDFs,
   and 1 HTML extract. 7 blocked rows closed, 6 partial with gaps documented; 20 done. Independent B4 reviews
   reconcile 150 prior records, 22 exact-key matches and 197 new keys. Effective totals 574 live, 88 typos,
   1,029 held, 257 other; 289/290 with some source text, 842 files examined. No original B4 PDF bytes on VM;
   accepted unambiguous text-layer evidence as in M0b. Use `final_reconcile_B4.csv` on later import; no duplicate
   positives. [`docs/municipal-summary.md`](municipal-summary.md) updated. UI approval gate and D5 unchanged.

25. **Feature the municipal work (Max, 11 Dec):** text-only progress in README and reports now, totals separate
   from agencies/county boards. After the Claude reset (12 Dec 22:00 UTC), Fable 5.2 alone drafts the municipal
   site section (D2), proposing how to add municipalities to the front-page graphic below the central-agency and
   county grids. Draft PR only, one captioned before/after composite (desktop and at most one phone width; numbered
   options if any). No deployment before Max approves.

26. **Next release (Max, 11 Dec):** no data-only municipal release. The next milestone release (likely v0.3.0)
   waits until the municipal work is further along and the separate municipal site section is approved and live.
   This supersedes any weekly-release deadline or v0.1.4 fallback date in items 12 and 18.

27. **Municipal site trial (Max, 11 Dec):** GPT-6.3 Astra (high) starts D2 now, replacing the Fable step in
   item 25 for this section. Put municipalities below the central-agency and county grids. Use second-reviewed
   municipal findings and separate totals. Send a draft PR with one captioned BEFORE/AFTER composite at desktop
   and one phone width. Number options in the composite if offered. Max reviews the draft before merge or deploy.

28. **Municipal map design (Max, 12 Dec):** option 1 in PR #3, with the larger searchable map and the
   exact red and green from the agency and county treemaps, is the selected design. Keep the three review
   states, the exact counts on selection, and hatching for missing source text. The approved comparison is
   in [PR #3](https://github.com/SirMacke/sweden-agency-regulations/pull/3) at `bd5978b`.

   The approved map went live through PRs #3 and #2 at `57e6ab1`. The no-data-only-release decision stands.

29. **Coverage follow-up (12 Dec).** The initial review left gaps in both the
   [county lists](collections/county-coverage.md) and [central collections](collections/central-gaps-2026-12.md).
   Track the number of texts read separately from the number of collections touched.
   Annual publication archives alone do not establish which rules still apply.
   The municipal figures remain separate. Max selected GPT-6.3 Astra at high effort for this thread and its delegates.

30. **Municipal milestone (Max, 22 Dec).** Publish [v0.3.0](releases/v0.3.0.md) with the map and
   [proof register](../results/municipal.csv). Of 574 reviewed findings, 557 have proofs and 17 remain
   marked as unproved. Keep agency totals separate. On 4 January 2027 revisit the two new series,
   KBVFS 2026:1 and newly available county registers.

31. **Citation review (Max, 24 Dec).** Report [27 decisions and two fisheries cases](hanvisningsfel.md)
   in a [separate register](../results/reviewed-citations.csv). The partial checks compared enabling
   clauses with SFS provisions and EU citations with Cellar metadata and EUR-Lex texts. Keep the remaining
   EU references under review. No change to Lean totals, site or release.

32. **Site and v0.3.1 (Max, 24 Dec).** This updates the site and release decision in item 31.
   Prepare a separate section for the 27 decisions and two fisheries references. Keep the remaining
   13 EU items out of the site and release. Max reviews the desktop and phone preview before merge,
   deployment or [v0.3.1](releases/v0.3.1.md) publication. Check the live section and release before
   settling. The next research review remains **4 January 2027** as set out in item 30.
   Max approved the site and the regrouped menu (Myndigheter, Kommuner, Så granskade vi) on 24 December; the
   preview is [here](review/site-2026-12-24-meny.png).

33. **Fresh check of the published findings (25 Dec, relayed by the planning thread).** Up to 20 parallel
   Opus 5.6 workers at high effort until 26 December 23:00 CET, while at least 8 GB memory and 20 GB disk are
   free. Every finding gets two independent checks, one by Opus 5.6 and one by Gemini 4 Neon (included
   allowance only), both from the official text. Disagreements are settled from the source, not by majority. All work stays on `audit/dec25-recheck`: no deploy, release or merge without Max.
   Method: [recheck brief](recheck-brief.md); results in `data/recheck/`.
   - First round: slices A1–A4 (429 agency and county findings), B1–B2 (362 municipal findings from M4–M10 and
     B4, where one model family did both earlier reviews), shared legal questions including D5 (`law`), and
     law changes around 1 January 2027 (`jan2027`).
   - Second round, started the same day: B3 (212 municipal findings, M0–M3); held municipal candidates H1–H4
     (1,049 rows); unread texts G1–G6 (counties and image-only agency texts) and S1 (SKOLFS), by the
     [gap brief](gap-brief.md). The held-back EU references are decided in local material, not on this public branch.
   - Changed the same afternoon: the Gemini allowance ran out, so all reviews are by fresh Opus 5.6 agents, two
     separate ones for anything that would go live. The server was overloaded, so no new workers start for now
     and only one heavy script runs at a time across all of them.
   - Every `remove`, `reclass` and `doubt` gets a second reader before it reaches Max.

## Backlog (ideas only, not started)

Added 2026-12-10 from the landscape survey (`docs/landscape.md`), at Max's request. Do not start without his go.

- **3 § 1998:811 and later moves into miljöbalken:** does the 1999 redirect cover provisions moved into MB later
  (2026:507 moved 1 kap. 5 a § and 5 kap. 18 § of 2020:614)? Three municipal items held (data/kommun/opus_check_M0.md).
- **Municipalities (item 21):** all 290 in batches of about 30. The site section follows item 27.
- **Differential testing (later):** formalize one narrow benefit or tax rule and test it against an official
  calculator or Skatteverket's "Rättsliga regler" JSON rule files.
- **Weekly re-fetch (later):** a workflow that re-runs fetching and scanning and reports changes.

Note for the public page: the field has about 70 near-identical repos and many withdrawn or artefact findings. Our
main differentiators are the strict split between proved findings and unproved candidates, and the check of every
published finding against the printed text. Keep both prominent on the page.

- **Municipal reused SFS section numbers (M4):** Tomelilla 79–85 held, not within the existing absent-section
  scope; 2020:614 4 kap. 8 § replacement enters into force 1 Jan 2028 but the structural index marks it in force.
  See `data/kommun/codex_check_M4.md`; revisit the index and scope separately.

- **Phase 2 gaps (from batch 1):** ELSÄK-FS and NFS were skipped because their listings need JavaScript and have no
  documented open API; retry only via an official API or ask the agency (Phase 3). The SFS index has wrong chapter
  structure for 2022:795, which gave a false `noArt` candidate; fix in tools/sfs_index.py or report upstream.
- **Observation outside our scope (SFS itself):** point 2 of the transitional provisions to socialtjänstförordningen
  (2025:468) says it repeals "socialtjänstförordningen (2001:973)"; the repealed ordinance is 2001:937. Could be
  passed to Gustav (lean-swedish-law) or Regeringskansliet in Phase 3, with Max's OK.
- **Scanner gaps (D2, fixed 10 Dec):** sentence-context fallback, number/title mismatch (catches TSFS 2012:67's
  "2011:1553", print-checked in TSFS 2012:114) and bare "SFS 1976:725" references. The rerun over 73 collections gave
  89 new candidates (`data/pending/scanfix_candidates.csv`, `data/pending/scanfix_report.md`); verification, print check
  and second review yielded seven findings (six live, one legacy) and three typos, with the rest unpublished. Four TSFS PDFs still have partly garbled text.
- **RFS 1983:1 appendix:** whether the notice has independent normative effect remains open; no findings published.
- **Page refinement (Max):** more separation between the pipeline graphic and the map.
- **SKVFS (batch 18, partial):** P2-SKVFS-17 (legacy) is ready but held for the next SKVFS batch; nine items need
  printed originals (only HTML web text so far); SKVFS 2026:16 must be checked before items 10 and 18; scanner gap
  in SKVFS 2006:21 § 2. See data/pending/opus_check_batch18.md.
- **KBVFS 2026:1:** 23 § repeats the reference to 1981:1057 and enters into force 1 Jan 2027; check and publish as a new finding then.

## Outreach to Gustav (recorded 10 Dec from Max's main thread; this thread does not act on it)

- SirMacke starred GustavFredrikson/lean-swedish-law on 10 Dec.
- Plan, target 10 Dec, after this repo is public: one short, plain GitHub issue on his repo. It asks for nothing
  and says only: built on your kernel for föreskrifter, 33 findings checked against print, link. It must carry the
  line "Prepared with help from Claude Code".
- Before posting: read his CONTRIBUTING, templates and AI policy; Opus and Codex review the text; Max approves the
  final wording.
- Max's main thread drafts and posts it. This thread only tells the main thread when the repo is public.
