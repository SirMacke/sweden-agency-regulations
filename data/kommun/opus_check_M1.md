# Opus check, municipal batch M1, 2026-12-10

Input: data/kommun/verdicts_M1.csv (Codex, 79 keys). All verdicts accepted; final_verdicts_M1.csv equals it.
Result: 48 confirmed live and 7 typos kept; 18 held; 5 historical; 1 misread.

- **Botkyrka (1, 2, 4, 79) held:** the linked PDF prints a highlighted "xxxx-xx-xx" commencement date and no
  adoption date; the adopted version is needed.
- **Nine items held on 3 § 1998:811 and 2026:507** (Danderyd, Ekerö, Nacka, Norrtälje, Södertälje, Värmdö ×2,
  Österåker, Vaxholm), as in opus_check_M0.md.
- **Sigtuna and Sundbyberg (43, 52–55) held:** the PDFs come from the municipal waste utility's listing; the chain
  from the municipality's own page is not verified. The M2 run retries these municipalities' own pages.
- **2000:208 items (3, 13, 17, 32, 41) historical:** 2021:750 point 2 keeps the old ordinance for bulbs made
  before 2023 (as M0-11).

**Update (chain check, data/kommun/chains.csv):** Sundbyberg's chain is verified; 52, 54, 55 (live) and 53 (typo)
released. Sigtuna (43) not found; stays held.
