# Results

## Reviewed citations (24–25 December 2026)

[reviewed-citations.csv](reviewed-citations.csv) accompanies the [Swedish review](../docs/hanvisningsfel.md).
The three categories answer different questions and are separate from the registers below.

- B01–B27 (`bemyndigande`) record one incorrect or incomplete citation of rule-making power per decision
  at the time of issue. Decisions include amendments, so 27 decisions concern 26 base regulations.
- F01–F02 (`eu_artikel`) record two fisheries references affected by later changes to EU articles.
- EU-01–10 and EU-13 (`eu_upphavd`) cover eleven citations of repealed EU rules.

Use `decision` for the printed instrument and `base` for the underlying regulation. Compare `excerpt_sv`
with `provision` on the physical PDF page in `page`, counting the first page as 1. The SHA-256 digest
identifies the PDF at `source_url` as reviewed. The Swedish assessment in `observation_sv` cites the
comparison text at `comparison_url`. Some links show a later statutory version. See the report for the
historical evidence and limits. All rows have `lean_proof=no`.

For example, B18 confirms a printed number error in SIFS 2019:1. The historical classification in
[SIFS.csv](../data/verified/SIFS.csv) and the unverified status in `candidates.jsonl` concern the
separate question of whether an operative provision refers to repealed law.

## Municipalities

[municipal.csv](municipal.csv) lists 614 reviewed references by stable site ID. Filter `proof` for the
599 proved or 15 unproved records. The `module` column identifies the Lean file, for example
`AgencyLaw.Municipal.M1` is [M1.lean](../AgencyLaw/Municipal/M1.lean). The file includes the source URL,
PDF hash, reviewed quote and physical page. For Trosa B4-212, `page` is the numbered occurrence on page 3
and `site_pages` preserves the original reference on page 11. The 97 misprints and 17 statements of legal basis remain separate. See [proof limits](../data/kommun/review_20261225.md).

See [the review](../docs/municipal-summary.md) and [build instructions](../REPRODUCE.md#municipal-site).

## Agencies and county boards

- [findings.csv](findings.csv): confirmed findings with a positive printed-text check, proved in Lean. The pilot has not been reviewed by a lawyer.
- [candidates.jsonl](candidates.jsonl): scanner candidates outside the Lean register, including rejected and withdrawn candidates and verification rows awaiting import. All are marked unverified as findings, even if a manual check has been made.
- [summary.json](summary.json): counts for the exported results, with Phase 1 counts separately for comparison with the pilot site.

Regenerate with `python3 -I tools/export_results.py --sweden-law /path/to/sweden-law`. Scanner details come from archived `data/verified/*-candidates.csv`; verification-only rows retain their status but lack scanner details. Repeal and replacement fields come from `data/findings.csv` (blank if not recorded there).
