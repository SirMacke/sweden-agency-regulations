# Brief: 57 unread water-protection decisions, two blind readers (25 December 2026)

Two fresh readers read the same 57 decisions independently, find every reference to repealed Swedish law, and judge it. You are one of
them. A false finding on the public page is the worst outcome. No quota either way: "none" is a full answer.

Read [second-reader-brief.md](second-reader-brief.md) and [recheck-brief.md](recheck-brief.md) first; their rules on sources, network, machine
load, and secrecy between readers apply. You may open `data/recheck/law.md`, but no other result in `data/recheck/`.

- Input: `data/recheck/second_W.csv`, one row per document, with the saved PDF. `text_layer` = `no` means a scan: look at the page images.
- The pages of the scans are already rendered: `/home/t3/foreskrifter/work/dec25/W/img/<nvr>-p<page>.png`. Do not render them again.
- For each document read **all pages except maps**. Note the designation (series and number, or date and dnr), the date, and every SFS act
  cited, by number or by title and date (the old form "förordningen den 1 december 1961 (nr 568)" too).
- For each cited act or section: is it in force today? Index: `/home/t3/foreskrifter/build/sfs_index.json`; check the act itself and the
  repealing act's transitional clauses (`law.md`, `work/dec25/sfs-cache/`, `/home/t3/src/sweden-law`). Remember:
  - 3 § lagen (1998:811) moves references from acts that **miljöbalken itself replaced** (hälsoskyddslagen, miljöskyddslagen, vattenlagen, naturvårdslagen, lagen om
    kemiska produkter, renhållningslagen and others) to miljöbalken. Those are **not** findings. It does not reach ordinances.
  - A clause that only names the basis of the decision ("med stöd av ...") is not a finding. Neither is a "tidigare", "dåvarande" or history mention, or a clause that
    itself repeals something.
  - One row per provision and cited act.
- Is the decision still in force? Use the saved register lists (`work/dec25/*/nvr*`, `work/county-recovery/nvr*`), the county lists and later county regulations
  (`work/LST20`, `work/LST25`, `incoming/LST20`, `incoming/LST25`). **The register and county lists sometimes still show repealed rules**, so look for a newer
  decision for the same place too. If a newer decision covers the same water source, use `doubt`.

## Output, in `data/recheck/`

`second_W_<READER>.csv`: `nvr,holder,designation,date,provision,cited_sfs,section,quote,page,verdict,confidence,reason,current_checked,law_opened`

- One row per finding. `quote` is the exact printed words. `verdict`: `right` (publish), `misprint` (wrong number for law in force), `doubt`.
- A document with nothing gets one row with `verdict` = `none` and the cited acts in `reason`.
- Append the rows of each document as soon as it is read.

`second_W_<READER>.md`: counts, each `doubt`, gaps. Final message: at most 10 lines. **Stop at 19:15 CET at the latest**, list unread documents, and leave no job running. On a
quota error stop and do not retry.
