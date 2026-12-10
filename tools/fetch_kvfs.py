#!/usr/bin/env python3
"""Import selected agency series from the pinned local sparse lagar corpus.
Usage: python -I tools/fetch_kvfs.py [COLL] (default KVFS).
No network requests; official print checks are separate.
"""
import csv, json, re, sys, subprocess
from pathlib import Path
from collections import Counter
from datetime import date
ROOT = Path(__file__).resolve().parents[1]
LAGAR = ROOT/'work/_lagar'
FIELDS = ['reg','title','text_file','text_kind','version_note','source_url','retrieved']

def metadata(s):
    a, meta, body = s.split('---\n', 2)
    d = {k: json.loads(v) for k,v in (x.split(': ',1) for x in meta.splitlines() if ': ' in x)}
    return d, body

def main(coll='KVFS'):
    prefix = 'elsak-fs' if coll == 'ELSAKFS' else coll.lower()
    sha = subprocess.check_output(['git','-C',str(LAGAR),'rev-parse','HEAD'],text=True).strip()
    out = ROOT/'work'/coll
    (out/'txt').mkdir(parents=True,exist_ok=True)
    entries={e['number']:e for e in json.loads((LAGAR/'sources/agency-pdf-manifest.json').read_text())['entries']}
    rows=[]; gaps=[]; omitted=[]; unknown=[]; versions=[]
    for p in sorted((LAGAR/'corpus/agency/regulations').glob(prefix+'-*.md')):
        d,b=metadata(p.read_text()); reg=d['number']; title=d['title']; day=d['fetched_at'][:10]
        if reg in ('KVFS 2011:6','KVFS 2012:6','AFFS 2021:1','FFS 2019:2'):
            omitted.append(reg+' (explicitly repealed by KVFS 2025:5, KVFS 2020:2, AFFS 2025:1 or FFS 2025:3)'); continue
        if d['repealed'] and d['repealed'] <= date.today().isoformat() or d['in_force'] and d['in_force'] > date.today().isoformat():
            omitted.append(reg+' (repealed/future)'); continue
        if (coll=='FFS' and re.match(r'Förordning\b',title)) or reg in ('KOVFS 2019:2','NFS 2007:6') or re.search(r'\bupphävd\b|\bom upphävande av\b',title,re.I) or 'allmänna råd' in title.lower() and 'föreskrift' not in title.lower():
            omitted.append(reg+' (repeal/advice)'); continue
        if not d['in_force']: unknown.append(reg)
        t=b.partition('## Författningstext\n')[2].strip()
        if reg in ('NFS 2013:10','NFS 2018:3','NFS 2023:8'):
            gaps.append(reg+' (wrong PDF: amendment or commentary)');continue
        if not t or 'Texten är maskinläst (OCR)' in t[:400] or 'texten endast som pdf' in t[:400].lower() or 'textlager' in t[:250].lower() or len(t)<180:
            gaps.append(reg); continue
        # Remove only presentation metadata; preserve substantive words and order.
        m=re.match(r'Texten är hämtad ur pdf:en (.*?)\. Den tryckta författningssamlingen är den officiella versionen\.\s*',t,re.S)
        label=m.group(1) if m else ''
        if m: t=t[m.end():]
        t=t.replace('**','').replace('\\.','.').replace('\\\n','\n')
        kind='consolidated' if 'Version: Konsoliderad version' in b or re.search(r'(?i)konsoliderad (?:version|med)|ändrade genom|ändring införd',t[:700]) else 'base-only'
        files=entries.get(reg,{}).get('files',[])
        matching=[f for f in files if f['label']==label]
        if len(matching)!=1 and kind=='consolidated': matching=[f for f in files if re.search('konsolider|sammanställ',f['label']+' '+f['url'],re.I)]
        url=(matching or files or [{'url': d['source']}])[0]['url']
        note=f'lagar {sha[:7]}, collected {day}; {kind}'
        if d['amended_by']: note+='; listed amendments '+', '.join(d['amended_by'])
        if kind=='base-only' and d['amended_by']: versions.append(reg)
        if not d['in_force']: note+='; entry-into-force date unknown'
        fn=reg.replace(' ','-').replace(':','-')+'.txt'
        (out/'txt'/fn).write_text(t+'\n')
        rows.append(dict(zip(FIELDS,[reg,title,'txt/'+fn,kind,note,url,day])))
    with (out/'docs.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,FIELDS);w.writeheader();w.writerows(rows)
    old=(out/'REPORT.md').read_text() if (out/'REPORT.md').exists() else ''
    prior=old.splitlines()[-1] if old and ('Skipped' in old or 'skipped' in old) else ''
    (out/'REPORT.md').write_text(f'# {coll}\n- Text: lagar commit {sha}, individual collection dates in docs.csv; local metadata filter excludes known repealed/future acts and repeal/advice-only acts.\n- Prior own fetch: {prior or "listing unavailable or incomplete (see batch notes)."}\n- Text rows: {len(rows)}; {dict(Counter(r["text_kind"] for r in rows))}.\n- Gaps (no usable native text): {len(gaps)}: {", ".join(gaps) or "none"}.\n- Excluded: {len(omitted)} (known repealed/future or repeal/advice).\n- {len(unknown)} retained documents lack entry-into-force date; null repeal date is not independent proof of current status.\n- Base texts listing amendments not incorporated: {len(versions)}: {", ".join(versions) or "none"}.\n')
    print(coll,len(rows),len(gaps),len(unknown),len(versions))
if __name__=='__main__':main(sys.argv[1] if len(sys.argv)>1 else 'KVFS')
