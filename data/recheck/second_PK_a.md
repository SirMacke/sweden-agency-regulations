# Second reader a, slice PK

Read 25 December 2026. 35 published municipal findings, all judged. None left over, no job left running.

| Verdict | Rows |
|---|---|
| right | 22 |
| fix | 8 |
| doubt | 5 |
| wrong | 0 |

## Rows that are not `right`

**Misprint, not repealed law**

- K-2480-1 Umeå, fix: "2 kap. 41 §" never existed. The same sentence cites 3 kap. 41 §. Move to the misprint list.

**The quote does not stand as printed; the reference itself is outdated**

- K-0563-1 Valdemarsvik, fix: the print reads "enligt 2 lagen (1990:1183)", with no § sign.
- K-1466-2 Herrljunga, fix: the quote mixes four table columns. Column 1 reads "I enlighet med definitionen av förpackning i
  förordningen (2018:1462) om producentansvar för förpackningar."
- K-0139-3 and K-0139-4 Upplands-Bro, fix: "Fel! Okänt växelargument." is a page footer, not part of 8 §.

**The same reference published more than once**

- K-2584-3 and K-2584-4 Kiruna, fix: same words in the same 1 § as K-2584-1. Merge.
- K-1382-3 Falkenberg, fix: same words in the same 1 § as K-1382-2. Merge.

**Doubt**

- K-1862-1 Degerfors: "13 § förordningen om producentansvar för elutrustning" has no SFS number. 2022:1276 has the same title and
  was in force when the text took effect. The definition was in 13 § of 2014:1075 and is in 16 § of 2022:1276.
- K-1498-1, K-1498-2 and K-1498-3 Tidaholm: 2 § says that terms follow "de vid var tid gällande definitioner".
- K-2506-1 Arjeplog: the commencement clause reads "den xxxx-xx-xx" and the print shows no adoption decision.

## Open legal questions

1. **Tidaholm 2 §.** Does "vid var tid gällande definitioner" make the old references in bilaga 1 and 2 point to the current
   ordinances? The clause covers terms, not references, and bilaga 1 says "de betydelser som anges här". All three ordinances were
   already repealed at the revision of 16 December 2024.
2. **Enabling clauses.** 20 of the 22 `right` rows (all but Båstad) and the three duplicates name the power the council used
   ("Med stöd av ..."). Most were correct on the day of the decision. I judged them as outdated today, as the municipal brief does.
   The page should not say that the decision was wrong when made. Kalmar and Uppvidinge decided after 1 October 2025, when
   3 kap. 1 e § was already gone.
3. **2025:820 point 3** keeps the old 3 kap. for "ärenden som har inletts före ikraftträdandet". It could be argued that a council's
   rule-making matter opened before 1 October 2025 is such a matter. That concerns the validity of the decision, not whether the
   section exists today.

## Gaps

- **Trosa (K-0488-3):** robots.txt closes `/app/uploads/`, so I read only the saved text layer, not the PDF.
- **Vaggeryd (K-0665-1):** the print has no date. The joint body's page says each council adopted it. I did not see the decision.
- **Current text:** for most rows I relied on the municipality's page saved on 10–11 December 2026. I opened four sources again
  on 25 December: Falkenberg, Tidaholm and Arjeplog (same sha256) and Herrljunga's list. I also opened the joint page for Hylte and Vaggeryd.
- **Repealing acts:** 2006:813, 2012:232, 2020:614, 2025:15 and 2025:820 were read in official print. 2006:804, 2022:1274, 2022:1276,
  2023:132, 2023:133 and 1998:814 were read in the consolidated text, including all transitional provisions.
- Several quotes start or stop in the middle of a word (for example Olofström "vfall", Kiruna "ande bestämmelser"). The words are
  printed, so I marked `quote_ok` = yes.
