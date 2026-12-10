#!/usr/bin/env python3
"""Fetch Socialstyrelsen's own regulations in force (SOSFS + HSLF-FS decided by Socialstyrelsen).

Sources (see work/SOS/REPORT.md):
  * Förteckning över den 1 januari 2026 gällande författningar m.m. som Socialstyrelsen beslutat (PDF) = list of
    regulations in force + their amendments up to 2025-12.
  * Socialstyrelsens webbkarta (publication pages incl. PDF links) and kunskapsguiden.se/gemensam-forfattningssamling
    (embedded JSON of all HSLF-FS with authority) to find amendments/new regulations after 2025-12.
  * Socialstyrelsen "konsoliderade föreskrifter" pages (HTML) when they include the newest amendment.
Re-runnable; every download is cached under work/SOS/raw/.
Run:  /home/t3/foreskrifter/.venv/bin/python -I tools/fetch_sos.py
"""
import csv, hashlib, html as ihtml, json, re, sys, time, urllib.request, urllib.error
from datetime import date
from pathlib import Path
import logging
from pypdf import PdfReader
logging.getLogger('pypdf').setLevel(logging.ERROR)

ROOT = Path(__file__).resolve().parents[1]
W = ROOT / "work" / "SOS"
RAW = W / "raw"; TXT = W / "txt"
RAW.mkdir(parents=True, exist_ok=True); TXT.mkdir(parents=True, exist_ok=True)
UA = "Mozilla/5.0 (compatible; research-crawler/0.1)"
HOST = "https://www.socialstyrelsen.se"
_last = [0.0]

def fetch(url, name=None, binary=False):
    """Cached GET; returns bytes. One request per 1.1 s per host (single host used except kunskapsguiden)."""
    if not url.startswith("http"): url = HOST + url
    name = name or hashlib.sha1(url.encode()).hexdigest()[:16]
    p = RAW / name
    if p.exists() and p.stat().st_size > 0: return p.read_bytes()
    wait = 1.1 - (time.time() - _last[0])
    if wait > 0: time.sleep(wait)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for attempt in range(3):
        try:
            data = urllib.request.urlopen(req, timeout=60).read(); break
        except urllib.error.HTTPError as e:
            if e.code in (429, 503) and attempt < 2: time.sleep(5); continue
            _last[0] = time.time(); raise
        except Exception:
            if attempt == 2: raise
            time.sleep(3)
    _last[0] = time.time()
    p.write_bytes(data)
    return data

def text_of(b): return b.decode("utf-8", "replace")
def norm_reg(s):
    m = re.match(r"\s*(SOSFS|HSL\w?\W*FS)\s*(\d{4})\s*:\s*(\d+)", s)
    return f"{'SOSFS' if m.group(1) == 'SOSFS' else 'HSLF-FS'} {m.group(2)}:{int(m.group(3))}" if m else None
def rk(r): y, n = r.split(" ")[1].split(":"); return (int(y), int(n))
def slug(r): return r.replace(" ", "-").replace(":", "-")

# ---------------------------------------------------------------- 1. the list in force (förteckning 2026-01-01)
FORT_PUB = "/publikationer/forteckning-over-den-1-januari-2026-gallande-forfattningar-m.m.-som-socialstyrelsen-beslutat-2026-4-10238/"
def load_forteckning():
    page = text_of(fetch(FORT_PUB, "fort26_page.html"))
    pdf = re.search(r'href="(/contentassets/[^"]+\.pdf)"', page).group(1)
    b = fetch(pdf, "fort26.pdf")
    (RAW / "fort26.pdf").write_bytes(b)
    lines = "\n".join(p.extract_text() for p in PdfReader(RAW / "fort26.pdf").pages).split("\n")
    end = next(i for i, l in enumerate(lines) if l.startswith("Upphävda föreskrifter"))
    H = re.compile(r"^((?:SOSFS|HSLF-FS) \d{4}:\d+)\s*(\(ändringsförfattning\))?\s*$")
    ents = []; cur = None
    for l in lines[:end]:
        l = l.rstrip(); m = H.match(l)
        if m: cur = {"reg": m.group(1), "amend": bool(m.group(2)), "lines": []}; ents.append(cur); continue
        if cur is not None and l.strip() and not re.fullmatch(r"\s*\d+\s*", l): cur["lines"].append(l.strip())
    bases = []; base = None
    for e in ents:
        if not e["amend"]:
            t = []
            for x in e["lines"]:
                if x.startswith(("Bemyndigande", "Celexnr", "Ändr.", "Upph.", "Nya ", "Ny ")): break
                t.append(x)
            base = {"reg": e["reg"], "title": " ".join(t), "amends": []}; bases.append(base)
        else: base["amends"].append(e["reg"])
    # 'SOSFS 2009:16 Se 1999:26' is an amendment of 1999:26 printed as its own entry
    out = []
    for b in bases:
        if b["title"].startswith("Se "):
            tgt = "SOSFS " + b["title"][3:].strip()
            next(x for x in bases if x["reg"] == tgt)["amends"].append(b["reg"])
        else: out.append(b)
    return out

# ---------------------------------------------------------------- 2. publication index (webbkarta + kunskapsguiden)
def load_pub_index():
    wk = ihtml.unescape(text_of(fetch("/webbkarta/", "webbkarta.html")))
    idx = {}
    for u, t in re.findall(r'<a href= "(/publikationer/[^"]*)">([^<]*)</a>', wk):
        r = norm_reg(t)
        if r: idx.setdefault(r, {"url": u, "title": re.sub(r"^\S+ \S+\s*", "", t.strip(), count=0)})
    kgp = text_of(fetch("https://kunskapsguiden.se/gemensam-forfattningssamling/", "kunskapsguiden.html"))
    kg = []
    for d in re.findall(r'\{"Id":\d+,"Designation":"[^"]*","Heading":"[^"]*","Year":\d+,"Authority":"[^"]*","Url":"[^"]*"', kgp):
        kg.append(json.loads(d + "}"))
    kgd = {}
    for r in kg:
        reg = norm_reg(r["Designation"].replace("‍", ""))
        if reg: kgd[reg] = r
    return idx, kgd

def classify(heading):
    """Return (kind, target) from a regulation heading: new / amend / repeal / ar (allmänna råd only)."""
    h = re.sub(r"^HSLF-FS \d{4}:\d+\s*", "", heading).strip()
    m = re.search(r"\(((?:SOSFS|HSL\w?-?\s?FS)\s*\d{4}:\d+)\)|(?:SOSFS|HSLF-FS)\s*\(?(\d{4}:\d+)\)?", h)
    tgt = None
    if m:
        s = m.group(1) or ("HSLF-FS " + m.group(2))
        tgt = norm_reg(s.replace("HLSF", "HSLF"))
    if re.search(r"om upphävande", h): return "repeal", tgt
    if re.search(r"om ändring i|om ändringar i|Ändring i", h): return "amend", tgt
    if h.lower().startswith(("socialstyrelsens kungörelse", "kungörelse")) or re.match(r"(Socialstyrelsens )?allmänna råd", h, re.I):
        return "ar", tgt
    return "new", None

# ---------------------------------------------------------------- 3. consolidated pages
KONS = "/kunskapsstod-och-regler/regler-och-riktlinjer/foreskrifter-och-allmanna-rad/konsoliderade-foreskrifter/"
def html_to_text(h):
    h = re.sub(r"<script.*?</script>|<style.*?</style>", "", h, flags=re.S)
    h = re.sub(r"</(p|div|li|h\d|tr|ul|ol|table)>|<br\s*/?>", "\n", h)
    t = ihtml.unescape(re.sub(r"<[^>]+>", " ", h))
    t = re.sub(r"[ \t ]+", " ", t)
    return re.sub(r"\n\s*\n+", "\n", re.sub(r" ?\n ?", "\n", t)).strip()

def load_consolidated():
    lst = text_of(fetch(KONS, "kons_list.html"))
    links = sorted(set(re.findall(r'href="(' + re.escape(KONS) + r'[^"]+)"', lst)))
    out = {}
    for u in links:
        h = text_of(fetch(u, "kons_" + u.rstrip("/").split("/")[-1] + ".html"))
        title = ihtml.unescape(re.search(r"<title>(.*?)</title>", h, re.S).group(1))
        reg = norm_reg(re.sub(r"^.*?version(?:en)? av\s+", "", title))
        m = re.search(r"Ändrad:\s*(?:t\.o\.m\.\s*)?((?:SOSFS|HSL\w?-?FS)\s*\d{4}:\d+)", ihtml.unescape(h).replace("\u00a0", " "))
        i = h.find('class="main-body"')
        body = html_to_text(h[h.find('>', i) + 1:])
        # cut the page footer after the regulation text
        body = re.split(r"\n(?:Ladda ner|Dela sidan|Kontakta oss|Senast uppdaterad)", body)[0]
        plain = ihtml.unescape(re.sub(r"<[^>]+>", "\n", h)).replace("\u00a0", " ")
        covered = {norm_reg(x) for x in re.findall(r"(?:Grundförfattning|Ändringsförfattning)\s+((?:SOSFS|HSL\w?-?FS)\s*\d{4}:\d+)", plain)}
        covered.discard(None)
        out[reg] = {"covered": covered, "url": u, "title": re.sub(r"^.*?version(?:en)? av\s+\S+\s+\S+\s*", "", title).replace(" - Socialstyrelsen", ""),
                    "tom": norm_reg(m.group(1)) if m else None, "text": body,
                    "from": (re.search(r"Gäller från och med:?\s*(\d{4}-\d\d-\d\d)", body) or [None, None])[1]}
    return out

# ---------------------------------------------------------------- 4. publication pages / PDFs
MONTHS = {m: i + 1 for i, m in enumerate("januari februari mars april maj juni juli augusti september oktober november december".split())}
TODAY = date(2026, 12, 9)   # the day this snapshot was taken

def pdf_text(reg, url):
    """Download publication page -> PDF, return extracted text (cached)."""
    pg = text_of(fetch(url, "pub_" + slug(reg) + ".html"))
    pdfs = re.findall(r'href="(/contentassets/[^"]+\.pdf)"', pg)
    art = re.findall(r"\d{4}-\d+-\d+\.pdf$", " ".join(pdfs))
    main = next((p for p in pdfs if re.search(r"/\d{4}-\d+-\d+\.pdf$", p)), pdfs[0] if pdfs else None)
    if not main: raise RuntimeError("no PDF on " + url)
    fetch(main, slug(reg) + ".pdf")
    t = "\n".join((p.extract_text() or "") for p in PdfReader(RAW / (slug(reg) + ".pdf")).pages)
    return clean_pdf(t), main

def clean_pdf(t):
    t = t.replace("­", "")
    t = re.sub(r"[ \t]+", " ", t)
    t = re.sub(r"\n(?:\s*\n)+", "\n", t)
    return t.strip()

def ikraft(text):
    """Earliest date in the sentence 'träder i kraft den ...' (None if not found)."""
    m = re.search(r"träder\s+i\s+kraft\s+(?:den\s+)?(.{0,170})", text, re.S)
    if not m: return None
    m = re.match(r"(.*?)(?:\n\s*\d\.\s|$)", m.group(0), re.S)
    ds = []
    for d, mo, y in re.findall(r"(\d{1,2})\s+(" + "|".join(MONTHS) + r")\s+(\d{4})", re.sub(r"\s+", " ", m.group(1))):
        ds.append(date(int(y), MONTHS[mo], int(d)))
    return min(ds) if ds else None

OTHER_AGENCY = re.compile(r"Rättsmedicinalverk|Folkhälsomyndighet|Läkemedelsverk|Inspektionen för vård|IVO|E-hälsomyndighet|Tandvårds- och läkemedelsförmånsverk|TLV|Myndigheten för familjerätt|MFOF|Statens folkhälsoinstitut|Statens beredning", re.I)

# ---------------------------------------------------------------- 5. main
def plan():
    fort = load_forteckning()
    idx, kgd = load_pub_index()
    cons = load_consolidated()
    known = set()
    for b in fort: known.add(b["reg"]); known.update(b["amends"])
    known |= {"HSLF-FS 2025:5", "HSLF-FS 2025:60", "HSLF-FS 2025:69", "HSLF-FS 2025:72"}   # repealed in 2025 (förteckning, repeal section)
    # SOS-decided HSLF-FS after the förteckning cut-off (and not listed in it): from kunskapsguiden + webbkarta
    post = {}
    for reg, r in kgd.items():
        if reg.startswith("HSLF-FS") and rk(reg) >= (2025, 1) and "Socialstyrelsen" in r["Authority"] and reg not in known:
            post[reg] = re.sub(r"^HSLF-FS \d{4}:\d+\s*", "", r["Heading"]).strip()
    for reg, r in idx.items():
        if reg.startswith("HSLF-FS") and rk(reg) >= (2025, 1) and reg not in known and reg not in post and not OTHER_AGENCY.search(r["title"]):
            post[reg] = r["title"]
    def pub_url(reg):
        if reg in idx: return idx[reg]["url"]
        u = kgd[reg]["Url"]
        if "/publikationer/" in u and u.rstrip("/").rsplit("/", 1)[-1] != "foreskrifter-och-allmanna-rad": return u
        return None
    plog = {}   # per-post-item info
    for reg in sorted(post, key=rk):
        h = post[reg].replace("HLSF", "HSLF")
        kind, tgt = classify(h)
        txt, pdfurl = pdf_text(reg, pub_url(reg))
        plog[reg] = {"kind": kind, "target": tgt, "title": post[reg], "text": txt, "ikraft": ikraft(txt), "pdf": pdfurl, "url": pub_url(reg)}
    # --- assemble bases
    bases = {b["reg"]: {"reg": b["reg"], "title": b["title"], "amends": list(b["amends"]), "src": "förteckning"} for b in fort}
    notes = {}
    for reg in sorted(plog, key=rk):
        p = plog[reg]
        if p["kind"] == "new":
            bases[reg] = {"reg": reg, "title": p["title"], "amends": [], "src": "ny efter förteckningen"}
    for reg in sorted(plog, key=rk):
        p = plog[reg]
        if p["kind"] == "amend" and p["target"] in bases: bases[p["target"]]["amends"].append(reg)
        elif p["kind"] == "amend": notes[reg] = f"amends {p['target']} (not a regulation in scope: allmänna råd only or unknown)"
    # repeals by new regulations (checked in the PDF text)
    repealed = {}
    for reg in sorted(plog, key=rk):
        p = plog[reg]
        for m in re.finditer(r"upphävs\s+Socialstyrelsens\s+föreskrifter(?:\s+och\s+allmänna\s+råd)?\s+\((SOSFS|HSLF-FS)\s*(\d{4}:\d+)\)", p["text"]):
            tgt = f"{m.group(1)} {m.group(2)}"
            repealed[tgt] = (reg, p["ikraft"])
    return fort, idx, kgd, cons, plog, bases, repealed, notes, pub_url


def lc_first(t): return t[:1].lower() + t[1:]

def main():
    fort, idx, kgd, cons, plog, bases, repealed, notes, pub_url = plan()
    rows, failures, log = [], [], []
    # drop allmänna-råd-only bases (nothing binding) and bases repealed by an act already in force
    skipped_ar, dropped = [], []
    for reg in list(bases):
        b = bases[reg]
        if re.match(r"(Socialstyrelsens\s+)?allmänna råd", b["title"], re.I):
            skipped_ar.append(reg); del bases[reg]; continue
        if reg in repealed and repealed[reg][1] and repealed[reg][1] <= TODAY:
            dropped.append((reg, repealed[reg][0])); del bases[reg]
    def base_url(reg):
        if reg in idx: return idx[reg]["url"]
        if reg in kgd and "/publikationer/" in kgd[reg]["Url"]: return kgd[reg]["Url"]
        return None
    def get_text(reg):
        if reg in plog: return plog[reg]["text"], plog[reg]["url"]
        u = base_url(reg)
        if not u: raise RuntimeError("no publication page found for " + reg)
        return pdf_text(reg, u)[0], u
    def amd_date(a): return plog[a]["ikraft"] if a in plog else None
    with open(W / "docs.csv", "w", newline="", encoding="utf-8") as f:
        cw = csv.writer(f)
        cw.writerow("reg,title,text_file,text_kind,version_note,source_url,retrieved".split(","))
        for reg in sorted(bases, key=rk if False else (lambda r: (r.split()[0] != "SOSFS", rk(r)))):
            b = bases[reg]
            try:
                ams = sorted(set(b["amends"]), key=rk)
                own = plog[reg]["ikraft"] if reg in plog else None
                future_base = bool(own and own > TODAY)
                in_force = [a for a in ams if not (amd_date(a) and amd_date(a) > TODAY)]
                future = [a for a in ams if a not in in_force]
                title = "Socialstyrelsens " + lc_first(b["title"]) if not b["title"].startswith("Socialstyrelsens") else b["title"]
                c = cons.get(reg)
                use_cons = False
                if c and not future_base:
                    covered = set(c["covered"]) | ({c["tom"]} if c["tom"] else set())
                    tom_rk = rk(c["tom"]) if c["tom"] else None
                    use_cons = all(a in covered or (tom_rk and rk(a) <= tom_rk) for a in in_force)
                    if not c["tom"] and not covered - {reg}:
                        use_cons = use_cons and not in_force
                notes_l = []
                if reg in repealed and repealed[reg][1] and repealed[reg][1] > TODAY:
                    notes_l.append(f"will be repealed {repealed[reg][1]} by {repealed[reg][0]}")
                if future_base: notes_l.append(f"NOT YET IN FORCE: träder i kraft {own}")
                if use_cons:
                    kind = "consolidated"; text = c["text"]; src = HOST + c["url"]
                    note = f"consolidated through {in_force[-1] if in_force else reg}" + (f"; page: gäller från {c['from']}" if c["from"] else "")
                    if future: note += "; not included (not yet in force): " + ", ".join(f"{a} ({amd_date(a)})" for a in future)
                else:
                    t, src_u = get_text(reg)
                    parts = [t]
                    src = HOST + src_u if src_u.startswith("/") else src_u
                    for a in ams:
                        try:
                            at, _ = get_text(a)
                            parts.append(f"=== AMENDMENT {a} ===\n{at}")
                        except Exception as e:
                            failures.append((a, f"amendment of {reg}: {e}"))
                    text = "\n".join(parts)
                    kind = "base+amendments" if ams else "base-only"
                    note = (f"base + amendments through {in_force[-1]}" if in_force else "base text, no amendments")
                    if future: note += "; includes not-yet-in-force " + ", ".join(f"{a} ({amd_date(a)})" for a in future)
                    if c and not use_cons: note += "; agency consolidated version exists but lacks newest amendment, not used"
                if notes_l: note += "; " + "; ".join(notes_l)
                if kind != "consolidated" and len(re.sub(r"\W+", "", text)) < 700:
                    note += "; PDF is image-only/scanned: text NOT extractable (needs OCR)"
                    failures.append((reg, "image-only PDF, no text extracted"))
                fn = "txt/" + slug(reg) + ".txt"
                (W / fn).write_text(text + "\n", encoding="utf-8")
                cw.writerow([reg, title, fn, kind, note, src, TODAY.isoformat()])
                log.append((reg, kind, bool(future_base)))
            except Exception as e:
                failures.append((reg, str(e)))
    import collections
    kinds = collections.Counter(k for _, k, _ in log)
    summary = {"rows": len(log), "kinds": dict(kinds), "not_yet_in_force": [r for r, _, fb in log if fb],
               "skipped_allmanna_rad_only": skipped_ar, "dropped_repealed": dropped, "failures": failures,
               "post_forteckning_items": {r: (p["kind"], p["target"], str(p["ikraft"])) for r, p in plog.items()}}
    (W / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1))
    print(json.dumps(summary, ensure_ascii=False, indent=1))

if __name__ == "__main__":
    main()
