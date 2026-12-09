# Law-in-Lean landscape, 10 Dec 2026

Sources: GitHub (`gh`), the READMEs themselves, and the third-party tracker [lszoszk/lean-law-map](https://github.com/lszoszk/lean-law-map) (85 entries, 27 countries, updated 9 Dec) plus the [Legalese list](https://github.com/legalese/legal-formalization-resources). Figures are the projects' own claims unless marked. "Layer": S = structure/references, R = executable rules, C = case law or reasoning.

## Corrections to earlier assumptions

- Austria's own page (9 Dec) says 3,723 provisions, 557 laws, 11,015 theorems, 97 findings, Apache-2.0. The page does not mention Claude; "made with Claude" comes from Schilly's X post as quoted by lean-law-map (not re-verified).
- Gustav's Swedish repo already goes past references: 2,296 definitions, temporal validity of all 11,437 acts, a Semesterlagen rules pilot (13 theorems), an Inkomstskattelagen cliff proof, and a legal-basis audit of förordningar. Open PR #13 adds 15 more statutes (about 90 theorems), so content formalization of Swedish law has started.
- "Catala at DGFiP" is not supported. DGFiP's route is Mlang, a compiler for its own M language (Merigoux, Monat, Protzenko, CC 2021). A 2024 Northwestern article says DGFiP is "involved" in a Catala rewrite, hoped to be official in 5-6 years. Nothing shows it in production.
- Italy's 1,658 errors are real but split: 1,054 "certain", 604 "probable". The authors estimate about 17,400 faulty commi (CI 9,000-32,900).

## Projects (selection; about 70 repos exist, all but a few created 5-9 Dec)

| Country | Author | Date | Layer | Size | Errors found | Licence | Link |
|---|---|---|---|---|---|---|---|
| US federal+state | Lexifina | global-law 28 Oct; lean-us-law 5 Dec | S, typed rules, tax models (202 countries) | 3.2M provisions, 1.2M refs | 26,199 proved; 1,516 "logic" (per Bommarito, 1,514 are reading-tagged, none proved); several hundred withdrawn | CC0 | [repo](https://github.com/lexifina/lean-us-law) |
| US tax | Lexifina | 14 Nov (HN, 152 pts) | S + R | Title 26 | 138 drafting faults | CC0 | [blog](https://lexifina.com/blog/formalizing-the-us-tax-code) |
| Austria | H. Schilly | 3 Dec | R + C (case law) | 3,723 provisions, 11,015 theorems | 97 "Befunde" (model tensions, not confirmed law errors) | Apache-2.0 | [repo](https://github.com/haraldschilly/austrian-law-lean) |
| Italy | dg996 / DVNS | 8 Dec | S | 245k acts, 96.9% of corpus | 1,658 (1,054 certain) | MIT + CC BY | [repo](https://github.com/dg996/dvns-law) |
| Canada federal | richardsondx | 8 Dec | S + 63-rule pilot | 11,748 instruments, 187k refs | 5,763 proved | MIT | [repo](https://github.com/richardsondx/lean-canadian-law) |
| Ontario / BC | richardsondx | 9 Dec | S | 136k sections | 25,876, mostly extraction artefacts (own admission) | other | [repo](https://github.com/richardsondx/lean-ontario-law) |
| Quebec | andrewkoumoudjian | 8 Dec | S + typed quantities | 210k articles | 645 proved + 519 read; 59 boundary faults | none | [repo](https://github.com/andrewkoumoudjian/lean-qc-law) |
| Germany | 0hEve | 9 Dec | S | 6,153 instruments | 4,828 proved; 64-87% real in sample | MIT | [repo](https://github.com/0hEve/lean-german-law) |
| Switzerland | swissspidy | 8 Dec | S, 3 languages | 2,128 acts | 658 proved | Apache-2.0 | [repo](https://github.com/swissspidy/lean-ch-law) |
| Norway | olebird | 8 Dec | S | 5,933 documents | 5,453 proved | CC0 | [repo](https://github.com/olebird/lean-norway-law) |
| Denmark | UALNT | 9 Dec | S + Grundloven/tax rules | 10,279 instruments, 372k refs | n/s | n/s | [repo](https://github.com/UALNT/lean-danish-law) |
| **Sweden** | **GustavFredrikson** | **8 Dec** | **S + definitions + time + 2 rule pilots** | **11,437 acts, 85,002 refs** | **919 proved (300 in live law; about half need fixing in a 50-sample)** | **CC0** | [repo](https://github.com/GustavFredrikson/lean-swedish-law) |
| Japan (x4) | eightman999 and others | 8-9 Dec | S; tax rules (Unjuno, 14 Nov) | 1.2M refs | 63,524 candidates, 231 confirmed | MIT / Apache | [repo](https://github.com/eightman999/jp-law-lean) |
| Poland | M. Sobczak | 8 Dec | S | 1,176 acts | 585 dead refs | none | [repo](https://github.com/michalasobczak/nomystria-polskie-prawo-lean) |
| Hungary | tomzorz | 9 Dec | S | 5,470 Acts | 103,794, largely artefacts | CC0 | [repo](https://github.com/tomzorz/lean-hu-law) |
| Czech | darwin | 9 Dec | R (income tax 586/1992) | n/s | n/s | MIT | [repo](https://github.com/darwin/lean-czech-law) (not read) |
| Wales | PrinceOfWales-1 | 9 Dec | S, EN/CY | 100 instruments | 11 + 10 EN/CY contradictions | MIT | [repo](https://github.com/PrinceOfWales-1/welsh-law-lean) |
| Brazil (x4), Mexico, India (x3), China (x4), Korea (x3), Australia, Turkey, Spain, France, Georgia, Russia, Chile and others | various | Nov-Dec | S or R, mixed | 14k files (Australia) up to 184 MB (India) | up to 21,766 (India) | mixed, several none | see lean-law-map |
| India | Pramaana Labs | Dec | R | n/s | income tax proved non-monotonic, fix proved monotonic | n/s | no repo found |
| Non-Lean, for scale | Catala (Inria), OpenFisca, RegelSpraak, Blawx | 2018-2021 on | R | see Prior art | see Prior art | Apache / AGPL | [Catala](https://github.com/CatalaLang/catala) |

No government response to any of this found in web search (searched US, Canada, Wales, generally). No mainstream-press coverage found either, only aggregators, HN (14 Nov: objections that "loopholes are bugs" is political, and "what does Lean add over Catala?") and X.

## Is Swedish law content formalized anywhere?

- **Gustav (above):** the only Lean work. Content is thin: Semesterlagen (5 paragraphs), an Inkomstskattelagen 63/65/67 kap. cliff proof, and an unmerged PR #13 for 15 statutes (LAS, arbetstidslagen, ABL, brottsbalken, föräldrapenning, MSL...), mostly numeric thresholds. Stated as AI-assisted in the PR attribution; no lawyer review stated.
- **Lexifina** [sweden-law](https://github.com/lexifina/sweden-law) (28 Oct) is the text source: 5,303 SFS acts in force as git history. Its README says it does not cover myndighetsföreskrifter, EU law or case law. A separate [sweden-law-caselaw](https://github.com/lexifina/sweden-law-caselaw) (7 Dec) holds court decisions as text. No Swedish Lean rules from Lexifina, though lean-tax-models claims 202 countries (Sweden not checked).
- **Myndighetsföreskrifter:** no Lean coverage by anyone except this repo. Text-only corpora exist: [jacksonmafra-umain/lagar](https://github.com/jacksonmafra-umain/lagar) (80 agency series, about 5,500 texts), lagen.nu (about 1,700), Boverket's regulation API.
- **Catala-style:** none for Sweden found.

## Prior art

- **Catala** (Inria/Microsoft, 2021): found a bug in an official implementation of French family benefits (secondary summary; the arXiv abstract says only "a bug in an official implementation"). CNAF/Inria partnership claim is from one unverified arXiv paper.
- **OpenFisca** (France, 2011): production simulators (Mes Aides / mesdroitssociaux.gouv.fr), also NZ Aotearoa. Real adoption, but a policy-simulation tool.
- **Netherlands, RegelSpraak**: Belastingdienst moved 2,300+ rules from Excel into a controlled language; operational. Strongest government adoption evidence; no published error-rate evaluation.
- **Sweden:**
  - Skatteverket "Rättsliga regler" API in production since Feb 2023: JSON rule files (json-rules-engine), built by lawyers in a no-code "RaC-editor"; four legal areas published (e.g. reseräkning, representation); explicitly Skatteverket's interpretation, voluntary, aimed at ERP vendors ([Jan 2025 slides](https://www.beinformed.com/wp-content/uploads/2025/02/Rule-as-Code.pdf); [API spec](https://www7.skatteverket.se/portal-wapi/open/apier-och-oppna-data/utvecklarportalen/v1/getFile/tjanstebeskrivning-api-rattsliga-regler/pdf/1.6.0/tjanstebeskrivning-api-rattsliga-regler.pdf)).
  - Pensionsmyndigheten and Bolagsverket coded rules directly, with decision trees documented afterwards ([eSam ES2023-09](https://www.esamverka.se/download/18.43a3add4188b9f2345a2fe2b/1687332593062/ES2023-09%20Promemoria%20Digitaliserbar%20lagstiftning.pdf)). Digg publishes a scale for "automationsvänliga regelverk". Regelförbättringsagendan 2026 (NNR) proposes enabling rules as code.
  - Försäkringskassan: no rules-as-code effort found (unverified either way).
- **Blawx, LegalRuleML, DMN:** academic or niche; no government production use found (not researched in depth, unverified).

## Where does content formalization produce value?

- **Proven value:** differential testing of a formal model against an official implementation (Catala/OpenFisca bug; Lexifina vs PolicyEngine/Tax-Calculator; Austria's rounding case where one more cent yields 99 cents less net; Pramaana's non-monotonic tax). Also maintainability when an agency adopts rules as data (Dutch, Skatteverket).
- **Volume without proven value:** reference audits. Sobczak says plain Python found the same 585 broken links; Lexifina withdrew hundreds of findings; Japan 63,524 candidates vs 231 confirmed; Hungary/Ontario mostly artefacts; Gustav's own sample says about half of live faults need fixing. No accepted correction by any legislature found.
- **Bottleneck is encoding faithfulness**, not proof: in Bommarito's Title 3 benchmark compiled rules matched the key 68% vs 93% for a direct LLM reading (via lean-law-map). Austria's page itself says a proof holds only within the model.

## Conclusions

- **Do not race on SFS volume.** Structure, references, definitions and time are done by Gustav (CC0, kernel reusable), and he has an open PR for 15 more statutes.
- **Myndighetsföreskrifter is the unowned layer.** Nobody else has Lean coverage; Lexifina and Gustav both exclude it. Natural extension: check each föreskrift's stated bemyndigande against the SFS delegation.
- **Content formalization is worth doing only as differential testing**: one narrow, cliff-prone rule family compared against the authority's published calculator or Skatteverket's rule files.
- **Own the trust layer.** A small number of lawyer-checked findings, kept strictly apart from unproved candidates and disclosed responsibly (Legalese guide), would stand apart from the ~70 copies.
- **Unverified:** Catala/CNAF status, Försäkringskassan rules-as-code, Lexifina's Swedish tax model, whether Gustav's PR #13 merges.
