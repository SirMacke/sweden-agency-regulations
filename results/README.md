# Results

## Municipalities

[municipal.csv](municipal.csv) lists 574 reviewed references by stable site ID. Filter `proof` for the
557 proved or 17 unproved records. The `module` column identifies the Lean file, for example
`AgencyLaw.Municipal.M1` is [M1.lean](../AgencyLaw/Municipal/M1.lean). The file includes the source URL,
PDF hash, reviewed quote and physical page. For Trosa B4-212, `page` is the numbered occurrence on page 3
and `site_pages` preserves the original reference on page 11. The 88 misprints remain separate.

See [the review](../docs/municipal-summary.md) and [build instructions](../REPRODUCE.md#municipal-site).

## Agencies and county boards

- [findings.csv](findings.csv): confirmed findings with a positive printed-text check, proved in Lean. The pilot has not been reviewed by a lawyer.
- [candidates.jsonl](candidates.jsonl): scanner candidates not published as findings, including rejected and withdrawn candidates and verification rows awaiting import. All are marked unverified as findings, even if a manual check has been made.
- [summary.json](summary.json): counts for the exported results, with Phase 1 counts separately for comparison with the pilot site.

Regenerate with `python3 -I tools/export_results.py --sweden-law /path/to/sweden-law`. Scanner details come from archived `data/verified/*-candidates.csv`; verification-only rows retain their status but lack scanner details. Repeal and replacement fields come from `data/findings.csv` (blank if not recorded there).
