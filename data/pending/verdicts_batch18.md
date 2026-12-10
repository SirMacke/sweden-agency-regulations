# Batch 18 — adversarial second review (SKVFS/RSFS)

19/19 candidate rows reviewed offline; no fetching. The verdicts distinguish a credible textual finding from a finding eligible for publication under the project's current printed-PDF rule.

| Verdict | High | Medium | Low | Total |
|---|---:|---:|---:|---:|
| Keep | 0 | 1 | 0 | 1 |
| Drop | 8 | 0 | 10 | 18 |
| Reclass | 0 | 0 | 0 | 0 |
| Total | 8 | 1 | 10 | 19 |

One legacy finding (17) is provisionally publishable subject to the Opus check; zero live or typo findings. Five drops are superseded (11–15), three historical (9, 16, 19), and ten withheld as unverified (1–8, 10, 18). Withheld is not a rejection of the underlying citation.

## In-force and amendment checks

The official 1 January 2026 register's heading explicitly says its scope is regulations in force on that date. I checked its actual entries on pp. 1–3 and 5–6: RSFS 2000:12, 2002:20 and 2003:16 have no listed amendments; RSFS 2002:32 has amendments 2003:25 and 2003:31 (the latter replaces both sections); SKVFS 2004:31 is listed without an amendment; SKVFS 2004:36 is amended by 2005:29; SKVFS 2006:19 by 2009:10 and SKVFS 2006:21 by 2007:29. Reviewed the 18 titles of the 2026 publication list. No title explicitly names any of the retained/withheld bases as amended or repealed except 2004:31. In particular:

- **11–15:** the delivered text expressly says `Dessa föreskrifter har upphävts genom (SKVFS 2026:4)`; the 2026:4 title confirms repeal of the whole regulation, not just one section. All five drop irrespective of their statutory references.
- **10 and 18:** SKVFS 2026:16 is titled `Skatteverkets föreskrifter om skyldighet att lämna kontrolluppgift;` and its body was not delivered. It could supersede parts of the earlier control-information regime without naming all affected rules in the title. It is not proof of repeal, but is an unresolved current-force check: inspect any repeal provisions and effective date in 2026:16 before promoting 10 or 18. This is why 18 is withheld despite having a printed text-layer confirmation. The SRU filing-format regulation (17) is distinct and has no comparably specific overlapping 2026 title.
- **9, 16, 19:** the cited material is an enabling-authority ingress to a historical amending issue, not the substantive provision. The incomplete RSFS 2003:25 text is not required to establish what 2003:31 says, because the latter fully replaces §§ 1–2. The old model-year 2003 car-benefit valuation would in any case not establish a live reference error; the candidate is historical, not a legacy finding.
- **All bases:** the list is a January snapshot, not independent certification of current validity at year-end. The 2026 title audit is limited to the supplied list; no broader claim is warranted. Only 13 of 318 bases were screened.

## Redirect questions and live/legacy

Cross-checked all seven cited SFS numbers in `build/sfs_index.json` and `/home/t3/src/sweden-law/laws.csv`; all are repealed. Read the following local successor transition texts and searched the bodies of the successors for general substitution wording. No redirect of an agency regulation's SFS citation was identified. Same legal question evaluated consistently; the different publication outcomes stem from evidence strength, not contradictory redirect decisions.

- **1994:1563 (1, 4, 5, 8); 1994:1564 (2, 3, 6, 7):** 2022:155/156 original points 2 repeal the old laws on 13 February 2023. Points 5 preserve the cited 26 § / 25 § for movements begun before commencement and received `senast den 31 december 2023`. Points 6: `I övrigt gäller den upphävda lagen fortfarande för förhållanden som hänför sig till tiden före ikraftträdandet.` Points 7 onward address specific movements, tax equivalence, approvals or technical transitions—not a substitution of references in `lag eller annan författning`. The successor 7 kap. 2, 4 §§ require the new taxed-goods procedure and electronic simplified administrative document (or replacement document) for movements within Sweden via another EU country. Both RSFS rules expressly create an exception to the old accompanying-document regime and invoke repealed delegations; the continuing underlying activity does not make those rules live. Legacy if printed evidence secured (compare P2-TFS-8/10; batch 17 Opus rejected converting old-scheme rules to live merely because their sector continues).
- **2001:1227 (10, 17, 18):** 2011:1244 point 22: `Den upphävda lagen gäller dock fortfarande för 2013 och tidigare års taxeringar.` Point 1(f) applies the new regime to control/information statements for calendar year 2013; only specific prior undertakings and orders are addressed in the rest of point 22. 2011:1261 point 10 similarly preserves the former declaration/control-statement ordinance for the old assessments. Neither is a general SFS reference redirect. These are provisions of the old tax-declaration/control-information framework, not intentional citations to an old act in a new rule. Legacy (compare P2-SJVFS-101/104). 17's scanner chapter omission is immaterial to the whole-act finding, but the actual quote must specify 3 kap.
- **1997:750 (9, 16) and 2001:1244 (19):** 2011:1261 points 8–10 repeal them at the end of 2011 and preserve narrowly delimited older cases/years, not the historic authorisation references. Ingress-only exclusion is decisive; no need for publication regardless of these transitions.
- **2001:182 and 2001:589 (11–15):** 2026:126/157 original points 1–2 repeal these acts on 2 April 2026 without redirection. SKVFS 2026:4 supersedes the source regulation anyway, so these citations must not be findings as of December.

## Nine HTML print checks

All nine exact wording checks were checked against the supplied agency issued text, identified by the Löpnr header (not just a third-party extraction). The content supports the cited wording for each item below. But the HTML reproduction is not a printed issue or a PDF text layer: `docs/plan.md` decisions 1 and 10 require an official printed-PDF check and withholding absent that check. In the absence of a later explicit exception, none of the nine are eligible for publication. Do not represent `found=yes` in the first-pass print CSV as an actual printed-PDF check. If Max expressly accepts issued HTML as an alternative source for these older RSFS issues, 1–8 can be reconsidered as medium-confidence legacy; 10 additionally needs the 2026:16 check.

| ID | Issued HTML wording confirmed | Sufficient for publication? |
|---|---|---|
| 1 | RSFS 2000:12 1 and 3 §§: 26 § first paragraph 2 of 1994:1563 | No — printed PDF missing |
| 2 | RSFS 2000:12 1 and 3 §§: 25 § first paragraph 2 of 1994:1564 | No — printed PDF missing |
| 3 | RSFS 2000:12 4 §: 2–6 §§ of 1994:1564 | No — printed PDF missing |
| 4 | RSFS 2000:12 4 §: 1 § second paragraph of 1994:1563 | No — printed PDF missing |
| 5 | RSFS 2002:20 1 and 3 §§: 26 § first paragraph 2 of 1994:1563 | No — printed PDF missing |
| 6 | RSFS 2002:20 1 and 3 §§: 25 § first paragraph 2 of 1994:1564 | No — printed PDF missing |
| 7 | RSFS 2002:20 4 §: 2–6 §§ of 1994:1564 | No — printed PDF missing |
| 8 | RSFS 2002:20 4 §: 1 § second paragraph of 1994:1563 | No — printed PDF missing |
| 10 | RSFS 2003:16 1 §: 14 kap. 10 § of 2001:1227 | No — printed PDF missing; 2026:16 open |

17 and 18 have actual official printed-issue text layers (incoming `pdfs.csv`, SKVFS 2009:10 and 2007:29 respectively). The printed wording is clear, with the issue numbers and provisions intact. This satisfies the text-layer print check, not a visual PDF inspection; no original PDFs are retained here.

## Opus/coordinator attention

All 19 IDs require review under decision 17 (all drops, all medium/low and redirect questions):

- 1–8 and 10: nine low-confidence drops for print evidence; decide whether to seek print originals or obtain an explicit policy change, not an implicit relaxation. 10 also has the 2026:16 concern.
- 9, 16, 19: three high-confidence historical ingress exclusions.
- 11–15: five high-confidence superseded exclusions; do not publish.
- 17: one medium-confidence legacy keep; verify point 22 and the actual 3 kap. range.
- 18: one low-confidence drop pending 2026:16 repeal/effective-date provisions; if cleared, medium-confidence legacy.
- **Separate scan coverage issue (outside the 19-row manifest):** both SKVFS 2006:21's base and SKVFS 2007:29 print layer also contain § 2, `En kontrolluppgift enligt 8-10 kap. lagen (2001:1227) ...` (ISIN number). This is a separate substantive occurrence absent from the 19 candidates; do not silently include it in the § 1 row. Revisit in a scanner follow-up after resolving 2026:16. Likewise the § 3 citation in 2004:31 is to a range under 2 kap. 3–4 §§; the entire regulation is superseded regardless.

No data/docs/site or committed files changed.
