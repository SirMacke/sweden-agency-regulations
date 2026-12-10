#!/usr/bin/env python3
"""County 18 c § lists; official PDF text, or lagar as a text fallback only.
Run from any directory: .venv/bin/python -I tools/fetch_lst.py 01|12|14.
Downloads cached in work/_batch7 and work/LSTxx/raw. For lagar official URL discovery,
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
DATE = {"01":"2024-12-31", "12":"2025-12-31", "14":"2025-12-31"}
LAST = 0
ROBOTS = RobotFileParser()

LIST_PDF = {
    "01": HOST+"/download/18.4d4b5c5e193deb716c7ae917/1736948100143/01FS%202025-01.pdf",
    "12": HOST+"/download/18.3310b5dd19bfec8bd5d21963/1769768763748/Regelf%C3%B6rteckning%202026.pdf",
    "14": HOST+"/download/18.20bdd3211946e2c352323da3/1768920497162/F%C3%B6rteckning%20%C3%B6ver%20g%C3%A4llande%20f%C3%B6reskrifter%20beslutade%20av%20L%C3%A4nsstyrelsen%20i%20V%C3%A4stra%20G%C3%B6talands%20l%C3%A4n.pdf",
}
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
    extra=WORK/f"{code}-extra.json"
    if extra.exists(): paths.update(json.loads(extra.read_text()))
    return paths

def lagar(reg):
    ident=reg.lower().replace(" ","-").replace(":","-")
    path=f"corpus/region/county-regulations/{ident}.md"
    cp=subprocess.run(["git","-C",str(ROOT/"work/_lagar"),"show",f"17d82d3:{path}"],capture_output=True,text=True)
    if cp.returncode: raise ValueError("lagar text unavailable")
    meta,body=cp.stdout.split("\n---\n",1)
    if len(body)<300 or "texten kan inte läsas" in body.lower() or "Författningen publiceras bara som pdf." in body:
        raise ValueError("lagar has no usable text")
    return body

def prepare(code):
    """Retrieve fixed, verified sources for this batch; cache the original documents."""
    WORK.mkdir(parents=True,exist_ok=True)
    ROBOTS.parse(get(HOST+"/robots.txt",WORK/"robots.txt",pdf=False,robots=False).decode().splitlines())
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
    prepare(code)
    out=ROOT/"work"/f"LST{code}"
    for sub in ["raw","txt"]: (out/sub).mkdir(parents=True,exist_ok=True)
    bases,am=base_rows(code)
    paths=urls(code,bases,am)
    docs=[]; gaps=[]; allrows=[]; fetched=[]
    def read(r):
        if r not in paths: raise ValueError("official URL not located")
        u,title=paths[r]; fn=r.replace(" ","-").replace(":","-")
        pdf=out/"raw"/(fn+".pdf")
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
