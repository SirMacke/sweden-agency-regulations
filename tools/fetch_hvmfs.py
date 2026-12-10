#!/usr/bin/env python3
"""Fetch Havs- och vattenmyndigheten's current regulations."""
from pathlib import Path
import runpy, re, csv
from datetime import date
shared = runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch, links = shared['Fetch'], shared['links']
COLL = 'HVMFS'
LIST = 'https://www.havochvatten.se/vagledning-foreskrifter-och-lagar/foreskrifter.html'
def main():
    f=Fetch(COLL); rows=[]; failures=[]; excluded=[]
    listing=f.get(LIST,'list.html').decode()
    for u,title in dict(links(listing,LIST)).items():
        if '/register-' not in u or title.startswith('Upphävande'): continue
        num=re.search(r'(HVMFS|FIFS) \d{4}:\d+',title)
        if not num: continue
        reg=num.group(); fn=reg.replace(' ','-').replace(':','-')
        try:
            page=f.get(u,fn+'.html').decode()
            pdfs=[(v,l) for v,l in links(page,u) if '.pdf' in v.lower()]
            cons=[(v,l) for v,l in pdfs if 'konsoliderad utgåva' in l.lower()]
            base=[(v,l) for v,l in pdfs if 'ursprunglig utgåva' in l.lower() or l.startswith(reg+' pdf,')]
            amends=[(re.match(r'(?:FIFS|HVMFS) \d{4}:\d+',l).group(),v) for v,l in pdfs if re.match(r'(?:FIFS|HVMFS) \d{4}:\d+',l) and not l.startswith(reg+' pdf,')]
            if cons:
                text=f.pdf(cons[0][0],fn+'-cons.pdf'); kind='consolidated'; note='agency consolidated edition; latest listed amendment '+(amends[0][0] if amends else 'none')
            else:
                assert base, pdfs
                text=f.pdf(base[0][0],fn+'-base.pdf'); kind='base-only'; note='no amendments listed'
                for a,v in reversed(amends):
                    text+='\n=== AMENDMENT '+a+' ===\n'+f.pdf(v,a.replace(' ','-').replace(':','-')+'.pdf')
                if amends: kind='base+amendments'; note='latest listed amendment '+amends[0][0]
            if reg in ('HVMFS 2016:17','HVMFS 2013:27') and 'allmänna råd' in text[:1200].lower() and 'föreskrifter' not in text[:1200].lower().replace('författningssamling',''):
                excluded.append(reg); continue
            if len(text.strip())<200: raise ValueError('empty/scanned PDF')
            (f.txt/(fn+'.txt')).write_text(text)
            rows.append([reg,title,'txt/'+fn+'.txt',kind,note,u,date.today().isoformat()]); f.save(rows)
            print(reg,kind,len(text),flush=True)
        except Exception as e:
            if 'robots.txt disallows' in str(e) or getattr(e,'code',0) in (401,403,429): raise
            print('FAIL',reg,repr(e),flush=True); failures.append((reg,str(e)))
    print('EXCLUDED',excluded,'FAILURES',failures,flush=True)
if __name__ == '__main__': main()
