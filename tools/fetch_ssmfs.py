#!/usr/bin/env python3
"""Fetch Strålsäkerhetsmyndigheten's current regulations."""
from pathlib import Path
import runpy, re, csv
from datetime import date
shared = runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch, links = shared['Fetch'], shared['links']
COLL = 'SSMFS'
LIST = 'https://www.stralsakerhetsmyndigheten.se/regler/foreskrifter/'
def main():
    f = Fetch(COLL)
    listing = f.get(LIST,'list.html').decode()
    rows, skipped, failures = [], [], []
    from html import unescape
    for tr in re.findall(r'<tr\b[^>]*>(.*?)</tr>',listing,re.S):
        base = next(((u,l) for u,l in links(tr,LIST) if re.fullmatch(r'SSMFS \d{4}:\d+', l)),None)
        if not base: continue
        url,reg=base
        title=' '.join(unescape(re.sub(r'<[^>]+>',' ',tr)).split()).removeprefix(reg).strip()
        if 'föreskrifter' not in title.lower() or 'upphävande' in title.lower():
            skipped.append((reg,title)); continue
        fn=reg.replace(' ','-').replace(':','-')
        try:
            page=f.get(url,fn+'.html').decode()
            pubs=[(u,l) for u,l in links(page,url) if '/contentassets/' in u and (re.match(r'SSMFS \d{4}:\d+',l) or reg in l and l.startswith('Strålsäkerhetsmyndighetens föreskrifter'))]
            pubs=[(u,l if re.match(r'SSMFS \d{4}:\d+',l) else reg+' '+l) for u,l in pubs]
            orig=[(u,l) for u,l in pubs if l.startswith(reg+' ') and 'konsoliderad' not in l.lower()]
            cons=[(u,l) for u,l in pubs if l.startswith(reg+' ') and 'konsoliderad' in l.lower()]
            amendments=[(re.match(r'SSMFS \d{4}:\d+',l).group(),u) for u,l in pubs if not l.startswith(reg+' ')]
            print(reg, 'orig',len(orig),'cons',len(cons),'amends',len(amendments),flush=True)
            if cons:
                text=f.pdf(cons[0][0],fn+'-cons.pdf'); kind='consolidated'; note='agency consolidated version; amendments on page: '+', '.join(a for a,u in amendments)
            else:
                assert orig, pubs
                text=f.pdf(orig[0][0],fn+'-base.pdf'); kind='base-only'; note='no amendments listed'
                for a,u in amendments:
                    text+='\n=== AMENDMENT '+a+' ===\n'+f.pdf(u,a.replace(' ','-').replace(':','-')+'.pdf')
                if amendments: kind='base+amendments'; note='listed amendments: '+', '.join(a for a,u in amendments)
            if len(text.strip()) < 250: raise ValueError('empty/scanned PDF')
            (f.txt/(fn+'.txt')).write_text(text)
            rows.append([reg,title,'txt/'+fn+'.txt',kind,note,url,date.today().isoformat()])
            f.save(rows)
        except Exception as e:
            if 'robots.txt disallows' in str(e) or getattr(e,'code',0) in (401,403,429): raise
            print('FAIL',reg,repr(e),flush=True); failures.append((reg,str(e)))
    print('SKIP',skipped,'FAILURES',failures,flush=True)
if __name__ == '__main__': main()
