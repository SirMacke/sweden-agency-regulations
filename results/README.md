# Results

These exports contain published agency and county-board results only. The separate second-reviewed municipal audit
is not yet imported; see [the municipal audit summary](../docs/municipal-summary.md).

- [findings.csv](findings.csv): confirmed findings with a positive printed-text check, proved in Lean. The pilot has not been reviewed by a lawyer.
- [candidates.jsonl](candidates.jsonl): scanner candidates not published as findings, including rejected and withdrawn candidates and verification rows awaiting import. All are marked unverified as findings, even if a manual check has been made.
- [summary.json](summary.json): counts for the exported results, with Phase 1 counts separately for comparison with the pilot site.

Regenerate with `python3 -I tools/export_results.py --sweden-law /path/to/sweden-law`. Scanner details come from archived `data/verified/*-candidates.csv`; verification-only rows retain their status but lack scanner details. Repeal and replacement fields come from `data/findings.csv` (blank if not recorded there).
