# Water-protection decisions, reader a

All 57 documents in `second_W.csv` are read, every page except maps. One row per document in `second_W_a.csv`.

| Verdict | Rows |
|---|---|
| right | 0 |
| misprint | 0 |
| doubt | 2 |
| none | 55 (33 high, 22 medium confidence) |

## Doubts

Both cite förordningen (1961:568) om brandfarliga varor in a protection rule. It was repealed on 1 July 1989 by
1988:1145, whose p. 3 redirects only references in "en annan förordning", so not references in a court judgment or a
county decision. The reference is outdated in both; the doubt is about the decision itself.

- **2004221 Nyhammar Stakheden** (AD 80-1966, zon II p. 1, page 2). 20 FS 2020:5 Nyhammar vattenskyddsområde
  (24 April 2020, NVR 2053241) covers the Nyhammar supply and may have replaced the judgment. It does not say so, and
  the register shows both as "Gällande". The county administrative board would know.
- **2004225 Sunnansjö** (AD 81-1966, zon II p. 1, page 2). No newer decision found. The extract recites the
  municipality's proposal, and the operative part of the judgment is not in the file, so it is not shown that the
  court adopted this wording.

## The 22 `none` rows with medium confidence (Norrbotten 1973-1982)

They all use one template: vattenlagen (1918:523) 2 kap. 64 §, 2 kap. 68 § and 13 kap. 14 §, and supervision "enligt
bestämmelserna i 2 § hälsovårdsstadgan" (1958:663). If a reader calls the last one a finding, this is the chain:

- Vattenlagen: 3 § lagen (1983:292) redirects "lag eller annan författning" to the 1983 act; 3 § lagen (1998:811)
  carries the reference on to miljöbalken.
- Hälsovårdsstadgan was repealed on 1 July 1983 by hälsoskyddslagen (1982:1080). Its p. 4: "Förekommer i lag eller
  annan författning hänvisning till en föreskrift som har ersatts genom en föreskrift i denna lag tillämpas i stället
  den nya föreskriften." Miljöbalken replaced hälsoskyddslagen, so 3 § 1998:811 carries the reference on.
- Source for p. 4: prop. 1981/82:219, and the committee report SoU 1982/83:6 (p. 21), which proposes that riksdagen
  adopt it. Both are in `work/dec25/sfs-cache/`. The printed SFS 1982:1080 was not seen; that is why these rows are medium.
- Both steps assume that a county kungörelse or decision counts as "annan författning".

## Notes

- 2004220 Horndal names the 1961 ordinance only in the court's reasoning (page 4), not in a rule: `none`.
- 2043695 Långshyttan: the saved file has no series number and prints "den XX 2012".
- 2012850 and 2012921 are the same kungörelse (25 FS 1982:57); 2012922 is the decision behind it for Ljusträsk.
  25FS 2023:16 repeals the parts of 25 FS 1982:57 and 1982:58 covered by dnr 11.184-1516-82 and 11.184-1529-82. Ljusträsk has
  dnr 11.184-1533-82 and is not named there.
- 2064001 and 2064002 (Boden, 1984) hold only the rules, not the decision with its legal basis.
- References to Kommerskollegium, Statens industriverk (series B 1/1970, SIND-FS 1981:2 and 1981:3), NFS and KIFS are
  agency rules, not SFS, and were not judged.
- Outside the input, not judged: 20 FS 2020:5 Nyhammar defines farligt avfall by "3 § Avfallsförordning (2011:927)".

## Not checked

- For `none` rows I did not check whether the decision is still in force (`current_checked` = no).
- `law_opened` is `no` on `none` rows, also where the chain above was read for the group as a whole.
- For the 2023 decisions (2058763, 2058764) "in force" means present in the local SFS copy of 16 November 2026.
