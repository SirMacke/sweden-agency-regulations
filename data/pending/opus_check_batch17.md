# Opus check, batch 17 (SJVFS), 2026-12-10

Input: data/pending/verdicts_batch17.csv (Codex). Output: data/pending/final_verdicts_batch17.csv
(adds column `opus`). Result: 16 live, 45 legacy, 1 typo kept; 23 dropped.

- **Nine reclassifications legacy -> live rejected** (P2-SJVFS-50, 51, 52, 53, 54, 66, 67, 68, 118).
  Each regulation supplements EC market regulations that were themselves repealed: 1994:206 and
  1994:229 (1254/1999, 1255/1999, 1234/2007), 1994:219 (2771/75, 2777/75, 1234/2007), 1995:10
  (804/68, 1255/1999), 1995:51 (bananas, 404/93), 1997:34 and 1997:36 (2200/96), 1998:88
  (1234/2007, 1216/2009), 2010:70 (1234/2007). The activity continues under Regulation 1308/2013,
  but these texts belong to the old regime, so legacy stands.
- **P2-SJVFS-56 drop overridden, kept live.** The original SFS 2022:795 (printed PDF,
  svenskforfattningssamling.se/sites/default/files/sfs/2022-06/SFS2022-795.pdf) has transitional
  points 1 (in force 1 July 2022) and 2 (repeals 2006:817) only. No redirect.
- **P2-SJVFS-121 confirmed.** The original SFS 2019:66 (SFS2019-66.pdf, 2019-02) has points 1 (in
  force 1 April 2019) and 2 (repeals 1988:539) only. No redirect.
- **20 low-confidence drops accepted** (repealer texts 2001:756, 2016:606, 2010:1026, 2007:1239,
  2006:807 not available; all would be legacy). They stay withheld until the repealer is read.
- **4 historical drops accepted** (P2-SJVFS-89, 102, 103, 105): anti-double-funding rules that
  name the old ordinance on purpose to identify earlier commitments.
- **65, 124, 125, 131 accepted as Codex kept them.** 65: 1976:484 was replaced by an ordinance
  (1998:1252), so 3 § 1998:811 does not reach it. 125: SJVFS 2016:23 18 § says present tense that
  1987:1179 has support rules; 2024:439 only kept amount-setting until 1 March 2025.
- **TYPO-SJVFS 2022:33 kept.** 6 § prints "förordningen (2022:1822) om EU:s gemensamma
  jordbrukspolitik"; the title is that of 2022:1826; 2022:1822 is not a base act in laws.csv.
