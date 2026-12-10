# Phase 2 batch 12 — coverage, 2026-12-10

| Collection | In force (scope) | Scanned | Citations | Candidates | Confirmed | Typos | Print yes/no/unclear |
|---|---:|---:|---:|---:|---:|---:|---|
| KKVFS | 3 | 3 | 26 | 0 | 0 | 0 | 0/0/0 |
| PTSFS | 31 | 31 | 225 | 1 | 0 | 1 | 1/0/0 |

## KKVFS

[Agency list](https://www.konkurrensverket.se/om-oss/forfattningssamling/), Gällande föreskrifter: three bases, one amendment (KKVFS 2020:3); separate allmänna råd excluded. Two base-only and one base+amendments; all four printed PDFs fetched by Max's Chrome and text-extracted, no image-only texts. No candidates or browser gaps.

## PTSFS

[Agency subject listing](https://pts.se/regelbibliotek/gallande-foreskrifter-och-allmanna-rad/) reconciled by browser fetcher against the official [18 c register as of 1 March 2026](https://pts.se/contentassets/73ce7a13c01845339f005d12fc9a1914/regelforteckning-enligt-18-c--2026.pdf) and detail-page amendments. PTSFS 2022:11 excluded (repealed by 2025:4 per register); pure repeals and allmänna råd only excluded. 25 base-only, four base+amendments, two consolidated with latest printed amendments retained separately (37 PDFs total). PTSFS 2026:5 effective 2026-10-15; PTSFS 2026:7/8 effective 2026-12-01. No text-extraction failures. The typo in PTSFS 2026:1 allmänt råd till 9 kap. 1 § is present in the printed text layer (2002:482 instead of 2022:482).

**Browser queue (printed wording unclear, not candidate print-check rows):**
- PTSFS 2020:4: obtain original printed base; §§ 1, 2, 4, 5 (including associated general advice) and ingress were read only in the [agency consolidation](https://pts.se/contentassets/c4a3a26862f44df7a0321b632fa656b7/konsoliderad-version-2020-4.pdf). § 3 reworded in [printed PTSFS 2026:7](https://pts.se/contentassets/c4a3a26862f44df7a0321b632fa656b7/ptsfs2026-7.pdf), which was retained.
- PTSFS 2021:1: obtain original printed base; §§ 1–3 and ingress were read only in the [agency consolidation](https://pts.se/contentassets/c6f5f758c35f40be9f33729ef90422f2/konsoliderad-version-2021-1.pdf). § 4 reworded in [printed PTSFS 2026:8](https://pts.se/contentassets/c6f5f758c35f40be9f33729ef90422f2/ptsfs2026-8.pdf), which was retained.
- Neither consolidation yields a non-ok citation. Both incorporate the amendments in force; the unchanged provisions' printed wording is unverified. No fictitious finding or typo IDs were generated for this gap. The print counts in the table concern only candidates classified confirmed/typo.

## Outputs

Offline import via `tools/fetch_kkvfs.py`, `tools/fetch_ptsfs.py`; copied `docs.csv`, `pdfs.csv` (URL/hash provenance) and `txt/` from `incoming/` to `work/`; scanned using the unchanged scanner/candidates of 50258ed. Verification files in `data/verified/{KKVFS,PTSFS}.csv`, print checks in `work/_batch12/print_check.csv`, evidence in `work/_review/batch12/evidence.md`. No agency requests from this server; no shared findings/checked/publication files edited; no Lean builds.
