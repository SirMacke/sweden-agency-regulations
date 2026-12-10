# Municipal publication chains, M1–M3 — 2026-12-10

**Internal evidence only. No changes to candidate, verified, verdict or print-check files.** Scope: the 16 municipalities whose waste-regulation publication chains were held or unresolved in the M1–M3 reviews/collection notes. One row per municipality in [`data/kommun/chains.csv`](../../data/kommun/chains.csv); existing batch PDF URL and known SHA-256 retained (including the shared Kalmar PDF in the seven KSO rows). The `operator_pdf_url` field is the original audited URL even where that source is another municipality or, for Eksjö, the municipality itself.

## Method

- Re-read M1–M3 manifests, PDFs and collection/review notes; checked previously cached official statutory collections and operator listings, and located targeted municipal waste pages and KF decision material through public search-index discovery. Inspected actual retrieved HTML anchors and embedded file-list entries; retrieved targeted linked PDFs where necessary. No search snippet alone was used to infer a link destination. For the image-only Sävsjö protocol, the downloaded PDF and the indexed extraction of its printed page 37 identify the decision.
- HTTP requests supplied `Mozilla/5.0 (compatible; research-crawler/0.1)`; checked robots.txt before new fetches, spaced requests at least 1.1 seconds apart per host, no identity/contact information sent, no contact with municipalities or operators. The Aneby Safe Links target was read from the municipal HTML, not fetched via the tracking wrapper. Raw checked pages and retrieved PDFs are under `work/kommun/<slug>/chain/` (files named by URL SHA-256, per-municipality request logs where new requests were made); same-day cache reuse avoided repeat retrievals. KSO's new canonical listing was discovered via a link on its already retrieved current public site, not by retrying the legacy www host whose robots.txt returned 301 in M3.
- **verified** means a municipal current regulation link reaches the exact batch PDF (directly or via listing), names the same adoption as the audited PDF, or the municipality's listed main text matches the audited text in full. A different PDF hash is explicitly noted; title/date evidence is not a byte-for-byte comparison. **not-found** means the required link or same-version evidence was not established; this is not evidence of repeal. **blocked** would mean access blocked by robots or server challenge; no new requests encountered that. The legacy KSO robots redirect from the prior batch remains untraversed and Oskarshamn's indexed protocol returned 404.

## Results

| Batch | Verified | Not found | Blocked |
|---|---:|---:|---:|
| M1 | 1 | 1 | 0 |
| M2 | 3 | 0 | 0 |
| M3 | 5 | 6 | 0 |
| **Total** | **9** | **7** | **0** |

- **Sundbyberg — verified.** Municipal consultation expressly identifies its linked 2024 PDF as current; cover matches SAVAB's adoption and commencement. A 2026 revision is still a proposal.
- **Sigtuna — not-found.** Municipal pages link SIVAB services, not its regulation listing; no own-site evidence of the exact 2024 adoption found.
- **Eskilstuna — verified.** Municipal PDF has identical title, decision date/section, case number, commencement and validity as EEM's PDF; different file hashes.
- **Aneby — verified.** Municipal waste page links the Amaq regulations listing, which lists the exact PDF.
- **Habo (0643) — verified.** Municipal waste page directly links the June regulations listing, which lists the exact PDF.
- **Gislaved — not-found.** The municipal current 2018-04-26 PDF is explicitly for Gislaved, whereas SÅM's text names all four GGVV municipalities. Re-audit the municipality's own PDF rather than promoting the held operator-source keys as-is.
- **Vaggeryd — verified.** Municipal embedded document listing links an eight-page GGVV PDF whose full extracted text is identical to the eight-page SÅM main regulation after whitespace normalization (21,006 characters). Adoption date not printed separately; file hashes differ. Both held keys are in the main regulation, not annexes.
- **Sävsjö — verified.** KF 2025-09-15 §167 adopted the final 2026 KSO regulation; title, adoption and commencement match the audited cover.
- **Vetlanda — verified.** KF 2025-09-17 §106 adopted the same KSO regulation; adoption and title match the cover.
- **Eksjö — verified.** Municipal collection names adoption 2026-02-19. The operator link has a 2023 path but actually serves the regulation effective 2026-03-01, matching the audited municipality PDF title and commencement. Do not infer vintage from its URL.
- **Uppvidinge — verified.** KF 2025-10-30 §137 adopted the same KSO regulation, matching the cover.
- **Älmhult — not-found.** KF 2026-05-25 §63 adopted SSAM proposal 2025-10-24 §54 with commencement 2026-06-01. The audited SSAM PDF instead prints 26-01-01. Obtain the adopted attachment; do not resolve the discrepancy by assumption.
- **Torsås — not-found.** KF agenda (2025-12-15) names KSO 2026 but is not the adoption decision; municipal service links do not identify the current regulation.
- **Mörbylånga — not-found.** Municipal listing links the 2025 tariff, not the 2026 regulation; no independent confirmation of the KF decision retrieved.
- **Nybro — not-found.** Municipal waste page links services; Troman portal did not expose the historic decision in retrieved HTML.
- **Oskarshamn — not-found.** Statutory collection links legacy KSO regulation page; old URL chain not established, indexed 2025-10-20 protocol now 404.

### Shared KSO source discovery

The newly retrieved [KSO styrdokument listing](https://kretsloppsydost.se/om-oss/styrdokument/) links **Avfallsföreskrifter 2026/2027** to [avfallsforeskrift-2026.pdf](https://kretsloppsydost.se/wp-content/uploads/2026/03/avfallsforeskrift-2026.pdf), 41 pages, SHA-256 `fade4266e564a0c7b2a65dfead1c09f5970e366b845f0eecf3853374172d52a6`. Its cover title, effective date and all eight adoption dates/sections match the original audited [Kalmar PDF](https://kalmar.se/download/18.72c7321c19b2bd189686b9f0/1767883621517/F%C3%B6reskrifter%20om%20avfallshantering.pdf), SHA-256 `43aad983080f09e90b35d0c717dba7183f6528b0e3a4d7b74de7b39db62aa302`. Both distinct encodings have 41 pages. The operator's current listing corroborates the common version, but is not by itself an own-municipality publication chain. The three independently matching council decisions meet the naming criterion; the other four member municipalities remain held on this evidence alone. The newly available operator PDF has not been independently print-checked against every audited key; use a separate check if changing the source URL.
