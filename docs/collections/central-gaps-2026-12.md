# Six central collections, 12 December 2026

Two real gaps in the material available for checking (AGVFS, SKOLFS), two current series with no numbered issue identified (FRAFS, UBMFS), and two future series (MTTAFS, DMYFS). **None is established to be an empty in-force register.** These are source checks only. No changes to coverage or findings.

The [consolidated publication ordinance, 18 c § and annexes 1 and 3](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/forfattningssamlingsforordning-1976725_sfs-1976-725/) distinguishes the series designation from the issuing authority's list of rules in force. A publication archive, a power to regulate or a missing search result cannot establish that list. Compare [inventory](../../data/inventory.csv), [checked rows](../../data/checked.csv), [batch 11](batch11-coverage.md) and [batch 14](batch14-coverage.md).

The [AGVFS inventory](central-gaps/agvfs-list.csv), [SKOLFS comparison](central-gaps/skolfs-crosswalk.csv) and [source manifest](central-gaps/sources.csv) record the source checks. Local downloads are under `work/central-gaps/`. The manifest maps each saved file in `raw/` to its URL, UTC retrieval time, HTTP status and SHA-256. `requests.tsv` includes unsuccessful requests. `txt/` holds searchable derivatives, including `<name>.pdf.txt` for PDFs. The other local source is [lagar 17d82d3](https://github.com/jacksonmafra-umain/lagar/tree/17d82d3970bc663e48b2e35194083271e3ac1485) in `work/_lagar/`, checked against its Git tree, agency corpus and PDF manifest. Only AGVFS and SKOLFS have regulation files among these six. External discovery was limited to official sources. Direct requests followed the project crawler rules. No login, outreach or retry of blocked sources.

## AGVFS — one identifiable agency chain, missing text and status

[Arbetsgivarverket page 1](https://www.arbetsgivarverket.se/avtal-och-skrifter?category=32) and [page 2](https://www.arbetsgivarverket.se/avtal-och-skrifter?category=32&page=2) give 20 publications including SAVFS. By title, 15 are ordinances (including all three 2026 issues), one is a series notice and four concern SPV's automatic personnel records. The visible chain is **2001:1 A1 → 2003:5 A1 → 2010:2 A3 → 2016:1 A1**. Retain the suffix. 2010:2 A2 is an unrelated ordinance. The archive gives no complete in-force attestation.

All five lagar records are metadata only. Four are ordinances. [Robots rules](https://www.arbetsgivarverket.se/robots.txt) exclude the linked PDF directory. The [SPV rules page](https://www.spv.se/arbetsgivare/statlig-tjanstepension/forsta-tjanstepension/avtal-och-forfattningar/) and [reporting guidance](https://www.spv.se/arbetsgivare/statlig-tjanstepension/rapportera/overforingskrav/) yielded no authoritative text or status for the chain. See `agvfs-list.csv` for the two-page classification, issue pages and four PDF pointers from the existing 10 December HTML in `work/AGVFS/raw/`. No blocked PDF requested.

**Next action.** Use the four SPV rows as a checklist for the project's [manual browser process](../browser-queue.md). Check the latest available SPV and Arbetsgivarverket 18 c § lists for currency, missing bases and later amendments. Obtain the printed chain for any live base from copies available to Max, then extract and scan in date order. Keep the four items pending until that evidence exists.

## SKOLFS — usable dated selection, incomplete current wording

The [lagar coverage note](https://github.com/jacksonmafra-umain/lagar/blob/17d82d3970bc663e48b2e35194083271e3ac1485/COVERAGE.md) reports 965 in-force bases as of 30 October. The [collector](https://github.com/jacksonmafra-umain/lagar/blob/17d82d3970bc663e48b2e35194083271e3ac1485/collector/lagar/agency.py#L1296-L1374) explicitly requires `GRUNDFORFATTNING` and `validity == "VALID"`. This is positive evidence of selection, stronger than null repeal dates. [The import loop](https://github.com/jacksonmafra-umain/lagar/blob/17d82d3970bc663e48b2e35194083271e3ac1485/collector/lagar/agency.py#L2456-L2470) can skip previously collected files. A file date is not a fresh validity check. Some rules also cover finished school years, e.g. 2009:10.

`skolfs-crosswalk.csv` joins all 965 IDs with the earlier scan, manifest and browser evidence. The [existing filter](../../tools/fetch_skolfs.py) excluded 59 ordinances, 18 pure repeals and four advice-only items. All **884** retained rows have effective dates and original text in `work/SKOLFS/txt/`, collected 30 October to 9 December. Use these as a dated starting set.

| Group in the crosswalk | Bases | Evidence and remaining work |
|---|---:|---|
| browser checked | 11 | [Gällande register export](../../incoming/SKOLFS/register-search.csv) on 10 December, [61 printed PDF hashes](../../incoming/SKOLFS/pdfs.csv) and extracted texts in `incoming/SKOLFS/txt/`. All eleven base hashes match lagar. Batch 14 resolved all 19 previously open candidates. |
| check amendments | 196 | Other bases with a latest-version link. Retrieve current amendments or consolidated wording. 2011:22's latest file was Word according to the manifest. |
| check register | 677 | Neither a latest-version link nor amendment IDs in lagar. Confirm each against the register before treating the original as current. |

Of the 207 retained bases with latest-version links, 105 have no amendment IDs in lagar. The collector builds the amendment map separately on each results page. In the eleven browser cases its metadata contains only **14 of 50** amendment IDs. Ten chains have omissions, including seven of nine amendments to 2011:157. Missing IDs cannot establish that a base is unamended.

[Skolverket's changes page](https://www.skolverket.se/styrning-och-ansvar/en-skola-i-forandring/aktuella-regelandringar) independently identifies 2026:20–60 effective 1 July and 2026:61–63 effective 1 August. The 884 lagar records omit 2026:23–36 and 61–63 from their base and amendment IDs. The browser import supplies 2026:61 under 2016:66. Reconcile the remaining 16 issue numbers before deciding whether any represents a missing base.

**Recovered evidence.**

- [SPSM's 18 c § list](https://www.spsm.se/siteassets/sidfot-om-oss/uppdrag/regelforteckning-2026.pdf) (`raw/spsm-2026.pdf`, STY-2026/206) is dated 5 February 2026 but states coverage as of 20 February 2025 and includes the repeal of 2010:16 by 2025:451. It lists five other bases matching lagar. No amendments shown for 2009:24 or 2011:127. For 2009:25 it lists 2011:197 and 2020:196, for 2009:26 it lists 2011:126, 2012:110 and 2019:35, and for 2010:17 it lists 2012:94, 2016:82 and 2024:661. All eight amendment IDs are missing from the respective lagar records. Confirm against a current list before use.
- The [public Skolverket sitemap](https://www.skolverket.se/sitemap1.xml.gz) yielded [2025:431](https://www.skolverket.se/download/18.3470a737198e609a47a5c3d/1756301623013/SKOLFS_2025_431.pdf) and [2024:628](https://www.skolverket.se/download/18.4a4f973719c9357f7ba4a625/1773031732088/Bilaga%2001%20SKOLFS_2024_628-2.pdf) as printed bases (`raw/skolfs-2025-431.pdf`, `raw/skolfs-2024-628.pdf`). The first matches the manifest SHA-256. The second has a different hash, but the decision text through §§ 1–3 and commencement matches the original after normalising whitespace and hyphens. Annexes were not compared in full. 2025:495 amends it. Other downloads include drafts, the government ordinance 2024:590 and historical consolidations 2011:159 and 2012:4. See the repeal and transition clauses in 2024:600 and 2024:602 before using those older texts.
- No request to the previously unreadable `skolfs.skolverket.se` host or its API. Skolinspektionen's robots request returned 401, so no page or PDF was fetched from it.

**Next action.** In the existing manual browser workflow export the full [Gällande register](https://www.skolverket.se/styrning-och-ansvar/regler-och-ansvar/sok-forordningar-och-foreskrifter-skolfs#/) for all issuers, including the complete amendment lists. Join by number in both directions against `skolfs-crosswalk.csv`, including new and retired IDs. Reuse unchanged printed evidence. Prioritise the 196, the SPSM chains and the missing 2026 IDs. Obtain missing amendments and new bases, scan changed texts and print-check any live candidate. The eleven need repeating only if their chains changed.

## FRAFS — active since 1 July 2026, no numbered issue located

[SFS 2026:617](https://www.svenskforfattningssamling.se/sites/default/files/sfs/2026-05/SFS2026-617.pdf) added FRAFS. [FRA](https://www.fra.se/cyberforsvar/ncsc/foreskrifter.4.1c31366219e925a606961.html) lists six inherited rules. [NCSC's index](https://www.ncsc.se/sv/regler-och-foreskrifter/) adds MSBFS 2020:6 to MSBFS 2020:7 and MCFFS 2026:1, 7, 8, 11 and 12. Responsibility transferred with those designations intact. Neither index nor [FRA's legislation page](https://www.fra.se/omfra/tillstandkontrollochgranskning/lagstiftning.4.55af049f184e92956c42a65.html) established a separate FRAFS issue or an exhaustive zero. Evidence in `raw/sfs617.pdf`, `fra.html`, `ncsc.html`, `fra-law.html`.

**Next action.** At the 2027 budget submission check for FRA's first post-transfer 18 c § list and compare both indexes for FRAFS numbers. Capture the first such issue and its amendments under FRAFS. Keep inherited IDs in their original series.

## UBMFS — active since 1 January 2024, no numbered issue located

[SFS 2023:464](https://www.svenskforfattningssamling.se/sites/default/files/sfs/2023-06/SFS2023-464.pdf) added UBMFS. [SFS 2025:37, 2 §](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/forordning-202537-om-skyldighet-att-lamna_sfs-2025-37/) authorises implementing rules. The [publication catalogue](https://ubm.se/publikationer), [280 sitemap locations](https://ubm.se/sitemap1.xml.gz), [2025 annual report](https://ubm.se/publikationer/publikationer/2026-02-20-arsredovisning-2025) and [2027–29 budget submission](https://ubm.se/publikationer/publikationer/2026-02-20-budgetunderlag-2027-2029) yielded no numbered UBMFS or in-force list. The catalogue's MCF 2026:04554 is a consultation response. Evidence in `raw/sfs464.pdf`, `ubm37.html` and `ubm*`.

**Next action.** Check the next public budget submission and accompanying documents for a separate 18 c § list, then compare new publications with the saved sitemap. Require an affirmative register entry or explicit nil statement before assigning a total.

## MTTAFS — starts 1 January 2027

[SFS 2026:1403, pp. 1–2](https://www.svenskforfattningssamling.se/sites/default/files/sfs/2026-06/SFS2026-1403.pdf) introduces MTTAFS and removes Trafikanalys as a KAMFS user. The next day's amendment retains MTTAFS. No advance issue identified. See `raw/sfs1403.pdf` and `raw/sfs2047.pdf`.

**Next action.** From 1 January check the new authority's publication index for its first MTTAFS number and transition provisions. Reconcile inherited MTFS and Trafikanalys-issued KAMFS rules by original ID before adding any new base.

## DMYFS — starts 2 January 2027

[SFS 2026:2047, pp. 1–2](https://www.svenskforfattningssamling.se/sites/default/files/sfs/2026-11/SFS2026-2047.pdf) adds DMYFS and removes both Myndigheten för digital förvaltning and Post- och telestyrelsen from the annex. The 1 January version still includes MDFFS. Use the date in the [inventory](../../data/inventory.csv) over the shorthand in [phase 0](../phase0-notes.md). No advance issue identified. See `raw/sfs2047.pdf` and `raw/sfs725.html`.

**Next action.** From 2 January check Digitaliseringsmyndigheten's register and first DMYFS issue. Reconcile both MDFFS and PTSFS predecessor lists against express continuation, amendment or repeal information. Do not renumber inherited rules on the strength of the annex change alone.
