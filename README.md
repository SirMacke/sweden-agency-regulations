# sweden-agency-regulations

This repository checks Swedish agency regulations (myndighetsföreskrifter) for references to SFS acts and
paragraphs that are no longer in force, and proves each confirmed finding in Lean 4. Phase 1 covered three
collections: Boverket (BFS), Finansinspektionen (FFFS) and Socialstyrelsen (SOSFS and HSLF-FS). Phase 2 batch 1
added eight more: AFS, MCFFS, SSMFS, KIFS, SKSFS, HVMFS, EIFS and KFMFS. Batch 2 added LMFS, KAMFS, PFS, SCB-FS,
CSNFS, STEMFS, MIGRFS and PMFS, batch 3 IAFFS, IMYFS, KFS, RIFS, RGKFS, SGU-FS, SiSFS and UHRFS, and batch 4
MEMYFS, MDFFS, MTFS, KRFS, TVFS, TPPVFS and UFS. Batch 5 added KVFS, KBVFS, AFFS, ELSÄK-FS, SIFS, TRVFS, KOVFS,
NFS, SvKFS and FFS, followed by TSFS. Batch 6 added VALFS, VRFS, RA-FS, SJÖFS, STFS, MYHFS, LIVSFS, TFS,
PRVFS, DVFS, FKFS and ÅFS. It is a pilot: no lawyer has reviewed the page or the data, and no agency has been
contacted.

**Built on Gustav Fredrikson's [lean-swedish-law](https://github.com/GustavFredrikson/lean-swedish-law).** Its Lean
kernel and its structure of the SFS statute book are used unchanged (Lake dependency `SweLaw`, pinned at commit
`7f2ef8a`). This repository adds the agency-regulation layer on top.

- [RAPPORT.md](RAPPORT.md): the report (svenska)
- [REPORT.md](REPORT.md): short version in English
- [REPRODUCE.md](REPRODUCE.md): how to get the same results from a fresh clone
- [results/](results/): published findings and unpublished candidates, machine-readable
- Site: https://sirmacke.github.io/sweden-agency-regulations/ (built from `site/` by `.github/workflows/pages.yml`)

Status: Phase 2 batch 6 done, 10 December 2026. 57 of 91 collections checked: 1,759 regulations,
13,834 citations, 739 candidates. There are 231 references to SFS law no longer in force in 126 regulations
(147 in provisions that still apply, across 89 regulations; 84 in 37 regulations for schemes that have ended),
each checked against the current and the printed text and proved in Lean (`AgencyLaw/`).
There are also 19 misprinted SFS numbers and 5 places where an agency's consolidated
version differs from the printed text. 10 Phase 1 findings were withdrawn after the printed-text check
(`data/verified/print_check.csv`); no published Phase 2 finding was withdrawn. Batches 5 and 6 used text from the
lagar corpus where agency sites could not be read from the server; coverage is partial where readable text is missing.
Eleven potential findings, including one misprint and the reference in RA-FS 2009:1, await printed PDFs and are
not published. AGVFS and SJVFS are still skipped because robots.txt disallows fetching their printed regulations.
SKOLFS was skipped because in-force status could not be established; 11 regulations await browser checks.
SKVFS, KKVFS, PTSFS and BOLFS also await browser fetching (see [docs/browser-queue.md](docs/browser-queue.md)).
Phase 2 continues with more collections.

Pipeline and commands: [REPRODUCE.md](REPRODUCE.md). Progress: `docs/phase1-checkpoint.md`. Per-collection notes:
`docs/collections/`.

## Releases

Releases mark milestones, not batches. v0.1.0 is the pilot; v0.2.0, v0.3.0 and v0.4.0 are Phase 2 batches 1–3.
From 10 Dec 2026, new findings go to `main` and the page without a release; the next release comes at the end of
Phase 2, or at most once a week with a summary of all batches since the last one. A correction that lowers a
published number may get a patch release. The notes have a short "what changed" table, say plainly when a number
went down, and say that no lawyer has reviewed the findings. They are kept in `docs/releases/` and published with
`gh release create <tag> --title "<tag> – <name>" --notes-file docs/releases/<tag>.md`.

## Licens / License

- The code and the results in this repository are under the MIT licence (see [LICENSE](LICENSE)).
- The regulation texts are public documents and are not covered by copyright (1 kap. 9 § upphovsrättslagen).
- The dependency lean-swedish-law by Gustav Fredrikson is CC0.

## Rules for agents working here

- **Lean builds:** run them one at a time, always as
  `MALLOC_ARENA_MAX=2 timeout 30m prlimit --as=16000000000 lake build <target>` (16 GB address-space cap, Lean single-threaded via `-j1` in lakefile.toml; if a build hits the cap or the timeout, stop and report, never raise it). The T3 server has 47 GB, shared with
  other agent threads. An uncapped build of a false claim against lean-swedish-law's large `SweLaw.S.y2017` module
  grew to 43 GB and stalled the server (9 December 2026). Negative tests use small stub catalogues, never Gustav's
  big modules.
  The cap is 16 GB because Lean 4.35 cannot start under 8 GB of address space (`failed to create thread`); Max
  chose 16 GB on 10 December 2026.
- Web fetching: robots.txt; at most one request per 1.1 s per host; User-Agent
  `Mozilla/5.0 (compatible; research-crawler/0.1)`; no contact with agencies or anyone else.

The Phase 0 notes below are kept as written.

## Prior work

- **lean-swedish-law** (GustavFredrikson, CC0, pilot 8 December 2026) covers SFS only: 85,002 cross-references and
  919 proved references to repealed law. Its README, REPORT.md (including "Next steps") and BEMYNDIGANDE.md do not
  mention agency regulations. It has no issues.
- **lexifina/sweden-law** lists "Agency regulations (myndighetsföreskrifter), EU law and case law" under *What it
  does not show* (README.en.md). Its only issue (#1) is Gustav's announcement. No other Lexifina repo is Swedish.
- **lagen.nu** mirrors some agency collections as text but does not audit them.
- Web searches (Swedish and English) found no audit of agency regulations against repealed law. Related
  public work is listed under "How agencies maintain their regulations" below.

Conclusion: nobody covers this yet.

## Inventory

[`data/inventory.csv`](data/inventory.csv): **91 collections**.

- 69 central collections named in bilaga 1 to författningssamlingsförordningen (1976:725), as in force after
  SFS 2026:2047. Two are new from 1 January 2027 (DMYFS, MTTAFS) and two end then (MDFFS, MTFS), so 67 are
  current today. Several collections are shared: HSLF-FS serves eight health agencies, KRFS nine culture agencies.
- 21 county collections (01FS–25FS, länsstyrelserna).
- 1 Riksdag agency collection (RFS). Other Riksdag-side collections (for example the Riksbank's) are not yet checked.

Columns: agency, users, URL (from lagrummet.se, Domstolsverket's portal), how it publishes, whether consolidated
versions exist, regulations in force, how that count was made, what the one-page probe saw, and scraping
difficulty (1 easy to 3 hard; `?` means heuristic, not checked by hand).

**Regulations in force.** Exact only for Boverket: **53 base regulations** (plus 63 amendments and 15 general
advice documents), from its API with `upphavd=nej`. For the rest, the probe counted 1,965 distinct designations
on 42 central listing pages (median 14 per page). Those pages mix in-force, amending and sometimes repealed
documents, and 20 pages show nothing without JavaScript. *Assumption, not measured:* about 2,000–4,000 central
base regulations in force, plus several thousand mostly local county regulations (hunting, nature reserves,
traffic). Phase 1 should count from each agency's regelförteckning (see gotchas).

Files: [`data/central_collections_1976_725.csv`](data/central_collections_1976_725.csv) (transcribed annex),
[`data/lagrummet_sources.csv`](data/lagrummet_sources.csv), [`data/probe.csv`](data/probe.csv),
[`data/overrides.csv`](data/overrides.csv) (hand-checked facts that win over the heuristic).

## Feasibility sample

Scope: 10 Boverket documents (BFS, via its API) and 8 Finansinspektionen regulations (FFFS, consolidated PDFs where
available). Citations of the form "lagen (2011:1244)" or "SFS 2011:1244" were looked up in lexifina/sweden-law's
`laws.csv`, the source lean-swedish-law is built from. Results: [`data/sample_refs.csv`](data/sample_refs.csv)
(325 citations) and [`data/sample_findings.csv`](data/sample_findings.csv).

- BFS: 88 citations in 10 documents, 23 to repealed acts (most in original texts that were later amended).
- FFFS: 237 citations in 8 documents, 7 to repealed acts, 1 to an act with a repeal date set.
- Paragraph pointers ("3 kap. 5 §") are far more common: 11–642 per document.

Two findings that survive a check of the current text:

1. **BFS 2011:14** (certification of site supervisors, kontrollansvariga), 9 § as amended by BFS 2025:4: lists
   *lagen (2006:545) om skyddsrum* and *förordningen (2006:638) om skyddsrum*. Both were repealed on 1 June 2026
   and replaced by SFS 2026:440 and 2026:443. Recent, but a clean example. Boverket updated other names in
   the same paragraph in 2015 and 2023, so the agency does maintain these lists.
2. **FFFS 2007:17** (trading venues), 4 kap. 11 §, in FI's consolidated version updated 3 December 2026: an
   exchange's disciplinary board votes "according to 18 § förvaltningslagen (1986:223)". That act was repealed
   on 1 July 2018 (replaced by SFS 2017:900).

Also: BOFS 1984:8, a 1984 Bostadsstyrelsen regulation that Boverket's API still lists as in force, cites six acts
repealed between 1989 and 2001. That points to repealing it rather than rewording it.

Each finding still needs a check against the printed regulation before any report.

## How agencies maintain their regulations (public sources)

- **Regelförteckning duty.** Every agency under the government must keep a list of all its regulations and general
  advice in force and send it to the government every year with its budgetunderlag (18 c §
  författningssamlingsförordningen (1976:725); SB PM 2025:4 *Myndigheternas föreskrifter*, section 11.9).
- **Regelförenkling.** SB PM 2025:4 (Statsrådsberedningen, June 2025), section 4.7: simplification includes
  clearing out outdated rules. The government has reported on simplification every year since 1985 (prop.
  1983/84:119). Current targets: skr. 2021/22:3.
- **Statskontoret's assignment** (regeringsbeslut 2026-06-04, KN2026/01269): analyse the effect of the
  simplification assignments in agencies' 2024 and 2025 regleringsbrev. Report due 5 February 2027. It is about
  regulatory burden on companies, not reference hygiene.
- **History.** Förordning (1981:305) om översyn av statliga myndigheters föreskrifter, anvisningar och råd (now
  repealed) ordered a one-off review. In February 2009 Socialstyrelsen reviewed SOSFS and repealed a batch of
  regulations. One of the reasons it gave: they "innehåller hänvisningar till författningar som upphört att gälla"
  (contain references to repealed law). Source: Meddelandeblad, art. nr 2009-126-78 (read); 2009-126-77 is a
  companion notice on health care (not read).
- **Staff time or cost:** no public figure found for how many hours agencies spend reviewing references. The
  report must not invent one. Any comparison should use a cited figure or be labelled as an assumption.

## Gotchas

- **Scan the current text.** Boverket's base-regulation PDFs are the original text. BFS 2011:14's original cites
  three acts that later amendments replaced. Use consolidated versions (FI: `fsYYNNk-*.pdf`) or apply the
  amendments.
- **laws.csv gaps.** A cited act missing from `laws.csv` is "unknown", not "in force". 260 SFS documents could not
  be read, and very old repealed acts are missing. The regex also catches agency series without a prefix, such as
  "Boverkets byggregler (2011:6)". Filter those by the preceding words.
- **Context matters.** "Genom förordningen upphävs kungörelsen (1974:255)" and transitional clauses cite repealed
  law on purpose. Use lean-swedish-law's context classes (live, redirected, past period).
- **Access.** www4.skatteverket.se (SKVFS) rejects a non-browser User-Agent. transportstyrelsen.se timed out from
  this VM. Konkurrensverket and Konsumentverket returned 403. The KVFS and KBVFS links on lagrummet are dead.
  Boverket's API is at `https://api.boverket.se/forfattningssamling/v1/` (not stated in its PDF).
- **Annex quirks.** Bilaga 1 writes "SvKF" and "PTFS", but the agencies use SvKFS and PTSFS. FRAFS, STAFS and UBMFS
  are missing from lagrummet's list.
- **Copyright.** Regulations carry no copyright (upphovsrättslagen 1 kap. 9 §). Annexes may include standards or maps
  that do.

## Method and politeness

One request per URL, at least 1.1 s apart, robots.txt checked, generic User-Agent, no bulk download.
Fetched pages are kept outside the repo. Scripts:

| Script | Does |
|---|---|
| `tools/lagrummet_list.py` | parse lagrummet.se/rattskalla into `data/lagrummet_sources.csv` |
| `tools/probe_listings.py` | fetch each listing page once; count designations and PDF links |
| `tools/build_inventory.py` | merge everything into `data/inventory.csv` |
| `tools/sfs_refscan.py` | find SFS citations in text files and look up their status in `laws.csv` |

## Credit

SFS status data: [lexifina/sweden-law](https://github.com/lexifina/sweden-law) (Källa: Sveriges riksdag). Kernel to be
reused in Phase 1: [GustavFredrikson/lean-swedish-law](https://github.com/GustavFredrikson/lean-swedish-law) (CC0).
Regulation text for collections whose agency sites the server could not read:
[lagar](https://github.com/jacksonmafra-umain/lagar) (MIT, commit `17d82d3`, collected 29–30 October 2026).
Scanned PDFs without a text layer are gaps in coverage; every published finding is checked against the official
printed regulation.

See [`docs/usage-log.md`](docs/usage-log.md) for time and usage per phase, and [`docs/plan.md`](docs/plan.md)
for the pilot choice and estimates.
