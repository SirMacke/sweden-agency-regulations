# Scanner gap rerun — 2026-12-10

73 collections (2,548 document rows, 15,844 citations) rescanned successfully from existing docs.csv and local texts, using build/sfs_index.json and /home/t3/src/sweden-law/laws.csv. Nine regression tests pass.

## New candidates

Compared against each collection's existing candidates CSV(s) in work and data/verified, using (reg, cited SFS, cited chapter, cited paragraph). The canonical TSFS scan is the baseline; the obsolete lagar-only scratch scan had already caught the two missed TSFS references. Distinct provisions of a title mismatch are retained. Source provision labels are best-effort, and context is a nearby excerpt. Existing-reference changes from the earlier interval-start parser fix are not new references for these three gaps and are excluded.

| Collection | Sentence fallback | Title mismatch | Bare SFS |
|---|---:|---:|---:|
| AAFS | 3 | 0 | 0 |
| AFFS | 0 | 1 | 0 |
| BFS | 1 | 0 | 0 |
| FFFS | 3 | 0 | 0 |
| LMFS | 2 | 0 | 0 |
| LST22 | 0 | 0 | 2 |
| MEMYFS | 1 | 0 | 0 |
| RFS | 2 | 0 | 62 |
| SJOFS | 3 | 0 | 0 |
| SOS | 0 | 1 | 0 |
| STAFS | 1 | 0 | 0 |
| TSFS | 4 | 2 | 0 |
| TVFS | 1 | 0 | 0 |
| **Total** | **21** | **4** | **64** |

All other scanned collections have zero new candidates from these three gaps. Total 89 rows, not confirmed findings. Fallback: 17 actInactive, 2 inactive, 2 unknown. Bare SFS: 39 actInactive, 25 unknown.

- TSFS 2011:2, 1 kap. 2 § (test-ASP definition), cites repealed 1992:1119; TSFS 2020:29, 5 kap. 2 §, cites nonexistent 2017:1470 (catalogue title identifies 2007:1470; this suggestion is manually added to the CSV). Both are now live.
- Bare SFS: RFS 1983:1's appendix expressly applies listed government-issued acts. 64 numbered rows; 62 non-ok, including 1959:419 whose title alone contains “övergångsbestämmelser”. LST22's 22FS 1981:18 has two adjacent/no-space SFS markers. Agency designations are not taken as SFS.
- Title comparison is conservative: exact catalogue title after normalisation, suppress shortened/extended versions and related successor titles, prefer unambiguous same-year matches (cross-year only one changed digit). This can miss paraphrases and major title changes. AFFS 2023:1 names LOU but cites 2016:1146 (LUF); SOS HSLF-FS 2025:51 names patientsäkerhetsförordningen but cites 2010:659 in amendment HSLF-FS 2026:42's ingress, not an operative provision. The latter is a real number/title mismatch but false positive for a live citation.
- Local-window fallback can expose historical or superseded references (e.g. TSFS 2015:60 and TSFS 2011:116, transitional clauses; three Sjöfartsverket hits are amendment ingresses). Unknown older SFS numbers may reflect catalogue coverage. All rows require verification, including the RFS appendix's current legal applicability.

## TSFS print check

**Yes, both provisions.** TSFS 2012:67's original printed PDF does not contain the two new provisions. [TSFS 2012:114](https://www.transportstyrelsen.se/TSFS/TSFS%202012_114.pdf), printed 7 November 2012, effective 21 November 2012, introduces 3 kap. 1 a § (p. 1) and 4 kap. 11 a § (p. 2). Both printed provisions say “definieras i förordningen (2011:1553) om behörigheter för sjöpersonal”. Correct number 2011:1533. The cached official publication-history page lists the later TSFS 2017:102 as adding only 4 kap. 51 § and its heading, so does not change either provision. Official amendment PDF and extracted text are saved here.

Only this amendment PDF was fetched, using cached robots.txt and the prescribed crawler user agent. No findings, archives, reports outside this scratch folder, site files, commits or Lean builds changed by this task.
