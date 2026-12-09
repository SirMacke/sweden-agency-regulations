#!/usr/bin/env python3
"""Fetch current text of every Boverket (BFS/BOFS) regulation in force; write work/BFS/{raw,txt,docs.csv}.

Run: /home/t3/foreskrifter/.venv/bin/python -I tools/fetch_bfs.py [--refresh-lists] [--today YYYY-MM-DD]

Source list: GET https://api.boverket.se/forfattningssamling/v1/forfattningar?upphavd=nej  (in force)
and the same without the filter (all, incl. repealed) to find every amendment of a base regulation.

Choice of text per base regulation (amendments counted only if their ikraft <= today; later ones are noted).
Findings: the API full text of a BASE is its ORIGINAL wording (never updated). The API full text of an AMENDMENT is
sometimes the whole regulation as amended (e.g. BFS 2025:16 for BFS 2020:5) and sometimes only the amendment act
(e.g. BFS 2026:10 for BFS 2007:4), so it is classified by how much of the base text it contains
(word 4-gram containment >= WHOLE_MIN, or the amendment itself says "Författningen kommer därför att ha följande
lydelse", i.e. it reprints the whole regulation). Per base, the ANCHOR is the newest of: the base, an amendment whose API text
is "whole", an amendment carrying a 'Konsolidering' PDF. Text = anchor text + every later effective amendment text
(API html if available, else PDF), each preceded by "=== AMENDMENT <reg> ===".
  text_kind: api-fulltext (anchor = base or whole amendment, nothing later), consolidated (anchor = Konsolidering,
  nothing later), base-only (anchor = base PDF, no amendments), base+amendments (otherwise).
Pure repeal acts ("om upphävande av ...") and allmänna råd-only documents are skipped.
"""
import csv, html, json, re, sys, time, datetime, urllib.request, urllib.error
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
W = ROOT / "work" / "BFS"
RAW, TXT = W / "raw", W / "txt"
API = "https://api.boverket.se/forfattningssamling/v1/forfattningar"
UA = "Mozilla/5.0 (compatible; research-crawler/0.1)"
TODAY = datetime.date.today().isoformat()
if "--today" in sys.argv:
    TODAY = sys.argv[sys.argv.index("--today") + 1]
REFRESH = "--refresh-lists" in sys.argv
_last = [0.0]
failures = []
used = set()


def get(url, dest, accept=None, refresh=False):
    """Download url to dest (cached). One request per 1.1 s. Returns bytes or None."""
    used.add(dest.name)
    if dest.exists() and not refresh:
        return dest.read_bytes()
    wait = 1.1 - (time.time() - _last[0])
    if wait > 0:
        time.sleep(wait)
    req = urllib.request.Request(url, headers={"User-Agent": UA, **({"Accept": accept} if accept else {})})
    data, err = None, None
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                data = r.read()
            break
        except Exception as e:  # noqa
            err = e
            time.sleep(3 * (attempt + 1))
    if data is None:
        _last[0] = time.time()
        failures.append((url, str(err)))
        return None
    _last[0] = time.time()
    dest.write_bytes(data)
    return data


class H2T(HTMLParser):
    BLOCK = {"p", "h1", "h2", "h3", "h4", "h5", "h6", "li", "caption", "tr", "section", "table", "div", "br"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "a" and (a.get("href") or "").startswith("#"):
            self.skip += 1  # footnote marker link / back-arrow: marker text kept out, footnote body is in the list
            return
        if tag in ("th", "td"):
            self.out.append(" | ")
        elif tag in self.BLOCK:
            self.out.append("\n")

    def handle_endtag(self, tag):
        if tag == "a" and self.skip:
            self.skip -= 1
        elif tag in self.BLOCK and tag != "tr":
            self.out.append("\n")
        elif tag == "tr":
            self.out.append("\n")

    def handle_data(self, d):
        if not self.skip:
            self.out.append(d)


def html_to_text(s):
    p = H2T()
    p.feed(s)
    t = "".join(p.out).replace("\xa0", " ")
    lines = [re.sub(r"[ \t]+", " ", l).strip(" |").strip() if l.lstrip().startswith("|") else re.sub(r"[ \t]+", " ", l).strip()
             for l in t.split("\n")]
    out, blank = [], 0
    for l in lines:
        if l:
            out.append(l); blank = 0
        elif not blank:
            out.append(""); blank = 1
    return "\n".join(out).strip() + "\n"


def pdf_text(path):
    from pypdf import PdfReader
    r = PdfReader(str(path))
    return "\n".join((pg.extract_text() or "") for pg in r.pages)


def key(i):  # sort key for BFS2025-16 / BOFS1988-13
    m = re.match(r"([A-Z]+)(\d{4})-(\d+)$", i)
    return (int(m.group(2)), int(m.group(3)))


def is_repeal(title):
    return "upphävande av" in title.lower()


WHOLE_MIN = 0.5


def shingles(t, n=4):
    w = re.findall(r"[a-zåäö0-9§]+", t.lower())
    return {" ".join(w[i:i + n]) for i in range(max(0, len(w) - n + 1))}


def containment(base_t, other_t):
    a = shingles(base_t)
    return len(a & shingles(other_t)) / len(a) if a else 0.0


def doc_text(d, fulltext_ok):
    """Text of a base/amendment dict: API html if it has full text, else PDF. Returns (text, source_url, via)."""
    if fulltext_ok and d["apiHarFulltext"]:
        u = f"{API}/{d['id']}/innehall/html"
        b = get(u, RAW / f"{d['id']}.html")
        if b:
            return html_to_text(b.decode("utf-8")), u, "api"
    if d.get("dokumentlank"):
        p = RAW / f"{d['id']}.pdf"
        if get(d["dokumentlank"], p):
            try:
                return pdf_text(p), d["dokumentlank"], "pdf"
            except Exception as e:  # noqa
                failures.append((d["dokumentlank"], f"pdf: {e}"))
    return None, None, None


def main():
    RAW.mkdir(parents=True, exist_ok=True); TXT.mkdir(parents=True, exist_ok=True)
    get(API + "?upphavd=nej", RAW / "inforce.json", "application/json", REFRESH)
    get(API, RAW / "all.json", "application/json", REFRESH)
    inforce = json.loads((RAW / "inforce.json").read_text())
    allr = json.loads((RAW / "all.json").read_text())
    bases = [x for x in inforce if x["typ"] == "grundforfattning"]
    skipped, rows, stats, audit = [], [], {}, []
    inforce_ref = {x["forfattning"] for x in bases}
    for x in inforce:
        if x["typ"] == "andringsforfattning" and x["grundforfattning"] not in inforce_ref:
            skipped.append((x["id"], f"in force but its base {x['grundforfattning']} is not in the in-force list"))
    for b in sorted(bases, key=lambda x: key(x["id"])):
        title = b["titel"].rstrip(";").strip()
        if is_repeal(title):
            skipped.append((b["id"], "repeal act")); continue
        reg = b["forfattning"]
        ams = sorted([x for x in allr if x["typ"] == "andringsforfattning" and x["grundforfattning"] == reg],
                     key=lambda x: (x["ikraft"], key(x["id"])))
        eff = [x for x in ams if x["ikraft"] <= TODAY]
        fut = [x for x in ams if x["ikraft"] > TODAY]
        note_fut = ("; not yet in force, excluded: " + ", ".join(f"{x['forfattning']} ({x['ikraft']})" for x in fut)) if fut else ""
        used.clear()
        btext, burl, _ = doc_text(b, True)
        if btext is None:
            failures.append((reg, "base text unavailable")); continue
        urls = {b["id"]: burl}
        texts = {}      # amendment id -> (text, url)
        anchor, anchor_kind = -1, "base"   # index into eff; -1 = base
        whole_notes = []
        for k, a in enumerate(eff):
            t, u, via = doc_text(a, True)
            if t is None:
                failures.append((a["forfattning"], "amendment text unavailable")); continue
            texts[a["id"]] = (t, u)
            reprint = "kommer därför att ha följande lydelse" in re.sub(r"\s+", " ", t[:6000])
            c = containment(btext, t) if via == "api" else None
            audit.append((a["forfattning"], via, None if c is None else round(c, 2), reprint))
            if reprint or (c is not None and c >= WHOLE_MIN):
                anchor, anchor_kind = k, "api-whole"
            kon = [o for o in a["ovrigaDokument"] if o["typ"] == "Konsolidering"]
            if kon:
                p = RAW / f"{a['id']}_konsolidering.pdf"
                if get(kon[0]["lank"], p):
                    try:
                        kt = pdf_text(p)
                        anchor, anchor_kind = k, "konsolidering"
                        texts[a["id"] + "#kon"] = (kt, kon[0]["lank"])
                    except Exception as e:  # noqa
                        failures.append((kon[0]["lank"], f"pdf: {e}"))
        # assemble
        if anchor == -1:
            main_t, main_u, label = btext, burl, f"base {reg}"
        elif anchor_kind == "konsolidering":
            main_t, main_u = texts[eff[anchor]["id"] + "#kon"]
            label = f"agency consolidation through {eff[anchor]['forfattning']}"
        else:
            main_t, main_u = texts[eff[anchor]["id"]]
            label = f"text of {eff[anchor]['forfattning']} ({'API' if eff[anchor]['apiHarFulltext'] else 'PDF'}; contains the whole regulation as amended)"
        later = [a for a in eff[anchor + 1:] if a["id"] in texts]
        parts = [main_t] + [f"\n=== AMENDMENT {a['forfattning']} ===\n{texts[a['id']][0]}" for a in later]
        text = "".join(parts)
        urlist = [main_u] + [texts[a["id"]][1] for a in later]
        if later:
            kind = "base+amendments"
            note = f"{label} + {len(later)} later amendment texts; last amendment {later[-1]['forfattning']}"
        elif anchor == -1:
            kind = "api-fulltext" if b["apiHarFulltext"] else "base-only"
            note = (f"{label}; no amendment in force" if not eff else f"{label}; amendments exist but are not included") if True else ""
            if eff:
                kind = "base-only"
        elif anchor_kind == "konsolidering":
            kind, note = "consolidated", f"{label}; last amendment {eff[-1]['forfattning']}"
        else:
            kind, note = ("api-fulltext" if eff[anchor]["apiHarFulltext"] else "consolidated"), f"{label}; last amendment {eff[-1]['forfattning']}"
        if len(text.strip()) < 200:
            failures.append((reg, "empty text")); continue
        fn = reg.replace(" ", "-").replace(":", "-") + ".txt"
        (TXT / fn).write_text(text, encoding="utf-8")
        retr = max(datetime.date.fromtimestamp(f.stat().st_mtime) for f in RAW.iterdir() if f.name in used).isoformat()
        rows.append([reg, title, f"txt/{fn}", kind, note + note_fut, " | ".join(u for u in urlist if u), retr])
        stats[kind] = stats.get(kind, 0) + 1
    with open(W / "docs.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["reg", "title", "text_file", "text_kind", "version_note", "source_url", "retrieved"])
        w.writerows(rows)
    print("in force:", len(inforce), "bases:", len(bases), "written:", len(rows), stats)
    print("skipped:", skipped)
    print("failures:", failures)
    print("api-text containment of base:", audit)


main()
