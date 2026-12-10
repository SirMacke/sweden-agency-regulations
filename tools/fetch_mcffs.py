#!/usr/bin/env python3
"""Fetch Myndigheten för civilt försvar's current regulations."""
from pathlib import Path
import runpy, re, csv
from datetime import date
shared = runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch, links = shared['Fetch'], shared['links']
COLL = 'MCFFS'
LIST = 'https://www.mcf.se/sv/regler/om-regler/'
def main():
    f=Fetch(COLL); rows=[]; failures=[]; excluded=[]
    url=next(u for u,l in links(f.get(LIST,'list.html').decode(),LIST) if l=='Gällande regler')
    entries={}
    page=f.get(url,'gallande.html').decode()
    last=max(int(l) for u,l in links(page,url) if 'selectedpage=' in u and l.isdigit())
    for i in range(1,last+1):
        page=f.get(url if i==1 else url+'?selectedpage='+str(i),'gallande.html' if i==1 else f'gallande-{i}.html').decode()
        for card in page.split('<div class="constitution-list-card">')[1:]:
            ls=list(links(card,url)); detail,title=next((u,l) for u,l in ls if 'Status:' in l)
            pdf=next(u for u,l in ls if l.startswith('Ladda ner'))
            reg=re.match(r'[^ ]+ \d{4}:\d+',title).group()
            entries[reg]=(detail,title.split(' Status:')[0],pdf)
    print('list',len(entries),flush=True)
    amends={}
    for reg,(detail,title,pdf) in entries.items():
        if 'om ändring' not in title.lower(): continue
        t=f.pdf(pdf,reg.replace(' ','-').replace(':','-')+'.pdf')
        targets=re.findall(r'(?:MCFFS|MSBFS|SRVFS|SÄIFS|KBMFS) \d{4}:\d+',title[len(reg):])
        if not targets:
            targets=[r for r in entries if r!=reg and r in t]
        for r in targets:
            amends.setdefault(r,[]).append((reg,t))
    for reg,(detail,title,pdf) in entries.items():
        tt=title[len(reg):].lower().strip()
        if 'om upphävande' in tt or 'om ändring' in tt or tt.startswith(('allmänna råd','upphävande')) or reg in ('MCFFS 2026:14','MSBFS 2020:8'):
            excluded.append(reg); continue
        fn=reg.replace(' ','-').replace(':','-')
        try:
            text=f.pdf(pdf,fn+'-base.pdf')
            if len(text.strip())<200: raise ValueError('empty or scanned PDF')
            arr=amends.get(reg,[])
            for a,t in arr: text+='\n=== AMENDMENT '+a+' ===\n'+t
            (f.txt/(fn+'.txt')).write_text(text)
            rows.append([reg,title,'txt/'+fn+'.txt','base+amendments' if arr else 'base-only','listed amendments: '+', '.join(a for a,t in arr) if arr else 'no specific amendments on current list' + ('; MSBFS 2009:1 changes agency name' if int(reg.split()[1].split(':')[0])<2009 else ''),detail,date.today().isoformat()]); f.save(rows)
            print(reg,len(text),flush=True)
        except Exception as e:
            if 'robots.txt disallows' in str(e) or getattr(e,'code',0) in (401,403,429): raise
            print('FAIL',reg,repr(e),flush=True); failures.append((reg,str(e)))
    print('EXCLUDED',excluded,'FAILURES',failures,flush=True)
if __name__ == '__main__': main()
