#!/usr/bin/env python3
"""Phase 2 batch 6: inspect official lists and import lagar text if needed."""
import runpy, csv, sys, re, json, subprocess
from pathlib import Path
from collections import Counter
from datetime import date
ROOT=Path(__file__).resolve().parents[1]
Fetch,links=(lambda x:(x['Fetch'],x['links']))(runpy.run_path(str(ROOT/'tools/fetch_afs.py')))
LAGAR=ROOT/'work/_lagar'
PREFIX={'RAFS':'RA-FS','SJOFS':'SJÖFS','AAFS':'ÅFS'}
SLUG={'RAFS':'ra-fs'}
INVENTORY={r['collection'] if 'collection' in r else list(r.values())[0]:r for r in csv.DictReader((ROOT/'data/inventory.csv').open())}

def probe(coll):
    f=Fetch(coll)
    row=INVENTORY[PREFIX.get(coll,coll)]
    u=next(v for v in row.values() if v.startswith('https://'))
    try:
        content=f.get(u,'list.html').decode(errors='replace')
        ls=list(links(content,u))
        for v,t in ls:
            if '.pdf' in v.lower() or re.search(r'författning|föreskrift|regelförteckning|gällande',t,re.I): print(t[:160],v,flush=True)
        print('LIST:',len(content),'links',len(ls))
    except Exception as e:
        print('FAILED:',str(e),flush=True)


def own_specs(coll,specs):
    f=Fetch(coll); u=INVENTORY[PREFIX.get(coll,coll)]['url']
    ls=list(links(f.get(u,'list.html').decode(errors='replace'),u)); rows=[]
    for reg,base,amends,title in specs:
        names=[base]+amends; parts=[]; urls=[]
        for num in names:
            url=next(v for v,t in ls if ((num in t) or (num.replace(" ","%20").replace(":","-") in v)) and '.pdf' in v.lower()); urls.append(url)
            fn=num.replace(' ','-').replace(':','-')+'.pdf'
            t=f.pdf(url,fn); parts.append(t if not parts else '=== AMENDMENT '+num+' ===\n'+t)
        fn=reg.replace(' ','-').replace(':','-')+'.txt'; (f.txt/fn).write_text('\n'.join(parts))
        rows.append([reg,title,'txt/'+fn,'base+amendments' if amends or base!=reg else 'base-only', 'printed '+', '.join(names),urls[0],date.today().isoformat()]); f.save(rows)
    return rows

if __name__=='__main__':
    if len(sys.argv)>1: probe(sys.argv[1])
    else:
        own_specs('VALFS',[('VALFS 2008:1','VALFS 2026:2',[],'Föreskrifter i anslutning till valförordningen'),('VALFS 2008:2','VALFS 2024:1',[],'Föreskrifter om val till Sametinget')])
