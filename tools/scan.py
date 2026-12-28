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
  futureWording only later wording available, requires separate date review
  inactive      the paragraph exists and "har upphävts"           -> Evidence.inactive
  noArt         the act is in force but has no such paragraph     -> Evidence.noArt
  unknown       the act is not in the index or its status is unknown
  title_mismatch the printed title confidently matches a different SFS number
Context: 'hist' when the sentence speaks of repeal, entry into force, earlier wording, transition or the opening
legal basis at the time the regulation was issued; 'live'
otherwise. Only live non-ok rows are candidates.

Titles are read from an optional third input (sweden-law/laws.csv); by default
look in ../sweden-law and ~/src/sweden-law. Without this file title checking is disabled.
The best_match column is the alternative SFS number, if one is confidently identified.

Usage: python3 -I tools/scan.py build/sfs_index.json work/BFS/docs.csv [sweden-law/laws.csv] > work/BFS/citations.csv
"""
import csv, json, re, sys
from collections import defaultdict
from pathlib import Path

idx = json.load(open(sys.argv[1], encoding="utf-8"))
docs_csv = Path(sys.argv[2])
NAMED = {"brottsbalken": "1962:700", "rättegångsbalken": "1942:740", "föräldrabalken": "1949:381",
         "ärvdabalken": "1958:637", "jordabalken": "1970:994", "äktenskapsbalken": "1987:230",
         "utsökningsbalken": "1981:774", "miljöbalken": "1998:808", "socialförsäkringsbalken": "2010:110",
         "regeringsformen": "1974:152", "tryckfrihetsförordningen": "1949:105",
         "yttrandefrihetsgrundlagen": "1991:1469"}
LAWWORD = r"(?:lag|lagen|lagens|förordning|förordningen|förordningens|balken|kungörelse|kungörelsen|stadgan|ordningen|formen|instruktion|instruktionen)"
NUM = re.compile(r"(?P<pre>[\wåäöÅÄÖ\-]+(?:\s+[\wåäöÅÄÖ\-,]+){0,12}?)\s*\((?P<sfs>\d{4}:\d{1,4})(?:,\s?[A-ZÅÄÖ][\wÅÄÖåäö\-]{1,12})?\)")
SFS_NUMBER = r"\d{4}:\d{1,4}\b"
SFS_LIST = re.compile(r"\bSFS\s*(?:nr\.?\s*|nummer\s*|:\s*)?(?:" + SFS_NUMBER
                      + r")(?:\s*(?:[,;]|\boch\b)\s*" + SFS_NUMBER + r")*")
SFS_HEADING = re.compile(r"(?im)^SFS(?:[- ](?:nr\.?|nummer))?(?:\s*:\s*|[ \t]+(?:titel|författning))?[ \t]*$")
GOVERNMENT_APPENDIX = re.compile(
    r"(?is)\bi bilagan\s+upptagna\s+av regeringen\s+utfärdade\s+författningarna\s+äger tillämpning.*?\nBilaga\s*\n")
LIST_ROW = re.compile(r"(?m)^(" + SFS_NUMBER + r")(?=\s|$)[^\n]*")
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

def title_words(s):
    s = re.sub(r"(?<=\w)\s*[-–]\s*(?=\w)", "", s.lower())
    return tuple(re.sub(r"(förordning|lag|kungörelse)(?:en|ens|s)$", r"\1", word)
                 for word in re.findall(r"[\wåäö]+", s))

def load_titles(path):
    titles, by_prefix, successors = defaultdict(set), defaultdict(set), {}
    if not path:
        return titles, by_prefix, successors
    for row in csv.DictReader(path.open(encoding="utf-8")):
        sfs = row["sfs"]
        if not re.fullmatch(r"\d{4}:\d{1,4}", sfs):
            continue
        parts = row["title"].split(f"({sfs})", 1)
        if len(parts) != 2:
            continue
        before, after = parts
        name = title_words(before + " " + after)
        if not name:
            continue
        titles[sfs].add(name)
        successors[sfs] = row.get("repealed_by", "")
        # Do not propose amendment or repeal acts as alternative basic acts.
        if name[1:3] in (("om", "ändring"), ("om", "upphävande")):
            continue
        if len(name) >= 4 or (len(name) == 1 and len(name[0]) >= 10):
            by_prefix[name[:3]].add((name, sfs))
    return titles, by_prefix, successors

def subsequence(short, long):
    rest = iter(long)
    return all(word in rest for word in short)

def title_mismatch(sfs, before, after):
    # Require a complete, independently catalogued title, not just a fuzzy
    # similarity score. An abbreviated citation alone is not evidence.
    if sfs not in titles:
        return ""
    words = title_words(before + " " + after[:500])
    if not words:
        return ""
    actual = titles[sfs]
    matches = [(name, n) for prefix in (words[:1], words[:3]) for name, n in titles_by_prefix.get(prefix, ())
               if words[:len(name)] == name]
    if not matches:
        return ""
    length = max(len(name) for name, _ in matches)
    matches = [(name, n) for name, n in matches if len(name) == length]
    # If the observed title also fits the cited act (possibly a shortened
    # form), or differs only by an added qualifier, leave it alone.
    if any(subsequence(name, real) or subsequence(real, name)
           for name, _ in matches for real in actual):
        return ""
    options = {n for _, n in matches}
    if any(successors.get(n) == sfs or successors.get(sfs) == n for n in options):
        return ""  # old title of a related act may have survived in shorthand
    same_year = {n for n in options if n.split(":")[0] == sfs.split(":")[0]}
    # Cross-year title matches are especially ambiguous (renamed successor
    # acts and reused short titles). Only propose a plainly similar number.
    options = same_year or {n for n in options if len(n) == len(sfs)
                            and sum(a != b for a, b in zip(n, sfs)) == 1}
    return next(iter(options)) if len(options) == 1 else ""

titles_path = Path(sys.argv[3]) if len(sys.argv) > 3 else next(
    (p for p in (Path("../sweden-law/laws.csv"), Path.home() / "src/sweden-law/laws.csv")
     if p.is_file()), None)
titles, titles_by_prefix, successors = load_titles(titles_path)

END = re.compile(r"(?<![\d§])(?<!\b[a-zA-ZåäöÅÄÖ])(?<!m\.m)(?<!bl\.a)(?<!t\.ex)(?<!kap)\.\s+(?=[A-ZÅÄÖ])")

def sentence(text, a, b):
    # Long tables and lists may have no sentence punctuation for pages.
    # Never let them inherit context from the beginning of the document.
    s = max(0, a - 300)
    for m in END.finditer(text, max(0, a - 1500), a):
        s = m.end()
    e = END.search(text, b, b + 1500)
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
            if a.get("future_from"):
                return "futureWording", k, a["ai"]
            return ("ok" if a["status"] == "inForce" else "inactive"), k, a["ai"]
    if kap:
        for a in act["arts"]:
            if a["id"] == f"kap-{norm_des(kap)}":
                return "inactive", k, a["ai"]
    return "noArt", k, des

w = csv.writer(sys.stdout)
w.writerow(["reg", "text_kind", "version_note", "offset", "words", "cited_sfs", "kap", "par", "verdict", "act_key",
            "module", "ci", "ai_or_des", "context", "sentence", "source_url", "best_match"])
for d in csv.DictReader(open(docs_csv, encoding="utf-8")):
    raw = (docs_csv.parent / d["text_file"]).read_text(encoding="utf-8", errors="replace")
    text = re.sub(r"(\w)-\s*\n\s*(\w)", r"\1\2", raw)
    text = re.sub(r"[ \t\r\f\v]+", " ", re.sub(r"\s*\n\s*", "\n", text))
    flat = text.replace("\n", " ")
    first_section = FIRST_SECTION.search(text)
    hits = []
    for m in NUM.finditer(flat):
        sfs = m.group("sfs")
        pre = m.group("pre") or ""
        if (SKIPPRE.search(pre) or not re.search(LAWWORD + r"\b", pre.split()[-1] if pre.split() else "", re.I)
                and not re.search(r"\b" + LAWWORD + r"\b[^()]{0,90}$", pre, re.I)):
            continue
        # name start: the last law word in pre
        lw = list(re.finditer(r"[\wåäöÅÄÖ\-]*" + LAWWORD + r"\b", pre, re.I))
        name_start = m.start("pre") + lw[-1].start() if lw else m.start()
        compound = re.search(r"\b\w+-\s+(?:och|eller)\s+$", flat[max(0, name_start - 80):name_start], re.I)
        title_start = max(0, name_start - 80) + compound.start() if compound else name_start
        best = title_mismatch(sfs, flat[title_start:m.start("sfs") - 1], flat[m.end():m.end() + 500])
        hits.append((name_start, m.end(), sfs, best, None))
    for m in SFS_LIST.finditer(flat):
        for i, n in enumerate(re.finditer(SFS_NUMBER, m.group())):
            a = m.start() + n.start()
            hits.append((m.start() if i == 0 else a, m.start() + n.end(), n.group(), "", None))
    # Number-only rows are safe to read in a list explicitly headed SFS,
    # or an appendix expressly declared to list government-issued acts.
    government_appendix = GOVERNMENT_APPENDIX.search(text)
    headings = list(SFS_HEADING.finditer(text))
    if government_appendix:
        headings.append(government_appendix)
    for heading in headings:
        for m in LIST_ROW.finditer(text, heading.end()):
            a, b = m.span(1)
            if not any(old_a <= a < old_b for old_a, old_b, *_ in hits):
                hits.append((a, b, m.group(1), "", m.group().strip()))
    for m in NAMEDRE.finditer(flat):
        if re.match(r"\s*\(\d{4}:\d+\)", flat[m.end():m.end() + 14]):
            continue  # numbered form, already read
        hits.append((m.start(), m.end(), NAMED[m.group(1)], "", None))
    for a, b, sfs, best, list_context in sorted(hits, key=lambda hit: hit[:3]):
        pm = PARA.search(flat[max(0, a - 80):a])
        kap, par = (pm.group("kap"), pm.group("par")) if pm else (None, None)
        start = max(0, a - 80) + pm.start() if pm else a
        verdict, k, extra = check(sfs, kap, par)
        if best:
            verdict = "title_mismatch"
        sent = list_context or sentence(flat, start, b)
        ingress = (first_section is not None and b <= first_section.start()
                   and LEGAL_BASIS.search(sent) and ISSUING.search(sent))
        ctx = "hist" if HIST.search(sent) or ingress else "live"
        if list_context and government_appendix and a >= government_appendix.end():
            # The list expressly makes the acts applicable. Words such as
            # "övergångsbestämmelser" in a listed act's title aren't context.
            ctx = "live"
        act = idx.get(k) or {}
        w.writerow([d["reg"], d["text_kind"], d["version_note"], a, flat[start:b], sfs, kap or "", par or "", verdict,
                    k, act.get("module", ""), act.get("ci", ""), "" if extra is None else extra, ctx, sent[:600],
                    d["source_url"], best])
