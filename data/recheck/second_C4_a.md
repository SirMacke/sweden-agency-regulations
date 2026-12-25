# Second reader: slice C4, reader a

Read 25 December 2026. 57 rows, all judged: **50 right, 5 fix, 2 doubt, 0 wrong**.

Every PDF was opened and matches the sha256 in the slice (40 files; 5 were fetched again from lansstyrelsen.se).
Every file is the regulation as printed in the county series, not a draft. The six files for 18FS 1982:21 are
annexes only, without the decision page.

## Rows that are not `right`

| Row | Verdict | Why |
|---|---|---|
| G4-025, G4-027 | doubt | "Deponering" and "Deponi" cite 5 § avfallsförordningen (2011:927). The definitions moved to miljöbalken 15 kap., so 3 § 1998:811 may redirect them (D5). |
| G4-039 | fix | The act named is 1975:69 (om explosiva och brandfarliga varor), not 1988:868 (om brandfarliga och explosiva varor). |
| G4-077, G4-078, G4-079 | fix | Misprint list: 2013:215 should be 2013:251, miljöprövningsförordningen, in force. |
| G4-080 | fix | Misprint list: 1986:1276 should be 1998:1276, trafikförordningen, in force. |

## Acts named without an SFS number

- **G4-039**: only 1975:69 fits by title and date (10 August 1988). The title is close to that of the act in force,
  2010:1011, so confidence is medium.
- **G4-040**: only 1961:568 fits. The title differs from 2010:1075, and 15-17 §§ concern supervision.
- **G4-045**: only 1989:364 fits. The text was adopted on 30 January 1998 and no act in force has the name.

## Clauses that settled the law

- **1961:568**: 1988:1145 p. 3 covers only references "i en annan förordning". County regulations are not covered.
- **1975:69**: 1988:868 p. 2 covers "lag eller annan författning" but points to 1988:868, repealed in 2010 by
  2010:1011, which has no such clause.
- **1972:595 and 1972:594** (G4-041, G4-042): repealed by 2002:574, no clause. But **2002:925 p. 2** covers "en lag eller
  någon annan författning" and points to 2002:925. That ordinance ended on 29 April 2009, and 2009:211 has no such
  clause. Same pattern as 1988:868. This clause is not in `law.md`.
- **1982:821, 1996:971, 2011:927, 1989:364, 2006:1010, 2004:519**: the repealing acts have no reference clause.
- **1996:971**: "farligt avfall" is still defined in an ordinance (2020:614 1 kap. 2 §), so D5 does not arise.

## Open legal questions

1. **D5** for G4-025 and G4-027. The definitions moved to miljöbalken on 1 August 2020, not in 2026.
2. Does a redirect into an act that was later repealed leave the old reference outdated? I assumed yes, as `law.md` does
   for 1988:868. G4-039, G4-041 and G4-042 depend on it.

## Current status

- All water protection areas are "Gällande" in Naturvårdsregistret (lists saved 25 December).
- NVR's date differs from the print for two areas, but it links the same document: Grönbotorp (1987-07-28, print
  28 July 1978) and Frösshammarsön (1982-02-28, print 29 September 1982).
- **Partly checked:** the two golf-cart regulations, 19FS 2015:2 and 18FS 2014:3. No later rule stands in the county
  lists (Västmanland saved 25 December, Örebro in October). Neither county marks which regulations are in force.

## Gaps

- 2013:215 and 1986:1276 are not in Riksdagen's database of acts (404). I did not find out what those numbers are.
- SFS 2020:601 itself was not opened. The move of the definitions rests on prop. 2025/26:108, which cites
  prop. 2019/20:156 p. 93.
- A search of all saved 18FS and 19FS texts for later repeals of these regulations did not run: the machine queue was
  full. Current status therefore rests on NVR and the county lists.
