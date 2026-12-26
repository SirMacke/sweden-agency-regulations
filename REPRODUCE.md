# Reproduce

There are two levels:

- **A. Rebuild from the committed data.** Regenerates the Lean files, the proofs, the report tables, the site data
  and `results/` from `data/`. Deterministic and offline apart from the clones. This is how to check the published
  results.
- **B. Re-run the whole pipeline** from the agencies' websites. Fetching gives today's texts, not those of
  9 December 2026, and two steps are done by agents reading documents, not by scripts. Expect differences.

**Scope:** the published agency and county-board proofs, report tables and exports are reproduced below. The
municipal map and its independently reviewed records have their own [build steps](#municipal-site).
See [the municipal audit summary](docs/municipal-summary.md) for coverage, verdicts and reconciliation.
Keep the municipal totals separate from agency and county figures.

## Requirements

- git and a Unix shell.
- Lean via [elan](https://github.com/leanprover/elan). `lean-toolchain` pins `leanprover/lean4:v4.35.0`; elan
  installs it on the first `lake` call. The only Lake dependency is `SweLaw`
  ([lean-swedish-law](https://github.com/GustavFredrikson/lean-swedish-law), CC0), pinned in `lakefile.toml` and
  `lake-manifest.json` at `7f2ef8aff53571d3ad2522aa53cec388c7ca513a`. No Mathlib.
- Python 3.10 or later (tested with 3.13.5). The scan, Lean generation, report and export scripts use the standard
  library only. The fetch scripts need `pypdf` (and `cryptography` for encrypted PDFs). `tools/screenshot.py`, used
  only for page review, needs `playwright` and `pillow`.

```sh
curl -sSf https://raw.githubusercontent.com/leanprover/elan/master/elan-init.sh | sh -s -- -y --default-toolchain none

git clone https://github.com/SirMacke/sweden-agency-regulations foreskrifter
git clone https://github.com/GustavFredrikson/lean-swedish-law
git -C lean-swedish-law checkout 7f2ef8aff53571d3ad2522aa53cec388c7ca513a
git clone https://github.com/lexifina/sweden-law
git -C sweden-law checkout 773972bb09c2e21aa5a7f0007faaa77df7db064c

cd foreskrifter
python3 -m venv .venv
.venv/bin/pip install pypdf==7.3.1 cryptography==51.0.1      # only for level B (fetching)
```

The two source commits are also recorded in `SOURCE_COMMIT`. lean-swedish-law at `7f2ef8a` was itself built from
sweden-law `773972bb09`.

## The SFS index

`tools/sfs_index.py` reads lean-swedish-law's generated Lean files (`SweLaw/S`) and writes the structure the scanner
and the Lean generator share. The scanner also flags 112 sections with only future wording in the 28 October
snapshot. [Section starts](data/section_starts.csv) are transcribed from the commencement markers in the
corresponding paths in the pinned sweden-law tree. The index adds `future_from` without changing the catalogue
status or proof offsets. A `futureWording` flag needs a date check and never proves a missing section.

```sh
mkdir -p build
python3 -I tools/sfs_index.py ../lean-swedish-law > build/sfs_index.json
# stderr: 11437 acts, 102278 paragraphs
```

`build/` and `work/` are not in git.

## A. Rebuild from the committed data

```sh
python3 -I tools/gen_lean.py build/sfs_index.json data/findings.csv AgencyLaw/F
python3 -I tools/build_kommun_site.py --laws ../sweden-law/laws.csv
python3 -I tools/gen_kommun_lean.py --laws ../sweden-law/laws.csv
python3 -I tools/test_kommun_lean.py
python3 -I tools/test_agency_recheck.py
python3 -I tools/test_reviewed_citations.py
export LEAN_NUM_THREADS=1
MALLOC_ARENA_MAX=2 timeout 30m prlimit --as=16000000000 lake build AgencyLaw
python3 -I tools/report_tables.py
python3 -I tools/build_site_data.py
python3 -I tools/export_results.py --sweden-law ../sweden-law
git status
```

- `gen_lean.py` writes one `AgencyLaw/F/<COLL>.lean` per collection with findings and `AgencyLaw.lean` from the rows of `data/findings.csv`
  with `status=confirmed`. Each finding's evidence is rebuilt from the index. For collections with more than
  50 findings, Lean checks batches of up to 12 and combines their proofs in the original order to limit memory use.
- `lake build` fetches SweLaw into `.lake/packages`, then checks every proof: in each collection's module,
  `findings_ok` (every finding holds) and `count`, plus the negative tests in `AgencyLaw/Test.lean` on a small stub
  catalogue. The first run also compiles the SweLaw modules the findings import. Run one build at a time, always with
  this cap (16 GB of address space, 30 minutes; see AGENTS.md). If it hits the
  cap or the timeout, stop and report; do not raise it. CI runs the same command (`.github/workflows/lean.yml`).
- `data/checked.csv` is the registry of checked and skipped collections, their scope, exact counts where known,
  and fetch dates. The two reporting scripts read this registry, the archived scanner inputs and the positive
  printed-text checks. `report_tables.py` rewrites the generated parts of `RAPPORT.md` (between `<!-- FINDINGS-SUMMARY -->`,
  `<!-- FINDINGS-TABLE -->` and the next section) from `data/findings.csv` and `data/verified/`.
- `build_site_data.py` writes the agency files `collections.json`, `findings.json` and `summary.json` in `site/data/`.
  It also validates the approved IDs and categories in `results/reviewed-citations.csv` and copies them
  to `site/data/reviewed-citations.json` for the separate review of rule-making powers and EU references.
  Run `python3 -I tools/test_reviewed_citations.py` to check the export against the register and the
  [report](docs/hanvisningsfel.md). The Phase 1 build skips this file.
- `export_results.py` writes:
  - `results/findings.csv`: the published findings, that is rows of `data/findings.csv` with `status=confirmed`
    **and** `found=yes` in `data/verified/print_check.csv`. These are the findings Lean proves.
  - `results/candidates.jsonl`: every other scanner candidate or verification row, with its status. None of these is
    a finding.
  - `results/summary.json`: the counts, with the Phase 1 counts in a separate `phase1` block.
  - `SOURCE_COMMIT`: the lean-swedish-law commit (from `lake-manifest.json`), the checked-out commit of the sweden-law
    clone given by `--sweden-law` (default `~/src/sweden-law`; it must be a git clone), and the retrieval dates per
    collection from `data/citations/*-docs.csv` and, where present, `work/*/docs.csv`.

All four Python steps are deterministic. During Phase 2 work, the registry and scanner archives can precede
publication: do not regenerate the live site or report until the verification review and Lean build are complete.
To reproduce the original pilot rather than the expanded data, use `--phase1` on both reporting scripts; this also
omits the newly added `date_first` and `date_last` summary fields for byte compatibility. Run
`python3 -I tools/test_phase1.py` to compare the three JSON files and RAPPORT.md against the committed pilot
snapshot in a temporary tree (no site files in the current checkout are touched). One exception
while Phase 2 is under way: the committed `results/candidates.jsonl`, `results/summary.json` and `SOURCE_COMMIT` were
written with Phase 2 files in `data/verified/` and `work/` that are not all in git yet, so these three can differ.
`results/findings.csv` and the `phase1` block of `results/summary.json` do not.

### Expected counts

| What | Count | Where |
|---|---|---|
| Regulations read | 220 (BFS 50, FFFS 69, Socialstyrelsen 101) | `data/citations/*-docs.csv` (`SOS-docs.csv` also lists 3 not yet in force) |
| Citations read by the scanner | 3,538 (BFS 465, FFFS 2,098, SOS 975) | `data/citations/{BFS,FFFS,SOS}.csv` |
| Candidates | 78 (BFS 19, FFFS 31, SOS 28) | `data/verified/*-candidates.csv`; `phase1.candidates_total` |
| Published findings, proved | 33: 30 live, 3 legacy (BFS 3, FFFS 6, SOS 24) | `results/findings.csv`; `count` theorems in `AgencyLaw/F/` |
| Withdrawn after the printed-text check | 10 | `status=withdrawn` in `data/findings.csv` |
| Printed-text check, Phase 1 rows | 48: 37 yes, 11 no | `data/verified/print_check.csv` (ids without `P2-`) |
| Misprinted SFS numbers | 6 (not proved) | RAPPORT.md |
| Consolidated version differs from print | 3 (not proved) | RAPPORT.md |

With only the Phase 1 data, `results/summary.json` has `published_findings: 33`, `candidates_total: 78` and
`candidates_not_published: 45`.

### Municipal site

Use the pinned sweden-law checkout above. This step works offline without Lean or the original PDFs.

```sh
python3 -I tools/build_kommun_site.py --laws ../sweden-law/laws.csv
git diff --exit-code -- site/data/kommuner.json
python3 -m http.server 8000 --bind 127.0.0.1 --directory site
```

Open `http://127.0.0.1:8000/` and select Municipalities, or use `#kommun-karta` for the map and `#kommuner`
for the records. The builder writes only `site/data/kommuner.json`.
It reads the registry and document inventories (including the M0b add-on and B4, excluding support PDFs),
then joins final M0–M10 and B4 verdicts to print records. It applies the six M10 page corrections before
checking all 150 prior rows and 22 joins in `final_reconcile_B4.csv`. The 39 qualified B4 rows include five
previously held keys. Separate source provisions can cite the same law.
The site builder applies [the December corrections](data/kommun/corrections_20261225.csv) to the original stable IDs in `data/kommun/ids.csv`. It then applies the [reviewed additions and relocations](data/kommun/review_20261225.md).
There are 614 findings, 97 misprints and 17 separate statements of legal basis. Source coverage is 289 of 290
municipalities (Karlstad missing). Some M0b and B4 checks use recorded PDF text layers.

For the proofs run the level A commands above. `gen_kommun_lean.py` checks the site against those joins,
reads pilot quotes from `publication_M0.csv` and other quotes from the print checks, and applies the
[reviewed longer passages](data/kommun/proof_context.csv) by PDF hash. It checks the SFS index and the site's
exception flags before writing [the register](results/municipal.csv), the batch modules and their import list.
The register describes the expected proof set. Only a successful capped build verifies the claims.
The build imports the municipal tests and the original batches and December supplements through `AgencyLaw.Municipal`. See
[the review summary](docs/municipal-summary.md#lean-verification-22-december-2026).

The 290 simplified municipal outlines in `site/data/municipal-map.json` are already included. To rebuild
them separately, use the [pinned SCB archive and converter](docs/review/municipal-map.md#boundary-source-and-rebuild).
The map uses no third-party service. If a map asset is unavailable, the alphabetical grid still opens the records.

Misprint targets are likely readings, including historical numbers. For M3's printed 1994:208 the final
review identifies 1994:1236 (2023:133 is its successor). For M7-30/31/40 the verified sheets and pinned
catalogue identify the named ordinance as 2003:789. The review prose says 2003:799, an unrelated amendment.
M7-215/216 display the full printed 2018:14:62 while retaining the scanner key 2018:14.

### Historical municipal pilot export (M0)

The following describes the original pilot builder at the M0 stage. It expects publication sheets for all
batches and does not handle M0b or B4. Use the municipal site command above for the current review.

```sh
python3 -I tools/build_kommun_data.py --laws ../sweden-law/laws.csv
```

This offline build uses the SFS index, the law catalogue (including `data/amendments.csv` for removed provisions),
the SCB municipality registry and all available `data/kommun/final_verdicts_M<n>.csv`. Only kept, confirmed live
findings and kept typos with positive PDF print checks are exported. M0 uses the inputs in `data/kommun_pilot/`;
subsequent batches use `data/kommun/verified/` and `manifest_M<n>.csv`, `documents_M<n>.csv`,
`print_check_M<n>.csv` in `data/kommun/`. For each completed batch prepare `publication_M<n>.csv`
with `id,kap,par,list_only,quote,note_sv,note_en`: chapter/section disambiguate equal keys, the quote
can be taken from the print check, and the two concise notes reflect the final review (typo notes are generated).
An optional `repealed_by` column supplies the reviewed amending SFS for a removed provision of an act still
in force if the verification's `replaced_by` does not identify it; leave blank if the provision never existed.
Coverage uses the successful documents and `metrics_M<n>.csv` if available (municipality, documents, citations,
and optionally blocked=yes/no); otherwise citation counts come from `work/kommun/<municipality>/citations.csv`
and blocked sites from the browser queue. Archive metrics with future batches for offline reproducibility.

Outputs: `data/kommun/findings.csv`, `typos.csv`, and persistent `ids.csv` (keep existing mappings even if a
finding is later withdrawn), plus the preview `build/kommun.json`. No site files or Lean files are changed.
M0: 8 municipalities checked, 2 blocked at the time of the pilot, 27 documents, 340 scanner citations,
19 live findings (14 operative, 5 information-list only), 4 typos, 3 held and 1 historical. The held and
historical rows contribute only to counts. See `data/kommun/opus_check_M0.md`.

## B. Re-run the whole pipeline

Per collection `C` (Phase 1: `BFS`, `FFFS`, `SOS`). Fetching follows the rules in AGENTS.md: robots.txt, at most one
request per 1.1 s per host, User-Agent `Mozilla/5.0 (compatible; research-crawler/0.1)`.

1. **Fetch** the current texts into `work/C/` (`docs.csv`, `raw/`, `txt/`). Downloads are cached in `work/C/raw/`.

   ```sh
   .venv/bin/python -I tools/fetch_bfs.py --today 2026-12-09     # also: --refresh-lists
   .venv/bin/python -I tools/fetch_fffs.py                       # optional: --limit N; uses today's date
   .venv/bin/python -I tools/fetch_sos.py                        # snapshot date 2026-12-09 is fixed in the script
   ```

   `tools/fetch_sos.py` writes to the hard-coded path `/home/t3/foreskrifter/work/SOS`. Change `ROOT` at the top of
   the script if the clone is elsewhere. Phase 2 adds one `tools/fetch_<coll>.py` per collection, following
   `docs/phase2-brief.md` and `docs/fetch-brief.md`.

2. **Scan** for citations and check each one against the index:

   ```sh
   python3 -I tools/scan.py build/sfs_index.json work/C/docs.csv > work/C/citations.csv
   ```

3. **Candidates**: live citations whose verdict is not `ok`, with lean-swedish-law's redirect rule if it has one:

   ```sh
   python3 -I tools/candidates.py work/C/citations.csv ../lean-swedish-law/results/redirects.csv > work/C/candidates.csv
   ```

   Record the collection in `data/checked.csv` (including checked scope/counts and retrieval date from `docs.csv`,
   or skipped status and reason if access was not possible). Archive the scanner inputs for each checked collection:

   ```sh
   python3 -I tools/archive_scan.py C
   ```

   For counties with [additional texts from 12 December](docs/collections/county-coverage.md),
   replay and verify the increment separately. A copy of the original work directory alone would
   overwrite those additions.

   This copies `work/C/docs.csv`, `work/C/citations.csv` and `work/C/candidates.csv` to
   `data/citations/C-docs.csv`, `data/citations/C.csv` and `data/verified/C-candidates.csv` respectively.

4. **Verify (manual, done by agents).** Each candidate is read in context and given a status (`confirmed`,
   `superseded`, `historical`, `not_yet`, `misread`, `typo`) as described in `docs/verify-brief.md`, written to
   `data/verified/C.csv`. In Phase 1, FFFS and SOS were verified by AI agents;
   BFS was checked by hand without a per-candidate file. No script does this step.

5. **Print check (manual, done by an agent).** Each `confirmed` and `typo` row is looked up in the printed PDF that
   gives the provision its current wording, as described in `docs/print-check-brief.md`, and recorded in
   `data/verified/print_check.csv` (`found` = `yes`, `no` or `unclear`). No script does this step either. Only
   `found=yes` is published: `export_results.py` keeps a confirmed finding without it out of `results/findings.csv`
   (status `confirmed_without_positive_print_check`), and `build_site_data.py` stops with an error.

6. **Add findings** to `data/findings.csv` after the printed-text check and review (Phase 2 and later):

   ```sh
   python3 -I tools/import_verified.py C > build/spec_C.txt
   python3 -I tools/add_findings.py build/spec_C.txt ../sweden-law/laws.csv
   ```

   `import_verified.py` reads `data/verified/C.csv` and matches confirmed rows to `P2-C-n` print-check ids
   by regulation, provision and cited SFS number in the printed quote. Missing or ambiguous matches stop the import;
   only `found=yes` yields a spec row. `add_findings.py` reads `data/citations/C.csv`, skips ids already
   in `data/findings.csv` and appends the rest with `status=confirmed`. The historical Phase 1 spec files
   (including the hand-written BFS spec and the later SOS-25) are kept in `data/specs/`; `data/findings.csv` is the record. In Phase 1 the
   print check came after this step, so the 10 findings it ruled out were kept in `data/findings.csv` with
   `status=withdrawn`, set by hand.

7. **Generate the Lean files, build and export**: level A above. For Phase 2 batch 1 (after review, with the
   archived scanner inputs already committed), the complete command sequence is:

   ```sh
   set -e
   for C in AFS MCFFS SSMFS KIFS SKSFS HVMFS EIFS KFMFS; do
       python3 -I tools/import_verified.py "$C" > "build/spec_$C.txt"
       python3 -I tools/add_findings.py "build/spec_$C.txt" ../sweden-law/laws.csv
   done
   python3 -I tools/gen_lean.py build/sfs_index.json data/findings.csv AgencyLaw/F
   MALLOC_ARENA_MAX=2 timeout 30m prlimit --as=16000000000 lake build
   python3 -I tools/build_site_data.py
   python3 -I tools/report_tables.py
   python3 -I tools/export_results.py --sweden-law ../sweden-law
   ```

   Use the actual path to the sweden-law clone if it differs. Update the manually written report and site prose
   separately before publishing; the scripts regenerate only the findings sections and JSON data.

Steps 4 and 5 involve judgement. A re-run with other agents or people may reach different conclusions on borderline
candidates; the published findings are the ones in `data/findings.csv` as committed.

Releases mark milestones and are tagged on GitHub (see README, "Releases"); between releases, `main` is the
published state. To reproduce a release, check out its tag, e.g. `git checkout v0.1.0`, and follow section A.

Licence: the code and results are MIT ([LICENSE](LICENSE)); lean-swedish-law is CC0.
