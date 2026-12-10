#!/usr/bin/env python3
"""Scan agency-regulation texts for citations of SFS acts and check each against the SFS structure.

Input: a docs.csv with columns reg,title,text_file,text_kind,version_note,source_url,retrieved
(text_file relative to the CSV). Output (stdout): one CSV row per citation.

What is read:
* numbered acts: "<name>lagen (2011:1244)", "förordningen (2007:1244)", "lag (2005:551)", "SFS 1987:10";
  a parenthesised number preceded by an agency series or "föreskrifter"/"allmänna råd" is skipped;
* named balkar without a number (brottsbalken, miljöbalken, ...), from lean-swedish-law's NAMED table;
* a paragraph pointer right before the act ("3 kap. 5 § lagen (...)", "18 § förvaltningslagen (...)").

Verdicts (against build/sfs_index.json, i.e. lean-swedish-law's Lean structure, text as in force 2026-10-28):
  ok            act in force; paragraph (if any) present and in force
  actInactive   the act is repealed / not in force              -> Evidence.actInactive
  inactive      the paragraph exists and "har upphävts"           -> Evidence.inactive
  noArt         the act is in force but has no such paragraph     -> Evidence.noArt
  unknown       the act is not in the index or its status is unknown
Context: 'hist' when the sentence speaks of repeal, entry into force, earlier wording, transition or the opening
legal basis at the time the regulation was issued; 'live'
otherwise. Only live non-ok rows are candidates.

Usage: python3 -I tools/scan.py build/sfs_index.json work/BFS/docs.csv > work/BFS/citations.csv
"""
import csv, json, re, sys
from pathlib import Path

idx = json.load(open(sys.argv[1], encoding="utf-8"))
docs_csv = Path(sys.argv[2])
NAMED = {"brottsbalken": "1962:700", "rättegångsbalken": "1942:740", "föräldrabalken": "1949:381",
         "ärvdabalken": "1958:637", "jordabalken": "1970:994", "äktenskapsbalken": "1987:230",
         "utsökningsbalken": "1981:774", "miljöbalken": "1998:808", "socialförsäkringsbalken": "2010:110",
         "regeringsformen": "1974:152", "tryckfrihetsförordningen": "1949:105",
         "yttrandefrihetsgrundlagen": "1991:1469"}
LAWWORD = r"(?:lag|lagen|lagens|förordning|förordningen|förordningens|balken|kungörelse|kungörelsen|stadgan|ordningen|formen|instruktion|instruktionen)"
NUM = re.compile(r"(?P<pre>[\wåäöÅÄÖ\-]+(?:\s+[\wåäöÅÄÖ\-,]+){0,12}?)\s*\((?P<sfs>\d{4}:\d{1,4})(?:,\s?[A-ZÅÄÖ][\wÅÄÖåäö\-]{1,12})?\)|\bSFS\s+(?P<sfs2>\d{4}:\d{1,4})")
NAMEDRE = re.compile(r"\b(" + "|".join(NAMED) + r")\b")
PARA = re.compile(r"(?:(?P<kap>\d+\s?[a-z]?)\s?kap\.\s?)?(?P<par>\d+\s?[a-z]?)"
                  r"(?:\s*[-–—]\s*\d+\s?[a-z]?)?\s?§§?"
                  r"(?:\s(?:första|andra|tredje|fjärde|femte|sjätte|sjunde|åttonde|nionde|tionde)\s(?:stycket|meningen)"
                  r"(?:\s(?:\d+|[a-z]\)))?)?(?:\s(?:punkt|p\.)\s?\d+)?\s(?:i\s)?$")
HIST = re.compile(r"upphävs|upphävas|upphäves|upphör att gälla|ska upphöra|skall upphöra|träder i kraft|trätt i kraft|"
                  r"äldre lydelse|i dess lydelse före|i den lydelse som|upphävda|upphävd|tidigare lydelse|"
                  r"äldre bestämmelser|övergångsbestämmelse|gäller fortfarande|i stället för|ersätter|ersatt", re.I)
SKIPPRE = re.compile(r"(?:föreskrifter|allmänna råd|råd|[A-ZÅÄÖ]{2,}[A-ZÅÄÖ\-]*FS)\s*(?:och allmänna råd\s*)?$", re.I)
CLOSING = re.compile(r"(?:Denna författning träder i kraft|Dessa föreskrifter träder i kraft|Övergångsbestämmelser|"
                     r"Ikraftträdande- och övergångsbestämmelser)", re.I)
# A wrapped legal-basis citation can itself start a line with "1 § lagen".
# A provision starts with a capitalized sentence (possibly after a footnote).
FIRST_SECTION = re.compile(r"(?m)^\s*1\s*§(?!§)\d*\s*(?=[A-ZÅÄÖ])")
LEGAL_BASIS = re.compile(r"\bmed\s+stöd\s+av\b", re.I)
ISSUING = re.compile(r"\bföreskriver(?:\d+)?\b", re.I)

def key(sfs):
    y, n = sfs.split(":")
    return f"sfs-{y}-{int(n)}"

def norm_des(s):
    return re.sub(r"\s+", "", s or "")

END = re.compile(r"(?<![\d§])(?<!\b[a-zA-ZåäöÅÄÖ])(?<!m\.m)(?<!bl\.a)(?<!t\.ex)(?<!kap)\.\s+(?=[A-ZÅÄÖ])")

def sentence(text, a, b):
    s = 0
    for m in END.finditer(text, max(0, a - 1500), a):
        s = m.end()
    e = END.search(text, b)
    return text[s:e.start() if e else b + 300].strip(" .")

def check(sfs, kap, par):
    k = key(sfs)
    act = idx.get(k)
    if not act or act["status"] in ("unknown",):
        return "unknown", k, None
    if act["status"] == "future":
        return "future", k, None  # adopted, in force after the SFS snapshot (2026-10-28): not a fault
    if act["status"] != "inForce":
        return "actInactive", k, None
    if not par:
        return "ok", k, None
    if not kap and any(":" in a["id"] for a in act["arts"]):
        return "ok", k, None  # chaptered act, chapter not given next to the paragraph: too ambiguous to check
    des = f"{norm_des(kap)}:{norm_des(par)}" if kap else norm_des(par)
    for a in act["arts"]:
        if a["id"] == des:
            return ("ok" if a["status"] == "inForce" else "inactive"), k, a["ai"]
    if kap:
        for a in act["arts"]:
            if a["id"] == f"kap-{norm_des(kap)}":
                return "inactive", k, a["ai"]
    return "noArt", k, des

w = csv.writer(sys.stdout)
w.writerow(["reg", "text_kind", "version_note", "offset", "words", "cited_sfs", "kap", "par", "verdict", "act_key",
            "module", "ci", "ai_or_des", "context", "sentence", "source_url"])
for d in csv.DictReader(open(docs_csv, encoding="utf-8")):
    raw = (docs_csv.parent / d["text_file"]).read_text(encoding="utf-8", errors="replace")
    text = re.sub(r"(\w)-\s*\n\s*(\w)", r"\1\2", raw)
    text = re.sub(r"[ \t\r\f\v]+", " ", re.sub(r"\s*\n\s*", "\n", text))
    flat = text.replace("\n", " ")
    first_section = FIRST_SECTION.search(text)
    hits = []
    for m in NUM.finditer(flat):
        sfs = m.group("sfs") or m.group("sfs2")
        pre = m.group("pre") or ""
        if m.group("sfs") and (SKIPPRE.search(pre) or not re.search(LAWWORD + r"\b", pre.split()[-1] if pre.split() else "", re.I)
                               and not re.search(r"\b" + LAWWORD + r"\b[^()]{0,90}$", pre, re.I)):
            continue
        # name start: the last law word in pre
        lw = list(re.finditer(r"[\wåäöÅÄÖ\-]*" + LAWWORD + r"\b", pre, re.I))
        name_start = m.start("pre") + lw[-1].start() if lw and m.group("sfs") else m.start()
        hits.append((name_start, m.end(), sfs))
    for m in NAMEDRE.finditer(flat):
        if re.match(r"\s*\(\d{4}:\d+\)", flat[m.end():m.end() + 14]):
            continue  # numbered form, already read
        hits.append((m.start(), m.end(), NAMED[m.group(1)]))
    for a, b, sfs in sorted(hits):
        pm = PARA.search(flat[max(0, a - 80):a])
        kap, par = (pm.group("kap"), pm.group("par")) if pm else (None, None)
        start = max(0, a - 80) + pm.start() if pm else a
        verdict, k, extra = check(sfs, kap, par)
        sent = sentence(flat, start, b)
        ingress = (first_section is not None and b <= first_section.start()
                   and LEGAL_BASIS.search(sent) and ISSUING.search(sent))
        ctx = "hist" if HIST.search(sent) or ingress else "live"
        act = idx.get(k) or {}
        w.writerow([d["reg"], d["text_kind"], d["version_note"], a, flat[start:b], sfs, kap or "", par or "", verdict,
                    k, act.get("module", ""), act.get("ci", ""), "" if extra is None else extra, ctx, sent[:600],
                    d["source_url"]])
