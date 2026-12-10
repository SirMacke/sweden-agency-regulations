# SKOLFS partial browser fetch

Listing: https://www.skolverket.se/styrning-och-ansvar/regler-och-ansvar/sok-forordningar-och-foreskrifter-skolfs#/
Searched the public register for each of the 11 requested numbers and applied
the Gällande filter. All 11 base entries appeared in the filtered results
(2012:8 on the second results page). The results also list 50 amendment
entries. `register-search.txt` preserves the filtered result text, and
`register-search.csv` records each base and the amendments listed by the agency.
The amendment order on screen is relevance order, not chronological.
Base/printed PDF controls are script-backed (`javascript:void(0)`). Two attempts
to activate the 2010:29 printed control in the dedicated browser did not start
a download. No PDFs fetched, no text extracted, image-only unknown. The
source URLs in the evidence CSV are those already provided by the queue,
not independently verified PDF responses. No undocumented API was called.
