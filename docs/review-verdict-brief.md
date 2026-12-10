# Brief: second-review verdicts by Codex (Opus checks only the hard cases)

Decision 17 in `docs/plan.md`. Max (10 Dec) did not want to wait two days for the Claude reset. Codex now gives the
verdicts on the evidence file; Opus reads only the verdict file and checks the items marked `low` or `medium`, every
`drop`/`reclass`, and every redirect question. Batch 6 shows why this review matters: Opus dropped 10 of 36 items
and reclassified 8.

You are the reviewer, not the first pass. Your job is to find reasons a finding should NOT be published. A finding
stays only if the evidence shows all of: the cited act (or the cited chapter/section) is repealed or removed; no
clause redirects the reference ("i lag eller annan författning" covers agency regulations, "i lag eller förordning"
does not; also check whether the successor act itself says so); no amendment after the printed text changed or
repealed the provision; the printed text really has the wording (not an extraction artefact); the regulation is in
force per the agency's list (and the list is not stale, see the coverage notes).

## Inputs per batch

- Evidence: `data/pending/evidence_<batch>.md` (or `work/_review/<batch>/evidence.md`).
- First pass: `data/verified/<COLL>.csv`, print checks in `data/pending/print_check_<batch>.csv`.
- Coverage notes: `docs/collections/*<batch>*-coverage.md`.
- Precedent: `data/findings.csv` (published classes and statuses), `docs/verify-brief.md` (status and class
  definitions: `live` vs `legacy`), `docs/plan.md` decisions.
- Law data: `/home/t3/src/sweden-law/laws.csv`; riksdagen.se for transitional provisions. Fetch only when the
  evidence is missing or unclear, politely (AGENTS.md), and say so.

## Output: `work/_review/<batch>/verdicts.csv`

Columns: `id,coll,reg,prov,cited_sfs,first_status,first_class,verdict,status,class,confidence,reason,sources`

- `verdict`: `keep`, `drop`, or `reclass` (status or class changes). For `drop`, `status` is the new status
  (`redirected`, `superseded`, `historical`, `misread`, `not_yet`, `unverified`).
- `confidence`: `high` only when the evidence settles it without judgement; `medium` when a reading of a
  transitional clause or of live/legacy is involved; `low` when evidence is missing.
- `reason`: one or two sentences, in English, citing the deciding text (quote the clause for redirects).
- Same cited act and same question → same verdict across items; note the precedent id.

Also write `work/_review/<batch>/verdicts.md`: counts (keep/drop/reclass by confidence), the redirect questions
decided and how, and a list of items Opus must look at. No edits to data files, no commits.
