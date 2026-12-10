#!/usr/bin/env python3
"""Fetch Kemikalieinspektionen's current regulations."""
from pathlib import Path
import runpy, re, csv
from datetime import date
shared = runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch, links = shared['Fetch'], shared['links']
COLL = 'KIFS'
LIST = 'https://www.kemi.se/lagar-och-regler/lagstiftningar-inom-kemikalieomradet/kemikalieinspektionens-foreskrifter-kifs'
def main():
    f=Fetch(COLL); rows=[]
    listing=f.get(LIST,'list.html').decode()
    for u,l in dict(links(listing,LIST)).items():
        if not re.fullmatch(r'KIFS \d{4}:\d+',l): continue
        fn=l.replace(' ','-').replace(':','-')
        p=f.get(u,fn+'.html').decode()
        pdfs=list(links(p,u))
        cons, label=next((v,t) for v,t in pdfs if '.pdf' in v.lower() and t.startswith(l) and 'konsoliderad' in t)
        title=next(t.split(' (PDF')[0].split(' pdf,')[0] for v,t in pdfs if '.pdf' in v.lower() and l in t and t.startswith('Kemikalieinspektionens'))
        text=f.pdf(cons,fn+'-cons.pdf')
        (f.txt/(fn+'.txt')).write_text(text)
        rows.append([l,title,'txt/'+fn+'.txt','consolidated',label.split(' (PDF')[0],u,date.today().isoformat()])
        f.save(rows)
        print(l,label,flush=True)
if __name__ == '__main__': main()
