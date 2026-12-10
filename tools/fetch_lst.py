#!/usr/bin/env python3
"""County 18 c § lists; official PDF text, or lagar as a text fallback only.
Run from any directory: .venv/bin/python -I tools/fetch_lst.py 01|03|04|06|07|08|10|12|13|14|17|20|21|22|23|24|25.
Downloads cached in work/_batch7, work/_batch8, work/_batch9 or work/_batch10 and work/LSTxx/raw. For lagar official URL discovery,
prepare work/_lagar at 17d82d3 as in docs/phase2-lagar-brief.md.
Static HTML, including pre-rendered file-share state, supplies URLs; no private API.
"""
import csv
import html
import io
import json
import re
import subprocess
import sys
import time
from collections import defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
from urllib.request import Request, urlopen
from urllib.robotparser import RobotFileParser
from zipfile import ZipFile
from xml.etree import ElementTree as ET
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / "work" / "_batch7"
HOST = "https://www.lansstyrelsen.se"
UA = "Mozilla/5.0 (compatible; research-crawler/0.1)"
COLS = "reg,title,text_file,text_kind,version_note,source_url,retrieved".split(",")
INDEX = re.compile(r"(?m)^(\d{2}FS \d{4}:\d+)[ \t]*(\(ändringsförfattning\))?[^\n]*")
DATE = {"01":"2024-12-31", "12":"2025-12-31", "14":"2025-12-31", "03":"undated (posted 2025-02-06)", "04":"2025-12-31", "06":"2019-12-31", "07":"2025-12-31", "08":"2025-12-31", "10":"2025-12-31", "13":"2020-12-31", "17":"2026-01-01", "21":"2026-01-01", "22":"2024-12-31", "24":"2025-12-31"}
LAST = 0
ROBOTS = RobotFileParser()

LIST_PDF = {
    '21': HOST+'/download/18.3310b5dd19bfec8bd5d15abf/1769686179177/21FS%202026-1%20F%C3%B6rteckning.pdf',
    '22': HOST+'/download/18.4c443e4619540d2095a6a39/1740661731069/Sammanst%C3%A4llning%20av%20f%C3%B6reskrifter%20och%20allm%C3%A4nna%20r%C3%A5d%20beslutade%20av%20L%C3%A4nsstyrelsen%20V%C3%A4sternorrland%202025.pdf',
    '24': HOST+'/download/18.401e36fd19f96fb458a89b59/1785847855248/F%C3%B6rteckning%20%C3%B6ver%20g%C3%A4llande%20f%C3%B6reskrifter%20och%20allm%C3%A4nna%20r%C3%A5d.pdf',
    '13': HOST+'/download/18.2b1344c417a75f02ce03270e/1630501563639/13_FS_2021_2.pdf',
    '17': HOST+'/download/18.71f0a24319bedd8ba5a42807/1769675681292/Samlad%20f%C3%B6rteckning%20f%C3%B6rfattningssamling%2020260101.pdf',
    '03': HOST+'/download/18.5069148016f1ab4b8a31f654/1738846198422/F%C3%B6rteckning%20%C3%B6ver%20g%C3%A4llande%20f%C3%B6reskrifter.pdf',
    '04': HOST+'/download/18.8a2d3da19bf0cc568b213b2/1769504968129/04FS%202026-2%20F%C3%B6rteckning%20%C3%B6ver%20f%C3%B6reskrifter%20och%20allm%C3%A4nna%20r%C3%A5d%20utf%C3%A4rdade%20av%20L%C3%A4nsstyrelsen%20i%20S%C3%B6dermanlands%20l%C3%A4n%20och%20som%20g%C3%A4ller%20den%2031%20december%202025.pdf',
    '06': HOST+'/download/18.4a4eb7416faedec125b02b/1579871762878/L%C3%A4nsstyrelsen%20i%20J%C3%B6nk%C3%B6pings%20l%C3%A4ns%20f%C3%B6rteckning%20%C3%B6ver%20g%C3%A4llande%20f%C3%B6rfattningar%20beslutade%20av%20L%C3%A4nsstyrelsen%20till%20och%20med%20den%2031%20december%202019%2006%20FS%202020.2%20.pdf',
    '08': HOST+'/download/18.3dd45f8719c47a47e8223802/1770994485406/Regelf%C3%B6rteckning%20fr%C3%A5n%20den%2031%20december%202025.pdf',

    "01": HOST+"/download/18.4d4b5c5e193deb716c7ae917/1736948100143/01FS%202025-01.pdf",
    "12": HOST+"/download/18.3310b5dd19bfec8bd5d21963/1769768763748/Regelf%C3%B6rteckning%202026.pdf",
    "14": HOST+"/download/18.20bdd3211946e2c352323da3/1768920497162/F%C3%B6rteckning%20%C3%B6ver%20g%C3%A4llande%20f%C3%B6reskrifter%20beslutade%20av%20L%C3%A4nsstyrelsen%20i%20V%C3%A4stra%20G%C3%B6talands%20l%C3%A4n.pdf",
}
LIST10 = HOST+"/blekinge/om-oss/om-lansstyrelsen-blekinge/lanets-forfattningssamling/regelforteckning.html"
LIST07 = HOST+"/kronoberg/om-oss/om-lansstyrelsen-i-kronobergs-lan/lanets-forfattningssamling/regelforteckning.html"
XLSX = HOST+"/download/18.3cbd77a19f96d2923420bd0/1794901814107/Register%20%C3%B6ver%20V%C3%A4stra%20G%C3%B6talands%20l%C3%A4ns%20f%C3%B6rfattningssamling.xlsx"
ARCHIVE14=HOST+"/vastra-gotaland/om-oss/om-lansstyrelsen-vastra-gotaland/forfattningar/lanets-forfattningssamling-1922-2019.html"

def get(url, dest, pdf=True, robots=True):
    global LAST
    if dest.exists():
        return dest.read_bytes()
    if urlsplit(url).netloc != urlsplit(HOST).netloc or (robots and not ROBOTS.can_fetch(UA, url)):
        raise ValueError("URL not allowed by robots or unknown host")
    time.sleep(max(0,1.1-(time.monotonic()-LAST)))
    try:
        with urlopen(Request(url,headers={"User-Agent":UA}),timeout=30) as r:
            b=r.read()
    finally:
        LAST=time.monotonic()
    if pdf and not b.startswith(b"%PDF"):
        raise ValueError("not PDF")
    dest.write_bytes(b)
    return b

def plain(text):
    return re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",text))).strip()

def extract(data):
    return "\n".join(p.extract_text() or "" for p in PdfReader(io.BytesIO(data)).pages)

def num(s):
    return re.sub(r"(?<=:)0+(?=\d)", "",s)

def base_rows(code):
    text=(WORK/f"{code}FS-forteckning.txt").read_text()
    bases={}
    am=defaultdict(set)
    if code=="01":
        text=text[text.index("Förteckning i kronologisk ordning"):text.rindex("Förteckning i sökordsordning")]
        pat=r"(?m)^\s*(\d{4}-\d{2}-\d{2})([^\n]*)\n\s*(01FS)([^\n]*)\n\s*(\d{4}):(\d+)([^\n]*)"
        matches=list(re.finditer(pat,text))
        last=None
        for i,m in enumerate(matches):
            r=f"01FS {m[5]}:{int(m[6])}"
            if any(m[k].strip() for k in (2,4,7)):
                if last: am[last].add(r)
                continue
            title=plain(text[m.end():matches[i+1].start() if i+1<len(matches) else len(text)])
            bases[r]=title[:200]
            last=r
        # The published list contains a few fully repealed bases; omit if register explicitly says so.
        for r in ("01FS 2021:36","01FS 2006:216","01FS 2011:4"):
            bases.pop(r,None)
    elif code=="12":
        for m in re.finditer(r"(?m)^\s*(\d{2}FS \d{4}:\d+)([^\n]*)\n([^\n]+)",text):
            r=num(m[1]); bases.setdefault(r,plain(m[3]))
            am[r].update(num(n) for n in re.findall(r"\d{2}FS \d{4}:\d+",m[2]))
    elif code=="03":
        # Table: one parenthesized FS per base, amendments in the right column.
        matches=list(re.finditer(r"\(03FS\s+(\d{4}):\s*(\d+)\)", text))
        for i,m in enumerate(matches):
            r=f"03FS {m[1]}:{int(m[2])}"
            block=text[m.end():matches[i+1].start() if i+1<len(matches) else len(text)]
            bases[r]=plain(block)[:200]
            am[r].update(num(a) for a in re.findall(r"Ändrade genom\s+(03FS \d{4}:\d+)",block))
            if r=="03FS 1992:9": am[r].add("03FS 1993:7")
        bases.pop("03FS 2020:4",None)  # explicitly superseded
        for m in re.finditer(r"Kungörelse \((\d{4} B nr\. \d+)\) ([^\n]+)",text):
            bases["CLK "+m[1]]=m[2]
    elif code=="04":
        text=text[text.index("Kronologisk förteckning"):text.rindex("Sökordsförteckning")]
        matches=list(re.finditer(r"(?m)^\s*\d{4}-\d{2}-\d{2}\s+04FS\s+(\d{4}):\s*(\d+)\s*",text))
        for i,m in enumerate(matches):
            r=f"04FS {m[1]}:{int(m[2])}"
            block=text[m.end():matches[i+1].start() if i+1<len(matches) else len(text)]
            title=plain(block)
            # The separately maintained nature register is outside this sample;
            # retain expressly listed water-protection rules as in batch 7.
            if re.search(r"naturreservat|naturvårdsområde|fågel-?\s*skyddsområde|säl-?\s*skyddsområde|strandskydd|naturminne",title,re.I) and not re.search(r"vattenskydd|grundvatten",title,re.I): continue
            bases[r]=title[:200]
            am[r].update(num(a) for a in re.findall(r"04FS\s+\d{4}:\d+",block))
    elif code=="06":
        # Latest located list is from 2019; no current status inferred from it.
        # Table has older kungörelser, Dnr-only decisions and Ö-series identifiers.
        pat=r"(?P<reg>06FS\s+\d{4}(?:\s+Ö)?:\s*\d+|F LK\s+\d{4}:\d+|\d{4}-\d{4}-\d{2}\s*\(R-län\))\s+(?:Saknr [^\n]+\s+)?(?:\d{4}-\d{2}-\d{2})"
        matches=[m for m in re.finditer(pat,text) if not text[max(0,m.start()-4):m.start()].strip().endswith(";")]
        for i,m in enumerate(matches):
            r=num(re.sub(r"\s+"," ",m['reg']))
            block=text[m.end():matches[i+1].start() if i+1<len(matches) else len(text)]
            if r=="06FS 2011:31": continue  # separately registered strandskydd
            bases[r]=plain(block)[:200]
            am[r].update(num(re.sub(r"\s+"," ",a)) for a in re.findall(r"06FS\s+\d{4}(?:\s+Ö)?:\s*\d+",block) if num(re.sub(r"\s+"," ",a))!=r and not a.endswith("2020:2"))
        for r in set().union(*am.values()): bases.pop(r,None)
    elif code in {"07","10"}:
        matches=list(re.finditer(rf"(?m)^(Ändring )?({code}FS \d{{4}}:\d+)\s*$",text))
        last=None
        for i,m in enumerate(matches):
            r=num(m[2]); block=text[m.end():matches[i+1].start() if i+1<len(matches) else len(text)]
            if m[1]: am[last].add(r)
            else: last=r; bases[r]=plain(block).split("Bemyndigande:")[0][:200]
        if code=="10":
            # Boating ban under MB 7:30 specifically within Mörrumsån strandskyddsområde.
            bases.pop("10FS 2014:1",None)
    elif code=="13":
        # The latest located list is stale (2020); retain only in-scope historical inventory.
        text=text[text.index("Löpnummer Namn"):]
        matches=list(re.finditer(r"(?m)^13 *FS *([0-9]{4}): *([0-9]+)\s*",text))
        for i,m in enumerate(matches):
            r=f"13FS {m[1]}:{int(m[2])}"
            title=plain(text[m.end():matches[i+1].start() if i+1<len(matches) else len(text)])
            if re.search(r"naturreservat|naturvårdsområde|naturminne|fågelskydd|strandskydd|biotopskydd|djur- och växtskydd|kulturreservat|fridlysning",title,re.I): continue
            if re.search(r"^(upphävande|om upphävande|återkallande)|vattenskyddsområde upphävande",title,re.I): continue
            bases[r]=title[:200]
        # Explicit amendments are separate published entries where base designation is not stated;
        # no current wording claims are made against this old list.
    elif code=="17":
        text=text[text.index("När ändring skett"):text.rindex("Sökordsregister")]
        matches=list(re.finditer(r"(?m)^\d{4}-\d{2}-\d{2} *\n17 FS *\n(\d{4}):(\d+) *",text))
        amendments={
            "1989:16":["1993:12","1993:25","1995:22","1996:14","2013:32","2019:11"],
            "1997:27":["1997:49"], "2012:19":["2012:25"],
            "2012:20":["2012:26"], "2012:21":["2012:27"],
            "2013:5":["2015:5"], "2018:7":["2019:8"], "2018:16":["2020:12"],
            "2018:17":["2020:13"], "2018:18":["2020:14"],
        }
        modified={a for v in amendments.values() for a in v}
        for i,m in enumerate(matches):
            n=f"{m[1]}:{int(m[2])}"; r=f"17FS {n}"
            title=plain(text[m.end():matches[i+1].start() if i+1<len(matches) else len(text)])
            if n in modified: continue
            if re.search(r"naturreservat|fågelskydd|strandskydd|djurskyddsområde|fridlysning",title,re.I): continue
            bases[r]=title[:200]
            am[r].update("17FS "+a for a in amendments.get(n,[]))
        # Printed 2026:8/11 explicitly end these bases on 16/24 November 2026.
        for r in ("17FS 1992:1","17FS 2024:26"): bases.pop(r,None)
    elif code=="21":
        # Nature sections precede the water-protection section and follow Sjötrafik.
        text=text[text.index("Vattenskyddsområden \n"):text.index("Strandskydd \n")]
        matches=list(re.finditer(r"(?m)^(21FS|XLK) *([0-9]{4}):([0-9]+) *$",text))
        for i,m in enumerate(matches):
            r=f"{m[1]} {m[2]}:{int(m[3])}"
            block=plain(text[m.end():matches[i+1].start() if i+1<len(matches) else len(text)])
            bases[r]=block.split("Bemyndigande:")[0][:200]
        for a,b in [("2016:14","1999:35"),("2016:7","2005:63")]:
            bases.pop("21FS "+a,None); am["21FS "+b].add("21FS "+a)
        # 2010:8 has its own new speed restriction as well as a partial repeal.
        am["21FS 1999:35"].add("21FS 2010:8")
        # 21FS 2021:5 expressly repeals the earlier Baggsundet rule.
        bases.pop("21FS 2011:9",None)
    elif code=="22":
        text=text.split("Kronologisk förteckning",1)[1].split("\nSökordsregister ",1)[0]
        matches=list(re.finditer(r"(?m)^\d{4}-\d{2}-\d{2},\s*([^\n]+)",text))
        last=None
        for i,m in enumerate(matches):
            r=m[1].strip().replace("22 FS ","22FS ")
            block=text[m.end():matches[i+1].start() if i+1<len(matches) else len(text)]
            block=re.sub(r"Länsstyrelsen Västernorrland Rapport\s+2025-02-27\s+\d+ \(46\)\s+1591-2025", "",block)
            title=plain(block)
            if re.match(r"(?:Ändring(?:$| )|Ändrad|Rättelse|Minskning av förbudsområdet|2 § ändrad|Skyddsområde och skyddsföreskrifter upphävda|Föreskrift om ändring i)",title,re.I):
                if last and last!=r: am[last].add(r)
                continue
            if re.search(r"Sökord[.:]\s*(?:Fornminne|Allmänna råd)",title,re.I): continue
            last=r; bases[r]=title.split("Sökord:")[0][:200]
            am[r].update(num(a.replace("22 FS ","22FS ")) for a in re.findall(r"22 FS \d{4}:\d+(?=\s+Rättelse)",block) if a.replace("22 FS ","22FS ")!=r)
        # The register lists these as both bases and modifications of older rules.
        # The two 2022 amendments are both to the 2021 water-quality base.
        am["22FS 2021:5"].update(["22FS 2022:2","22FS 2022:7"])
        # Printed 22FS 2026:1 ends this water-protection rule on 16 April 2026.
        bases.pop("22FS 1981:5",None)
        # 22FS 2012:5 expressly ended on 31 October 2014 (PDF and lagar text).
        bases.pop("22FS 2012:5",None)
    elif code=="24":
        text=text[text.index("Beslutsdag "):]
        matches=list(re.finditer(r"(?m)^(24FS|ACLK)\s+(\d{4}):\s*(\d+) *$",text))
        for i,m in enumerate(matches):
            r=f"{m[1]} {m[2]}:{int(m[3])}"
            title=plain(text[m.end():matches[i+1].start() if i+1<len(matches) else len(text)])
            if re.search(r"^(?:Föreskrifter om kulturreservat|Föreskrifter om (?:utvidgat )?strandskydd|Beslut om utvidgat strandskydd|Föreskrifter om delvis upphävande)",title,re.I): continue
            # Terrängkörningsförbud under terrängkörningsförordningen remains in scope.
            bases[r]=title[:200]
        for a,b in [("1994:6","24FS 1985:18"),("2006:65","24FS 2006:64"),("2023:19","24FS 2003:262")]:
            bases.pop("24FS "+a,None); am[b].add("24FS "+a)
        am["ACLK 1953:26"].add("24FS 1994:7")
    elif code=="08":
        matches=list(re.finditer(r"(?m)^(08FS \d{4}:\s*\d+|KLAK \d{4}(?: [AB])? nr \d+)[ \t]*(?:\((ändrings\w+)\))?[^\n]*",text))
        last=None
        for i,m in enumerate(matches):
            r=num(m[1].replace(": ",":")); block=text[m.end():matches[i+1].start() if i+1<len(matches) else len(text)]
            if m[2]: am[last].add(r); continue
            if r=="08FS 2025:8": am["08FS 2021:11"].add(r); continue
            last=r; bases[r]=plain(block).split("Bemyndigande:")[0][:200]
    else:
        matches=list(INDEX.finditer(text))
        last=None
        for i,m in enumerate(matches):
            r=num(m[1])
            if m[2]:
                if last: am[last].add(r)
            else:
                last=r
                title=plain(text[m.end():matches[i+1].start() if i+1<len(matches) else len(text)])
                bases[r]=title.split("Bemyndigande:")[0][:200]
        # Amendments may also be repeated as chronological entries in the list.
        for r in set().union(*am.values()): bases.pop(r,None)
    return bases,am

def xlsx_rows():
    ns={"m":"http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    with ZipFile(WORK/"14FS-register.xlsx") as z:
        ss=["".join(x.itertext()) for x in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("m:si",ns)]
        for row in ET.fromstring(z.read("xl/worksheets/sheet1.xml")).findall(".//m:row",ns)[1:]:
            yield {re.sub(r"\d+","",c.attrib["r"]):ss[int(c.findtext("m:v",namespaces=ns))] if c.get("t")=="s" else c.findtext("m:v",namespaces=ns) for c in row.findall("m:c",ns)}

def urls(code,bases,am):
    paths={}
    manifest=json.loads((WORK/"lagar-manifest.json").read_text())["entries"]
    for entry in manifest:
        n=entry["number"]
        if n.startswith(code+"FS") and entry["files"]:
            paths[n]=(entry["files"][0]["url"],"")
    if code in {"03","04","06","07","08","10","13","17","21","22","24"}:
        # Exact designations in official filenames; only unique matches.
        links=defaultdict(set)
        for link in re.findall(r'"((?:https://www\.lansstyrelsen\.se)?/download/[^"<>]+?\.pdf)"',(WORK/f"{code}FS.html").read_text(),re.I):
            link=urljoin(HOST,html.unescape(link)); name=unquote(link.rsplit("/",1)[-1])
            m=re.search(rf"(?:^|\b){code}\s*FS\s*(\d{{4}})\s*[-:._ ]\s*0*(\d+)\b",name,re.I)
            if not m: m=re.match(r"^(\d{4})[-:._ ]0*(\d+)\b",name)
            if m: links[f"{code}FS {m[1]}:{int(m[2])}"].add(link)
        for r,links_for_r in links.items():
            if len(links_for_r)==1: paths[r]=(next(iter(links_for_r)),"")
    if code=="14":
        def norm_name(name):
            return re.sub(r"^(\d{4}-)0+(?=\d)",r"\1",name).casefold().replace(" m fl ", " med flera ")
        files=defaultdict(set)
        for name in ["14FS.html","14FS-archive.html"]:
            t=(WORK/name).read_text()
            for link in re.findall(r'["]((?:https://www\.lansstyrelsen\.se)?\/download\/[^"<>]+?\.pdf)["]',t,re.I):
                link=urljoin(HOST,html.unescape(link))
                key=unquote(link.rsplit("/",1)[-1])[:-4]
                files[norm_name(key)].add(link)
        rows=list(xlsx_rows())
        for row in rows:
            reg=row.get("C")
            nm=row.get("D")
            if not reg or not nm: continue
            title=row.get("E") or nm
            if reg in bases: bases[reg]=title
            # The register is newer than the annual list. Remove a base only with an explicit past expiry date.
            if reg in bases and row.get("J"):
                from datetime import timedelta
                raw_date=str(row["J"])
                try:
                    expiry=date(1899,12,30)+timedelta(days=int(raw_date)) if raw_date.isdigit() else date.fromisoformat(raw_date)
                except ValueError:
                    expiry=None
                if expiry and expiry <= date.today():
                    bases.pop(reg)
            # Current XLSX links by exact file name, never infer prefix from the year alone.
            if len(files[norm_name(nm)])==1:
                paths[reg]=(next(iter(files[norm_name(nm)])),title)
    if code=="17":
        # The two multi-file publications use multiple explicit links for the same designation.
        for r, parts in county17_parts().items(): paths[r]=(parts[0],"")
        for r,(u,_) in list(paths.items()):
            if "register" in unquote(u).lower() or "innehållsförteckning" in unquote(u).lower(): paths.pop(r)
    extra=WORK/f"{code}-extra.json"
    if extra.exists(): paths.update(json.loads(extra.read_text()))
    return paths

def county17_parts():
    links=set(re.findall(r'"(/download/[^"<>]+?\.pdf)"',(WORK/"17FS.html").read_text(),re.I))
    result={}
    for reg,stem in [("17FS 1989:16","1989-16 del "),("17FS 2019:11","2019-11 (Ändringar till ")]:
        parts=sorted((urljoin(HOST,html.unescape(u)) for u in links if unquote(u.rsplit("/",1)[-1]).startswith(stem)),
                     key=lambda u: (len(unquote(u.rsplit("/",1)[-1]).split(" del ")[-1].split()[0].rstrip(").pdf")),u))
        if parts: result[reg]=parts
    return result

def lagar(reg):
    ident=reg.lower().replace(" ","-").replace(":","-")
    path=f"corpus/region/county-regulations/{ident}.md"
    cp=subprocess.run(["git","-C",str(ROOT/"work/_lagar"),"show",f"17d82d3:{path}"],capture_output=True,text=True)
    if cp.returncode: raise ValueError("lagar text unavailable")
    meta,body=cp.stdout.split("\n---\n",1)
    if reg.startswith("17FS") and re.search(r"^# (?:Samlad innehållsförteckning|Löpande register)",body,re.M|re.I):
        raise ValueError("lagar metadata is a register, not the regulation")
    if len(body)<300 or "texten kan inte läsas" in body.lower() or "Författningen publiceras bara som pdf." in body:
        raise ValueError("lagar has no usable text")
    return body

def prepare(code):
    """Retrieve fixed, verified sources for this batch; cache the original documents."""
    WORK.mkdir(parents=True,exist_ok=True)
    ROBOTS.parse(get(HOST+"/robots.txt",WORK/"robots.txt",pdf=False,robots=False).decode().splitlines())
    if code in {"07","10"}:
        lst=WORK/f"{code}FS-forteckning.html"
        content=get(LIST07 if code=="07" else LIST10,lst,pdf=False).decode()
        content=re.sub(r"<script\b.*?</script>","",content,flags=re.S)
        content=html.unescape(re.sub(r"<[^>]+>","\n",content))
        lst.with_suffix(".txt").write_text("\n".join(x.strip() for x in content.splitlines() if x.strip()))
    else:
        lst=WORK/f"{code}FS-forteckning.pdf"
        content=get(LIST_PDF[code],lst)
        lst.with_suffix(".txt").write_text(extract(content))
    inventory=list(csv.DictReader((ROOT/"data/inventory.csv").open()))
    landing=next(r["url"] for r in inventory if r["prefix"]==code+"FS")
    get(landing,WORK/f"{code}FS.html",pdf=False)
    if code=="14":
        get(ARCHIVE14,WORK/"14FS-archive.html",pdf=False)
        get(XLSX,WORK/"14FS-register.xlsx",pdf=False)
    if not (WORK/"lagar-manifest.json").exists():
        manifest=subprocess.check_output(["git","-C",str(ROOT/"work/_lagar"),"show","17d82d3:sources/county-pdf-manifest.json"])
        (WORK/"lagar-manifest.json").write_bytes(manifest)
    if code=="01":
        # This document had no PDF assigned in the manifest, but is linked by the 2024 detail page.
        url=HOST+"/download/18.707df2a018f9ec7c62149421/1717509242057/01FS%202024-20.pdf"
        (WORK/"01-extra.json").write_text(json.dumps({"01FS 2024:20":[url,"Föreskrifter och allmänna råd om åtgärder mot penningtvätt och finansiering av terrorism"]}))

def main(code):
    global WORK
    if code in {"03","04","06","07","08"}: WORK=ROOT/"work"/"_batch8"
    if code in {"10","13","17"}: WORK=ROOT/"work"/"_batch9"
    if code in {"20","21","22","23","24","25"}: WORK=ROOT/"work"/"_batch10"
    if code in {"20","23","25"}:
        WORK.mkdir(parents=True,exist_ok=True)
        ROBOTS.parse(get(HOST+"/robots.txt",WORK/"robots.txt",pdf=False,robots=False).decode().splitlines())
        inventory=list(csv.DictReader((ROOT/"data/inventory.csv").open()))
        landing=next(r["url"] for r in inventory if r["prefix"]==code+"FS")
        get(landing,WORK/f"{code}FS.html",pdf=False)
        out=ROOT/"work"/f"LST{code}"; out.mkdir(exist_ok=True)
        with (out/"gaps.csv").open("w",newline="") as f:
            w=csv.writer(f);w.writerow(["reg","reason","url_or_title"]);w.writerow(["","latest annual list not located; scope unknown",landing])
        print("Skipped: annual list not located")
        return
    prepare(code)
    out=ROOT/"work"/f"LST{code}"
    for sub in ["raw","txt"]: (out/sub).mkdir(parents=True,exist_ok=True)
    bases,am=base_rows(code)
    paths=urls(code,bases,am)
    docs=[]; gaps=[]; allrows=[]; fetched=[]
    parts17=county17_parts() if code=="17" else {}
    def read(r):
        if r not in paths: raise ValueError("official URL not located")
        u,title=paths[r]; fn=r.replace(" ","-").replace(":","-")
        pdf=out/"raw"/(fn+".pdf")
        if r in parts17:
            texts=[]
            for i,part in enumerate(parts17[r],1):
                b=get(part,out/"raw"/(fn+f"-part{i}.pdf"))
                t=extract(b)
                texts.append(t)
            if any(len(t.strip())<160 for t in texts): raise ValueError("one or more parts have no usable PDF text layer")
            return "\n".join(texts),False
        try:
            text=extract(get(u,pdf))
            if len(text.strip())<160: raise ValueError("no usable PDF text layer")
            return text,False
        except Exception as err:
            try: return lagar(r),True
            except Exception: raise err
    for r,title in bases.items():
        if re.search(r"^allmänna råd\b|^.*föreskrifter om upphävande\b",title,re.I):
            gaps.append((r,"scope exclusion",title));continue
        allrows.append((r,title,"; ".join(sorted(am[r])),paths.get(r,("",""))[0]))
        try:
            text,fb=read(r)
            parts=[text]; fallback=[r] if fb else []; missing=[]
            for a in sorted(am[r],key=lambda a:tuple(map(int,re.findall(r"\d+",a)[-2:]))):
                try:
                    at,afb=read(a);parts.append(f"\n=== AMENDMENT {a} ===\n"+at)
                    if afb:fallback.append(a)
                except Exception as e: missing.append(f"{a}: {e}")
            version=f"listed as at {DATE[code]}; "+("amendments listed: "+", ".join(sorted(am[r])) if am[r] else "no amendments listed")
            if missing: version+="; missing amendments: "+"; ".join(missing)
            if fallback:version="lagar 17d82d3, collected 2026-10-29/30; text fallback: "+", ".join(fallback)+"; "+version
            fn=r.replace(" ","-").replace(":","-")+".txt"
            (out/"txt"/fn).write_text("\n".join(parts))
            docs.append(dict(reg=r,title=title,text_file="txt/"+fn,text_kind="base+amendments" if am[r] else "base-only",version_note=version,source_url=paths[r][0],retrieved=date.today().isoformat()))
            print(r,"OK",version,flush=True)
        except Exception as e:
            gaps.append((r,str(e),paths.get(r,("",""))[0]))
            print(r,"GAP",str(e),flush=True)
        # Save incremental checkpoint after every base.
        with (out/"docs.csv").open("w",newline="") as f:
            w=csv.DictWriter(f,COLS);w.writeheader();w.writerows(docs)
        with (out/"gaps.csv").open("w",newline="") as f:
            w=csv.writer(f);w.writerow(["reg","reason","url_or_title"]);w.writerows(gaps)
    with (out/"list.csv").open("w",newline="") as f:
        w=csv.writer(f);w.writerow(["reg","title","amendments","pdf"]);w.writerows(allrows)
    print("listed",len(allrows),"scanned",len(docs),"gaps",len(gaps))
if __name__=="__main__":
    main(sys.argv[1])
