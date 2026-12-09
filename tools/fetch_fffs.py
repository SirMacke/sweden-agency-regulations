#!/usr/bin/env python3
"""Fetch the current text of every FFFS regulation in force (Finansinspektionen) -> work/FFFS/.

List of regulations in force: the FFFS search page https://www.fi.se/sv/regler/fis-forfattningssamling-fffs/sok-fffs/
(old URL /sv/vara-register/fffs/sok-fffs/ redirects here). Its default filter is Status = "Gällande"
and the whole result (about 410 hits, base regulations + amendments) is on ONE page, no paging.
Entries of type "Grundförfattning" are the base regulations in force; entries of type "Ändringsförfattning"
link to their base ("Ändring av Grundförfattning <a href=base>") and give the amendment list per base.
Query parameters of the form are ignored by the server when sent via GET (tested), so the default view is used.

For each base regulation (skipping allmänna-råd-only acts and repeal acts) the regulation page is read:
  * "Dokument" link list: original PDF and, usually, "(konsoliderad version)" PDF;
  * amendment PDFs (fsYYNN.pdf) in the amendment list.
Text kind: consolidated when the consolidated PDF is present and its first page ("Ändringar: FFFS ...") covers the
newest amendment known from the search page; otherwise base(+amendments) with "=== AMENDMENT <id> ===" headers.

Usage: /home/t3/foreskrifter/.venv/bin/python -I tools/fetch_fffs.py [--limit N]
Throttle: 1 request per 1.1 s; UA fixed. Downloads are cached under work/FFFS/raw/.
"""
import csv, html, re, sys, time, urllib.request, urllib.error, io
from pathlib import Path
from datetime import date

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "work" / "FFFS"
RAW = OUT / "raw"
TXT = OUT / "txt"
HOST = "https://www.fi.se"
LIST_URL = HOST + "/sv/regler/fis-forfattningssamling-fffs/sok-fffs/"
UA = "Mozilla/5.0 (compatible; research-crawler/0.1)"
_last = [0.0]


def get(url, cache_name):
    """Return bytes; cached in RAW. Throttled 1.1 s between network requests."""
    p = RAW / cache_name
    if p.exists() and p.stat().st_size > 0:
        return p.read_bytes()
    wait = 1.1 - (time.time() - _last[0])
    if wait > 0:
        time.sleep(wait)
    req = urllib.request.Request(url if url.startswith("http") else HOST + url, headers={"User-Agent": UA})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                data = r.read()
            _last[0] = time.time()
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(data)
            return data
        except urllib.error.HTTPError as e:
            _last[0] = time.time()
            if e.code in (404, 410):
                raise
            time.sleep(3 * (attempt + 1))
        except Exception:
            _last[0] = time.time()
            time.sleep(3 * (attempt + 1))
    raise RuntimeError("failed " + url)


def parse_list(t):
    rows = []
    for it in re.findall(r'<li class="extended-click-area">(.*?)</li>', t, re.S):
        num = re.search(r'<dt>Nummer</dt>\s*<dd>(.*?)</dd>', it, re.S).group(1).strip()
        a = re.search(r'<dd><a href="([^"]+)">(.*?)</a>', it, re.S)
        typ = re.search(r'<dt>Typ</dt>\s*<dd>\s*(.*?)\s*(?:<span|</dd>)', it, re.S).group(1).strip()
        base = re.search(r'Ändring av\s+Grundförfattning\s*<a href="([^"]+)"', it)
        rows.append(dict(num=num, url=a.group(1), title=html.unescape(re.sub(r"<[^>]+>", "", a.group(2))).strip(),
                         typ=typ, base_url=base.group(1) if base else None))
    return rows


def skip_reason(title):
    tl = title.lower()
    if "upphävande" in tl:
        return "repeal act"
    if re.search(r"allmänna råd", tl) and "föreskrifter" not in tl:
        return "allmänna råd only"
    return None


def pdf_text(data):
    from pypdf import PdfReader
    r = PdfReader(io.BytesIO(data))
    return "\n".join((pg.extract_text() or "") for pg in r.pages), r


def key(num):
    y, n = num.split(":")
    return int(y), int(n)


def main():
    limit = None
    if "--limit" in sys.argv:
        limit = int(sys.argv[sys.argv.index("--limit") + 1])
    RAW.mkdir(parents=True, exist_ok=True)
    TXT.mkdir(parents=True, exist_ok=True)
    lst = parse_list(get(LIST_URL, "list.html").decode("utf-8"))
    bases = [r for r in lst if r["typ"] == "Grundförfattning"]
    amend_by_base = {}
    for r in lst:
        if r["typ"] != "Grundförfattning" and r["base_url"]:
            amend_by_base.setdefault(r["base_url"], []).append(r["num"])
    print(f"list: {len(lst)} hits, {len(bases)} base regulations in force", file=sys.stderr)
    rows, failures, skipped = [], [], []
    today = date.today().isoformat()
    todo = []
    for b in bases:
        why = skip_reason(b["title"])
        if why:
            skipped.append((b["num"], why))
        else:
            todo.append(b)
    if limit:
        todo = todo[:limit]
    for b in todo:
        reg = "FFFS " + b["num"]
        fn = "FFFS-" + b["num"].replace(":", "-")
        try:
            page = get(b["url"], "page-" + fn + ".html").decode("utf-8", "replace")
            # document links in the "Dokument" list
            m = re.search(r'<h3>Dokument</h3>\s*<div class="link-list">(.*?)</div>\s*(?:</div>|<h|<ul)', page, re.S)
            doclinks = re.findall(r'<a href="([^"]+\.pdf)">(.*?)</a>', m.group(1) if m else "", re.S)
            doclinks = [(u, html.unescape(re.sub(r"<[^>]+>", "", x)).strip()) for u, x in doclinks]
            if not doclinks:
                alld = re.findall(r'<a href="([^"]+\.pdf)">(.*?)</a>', page, re.S)
                doclinks = [(u, html.unescape(re.sub(r"<[^>]+>", "", x)).strip()) for u, x in alld][:2]
            cons = [u for u, x in doclinks if "konsoliderad" in x.lower() or re.search(r"/fs\d{4}k-", u)]
            orig = [u for u, x in doclinks if u not in cons and "konsoliderad" not in x.lower()]
            # amendments on the page: PDFs with link text "FFFS yyyy:n" in the amendment list (class no-link)
            am_pdfs = {}
            for u, x in re.findall(r'<a class="no-link" href="([^"]+\.pdf)">FFFS (\d{4}:\d+)\s*</a>', page):
                am_pdfs[x] = u
            if not am_pdfs:  # alternative: anchor text in the amendment list without no-link class
                for u, x in re.findall(r'<dd><a[^>]*href="([^"]+/fs\d{4}\.pdf)"[^>]*>FFFS (\d{4}:\d+)', page):
                    am_pdfs[x] = u
            listed = sorted(set(amend_by_base.get(b["url"], [])) | set(am_pdfs), key=key)
            newest = listed[-1] if listed else None
            status = ""
            used = None
            note = ""
            text = ""
            if cons:
                data = get(cons[0], f"{fn}-cons.pdf")
                ctext, rd = pdf_text(data)
                head = ctext[:3000]
                upd = re.search(r"Senast uppdaterad:\s*([\d\-]+)", head)
                chg_ids = set()
                cm = re.search(r"Ändring(?:ar)?:(.*)", head, re.S)
                if cm:
                    for ln in cm.group(1).split("\n"):
                        if not ln.strip():
                            continue
                        if re.search(r"kap\.|§|Tillämpning|Inledande|Definition", ln):
                            break
                        chg_ids.update(re.findall(r"(\d{4}:\d+)", ln))
                    # ids split over a line break: "FFFS\n2023:23" is handled since each line is scanned alone
                covered = (newest is None) or (newest in chg_ids) or any(key(i) >= key(newest) for i in chg_ids)
                if covered and len(ctext.strip()) > 500:
                    text, kind = ctext, "consolidated"
                    note = f"consolidated through {'FFFS ' + max(chg_ids, key=key) if chg_ids else 'n/a'}"
                    note += f"; newest amendment on page {'FFFS ' + newest if newest else 'none'}"
                    if upd:
                        note += f"; updated {upd.group(1)}"
                else:
                    kind = None
                    status = f"consolidated PDF stale or empty (covers {sorted(chg_ids, key=key)[-1:]} vs newest {newest}); "
            else:
                kind = None
            if kind is None:
                if not orig:
                    raise RuntimeError("no original PDF found")
                btext, _ = pdf_text(get(orig[0], f"{fn}-base.pdf"))
                parts = [btext]
                missing = []
                for a in listed:
                    u = am_pdfs.get(a)
                    if not u:
                        missing.append(a)
                        continue
                    atext, _ = pdf_text(get(u, f"{fn}-am-{a.replace(':', '-')}.pdf"))
                    parts.append(f"\n=== AMENDMENT FFFS {a} ===\n" + atext)
                text = "\n".join(parts)
                if listed:
                    kind = "base+amendments"
                    note = status + f"last amendment FFFS {newest}"
                    if missing:
                        note += f"; amendment PDFs not found: {', '.join(missing)}"
                else:
                    kind = "base-only"
                    note = status + "no amendments listed"
            if len(text.strip()) < 300:
                raise RuntimeError("extracted text too short (scanned PDF?)")
            (TXT / (fn + ".txt")).write_text(text, encoding="utf-8")
            rows.append(dict(reg=reg, title=b["title"], text_file=f"txt/{fn}.txt", text_kind=kind,
                             version_note=note, source_url=HOST + b["url"], retrieved=today))
            print(reg, kind, note[:90], file=sys.stderr)
        except Exception as e:
            failures.append((reg, repr(e)))
            print("FAIL", reg, repr(e), file=sys.stderr)
    with open(OUT / "docs.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, ["reg", "title", "text_file", "text_kind", "version_note", "source_url", "retrieved"])
        w.writeheader()
        w.writerows(sorted(rows, key=lambda r: key(r["reg"][5:])))
    with open(OUT / "skipped.txt", "w", encoding="utf-8") as f:
        for n, w_ in skipped:
            f.write(f"FFFS {n}\t{w_}\n")
        for n, e in failures:
            f.write(f"{n}\tFAILED\t{e}\n")
    from collections import Counter
    print("base in force:", len(bases), "skipped:", len(skipped), Counter(w for _, w in skipped),
          "ok:", len(rows), Counter(r["text_kind"] for r in rows), "failures:", len(failures))


if __name__ == "__main__":
    main()
