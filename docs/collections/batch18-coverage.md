# Phase 2 batch 18 — coverage, 2026-12-10

| Collection | Register scope (bases) | Scanned | Citations | Candidates | First-pass confirmed | Published findings | Typos | Print yes/no/unclear |
|---|---:|---:|---:|---:|---:|---|---:|---|
| SKVFS (incl. RSFS) | 318 | 13 | 63 | 19 | 11 (0 live, 11 legacy) | Pending review | 0 | 11/0/0 |

## Scope and completeness

Offline first pass from the browser delivery (`incoming/SKVFS/`, commit 1593dd5). The [1 January 2026 register](https://www4.skatteverket.se/download/18.6f00682e19bc649f228eec0/1769777398215/F%C3%B6rteckning%20enligt%2018%20c%20%C2%A7%202026%20f%C3%B6reskrifter.pdf) lists 318 bases and 413 total issues, including amendments. It is a snapshot, not evidence that all the listed regulations remain in force in December. The supplied [publication listing](https://www4.skatteverket.se/rattsligvagledning/115.html?year=Alla) records 18 issues published in 2026, including SKVFS 2026:4, the repeal of SKVFS 2004:31. The latter base was scanned as delivered but its five candidate rows are superseded.

- 25 of 413 register items fetched (21 HTML issued texts and 4 printed PDF text layers); WAF access rejection at the 26th detail page (SKVFS 2007:8) stopped the browser delivery; 388 items not fetched. No further web fetching attempted.
- Only the 13 bases in the incoming `docs.csv` (4.1% of 318) were scanned; they account for 18 issue records (16 HTML, 2 PDF text layers). 305 bases outside the delivered scope were not screened. Seven fetched issues belong to incomplete amendment chains (including printed SKVFS 2005:16 and 2006:30); they were not used.
- The supplied files already append amendments in order, validated against `fetch-status.csv` by the offline reader. Four bases have listed amendments: RSFS 2002:32 (2003:25, 2003:31), SKVFS 2004:36 (2005:29), 2006:19 (2009:10), 2006:21 (2007:29). RSFS 2003:25 is a web archive pointer, not substantive text; the later RSFS 2003:31 replaces both 1 and 2 §§, the same provisions the register says 2003:25 amended. This gap is disclosed, not treated as an independently read amendment. Vehicle price data attachments were not fetched; the delivered text of the rules was screened, not the external price datasets.
- The register plus 2026 publication titles is the amendment-history limit. No independent certification of regulation validity or all changes after the January register is claimed.

## Verification and review

All 19 candidates reviewed: 11 confirmed (all legacy), 5 superseded (SKVFS 2004:31 expressly repealed through SKVFS 2026:4), 3 historical (bemyndigande in amendment ingresses), no typos, no redirected references. Local SFS status and transitional provisions were checked for the cited acts; no general reference substitution rule covering agency regulations was identified in the relevant successor rules. The eight tobacco/alcohol rows relate to the old simplified accompanying-document scheme ending in 2023; three tax declaration/control-information rows relate to the 2001 law superseded in 2012, with transitional application to 2013 and earlier tax assessments. For SKVFS 2006:19 the scanner captured the last range without its chapter; the confirmed defect is the reference to the repealed act as a whole.

All 11 wording checks match the supplied issued texts. Two use printed PDF text layers (SKVFS 2009:10 and 2007:29); nine use HTML issued text with no printed PDF linked and are explicitly flagged as lower confidence. No visual inspection of PDFs or independent official live retrieval. Evidence for the second review: `data/pending/evidence_batch18.md`. No findings published at this stage.
