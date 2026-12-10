#!/usr/bin/env python3
"""Fetch Energimarknadsinspektionen's current regulations."""
from pathlib import Path
import runpy,re,csv
from datetime import date
shared=runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch,links=shared['Fetch'],shared['links']
COLL='EIFS'
LIST='https://ei.se/om-oss/lagar-och-regler/foreskrifter'
def main():
 import html
 f=Fetch(COLL); rows=[]; failures=[]
 listing=f.get(LIST,'list.html').decode()
 cats={u:l for u,l in links(listing,LIST) if l.startswith('Föreskrifter - ')}
 for cat in cats:
  page=f.get(cat,cat.rsplit('/',1)[-1]+'.html').decode()
  for tr in re.findall(r'<tr\b[^>]*>(.*?)</tr>',page,re.S):
   a=next(((u,l) for u,l in links(tr,cat) if re.fullmatch(r'EIFS \d{4}:\d+',l)),None)
   if not a: continue
   u,reg=a
   if reg in ('EIFS 2026:8','EIFS 2026:10'): continue # both effective 2027-01-01
   fn=reg.replace(' ','-').replace(':','-')
   title=' '.join(html.unescape(re.sub(r'<[^>]+>',' ',tr)).split())
   try:
    p=f.get(u,fn+'.html').decode()
    pdfs=[(v,l) for v,l in links(p,u) if '/download/' in v and '.pdf' in v.lower()]
    base=[(v,l) for v,l in pdfs if reg in l and 'konsoliderad' not in l.lower() and 'ändring' not in l.lower()]
    amends=[(re.match(r'EIFS \d{4}:\d+',l).group(),v) for v,l in pdfs if re.match(r'EIFS \d{4}:\d+',l) and not l.startswith(reg+' ')]
    cons=[(v,l) for v,l in pdfs if 'konsoliderad' in l.lower()]
    if base:
     text=f.pdf(base[0][0],fn+'-base.pdf'); kind='base-only'; note='no amendments listed'
     for a,v in sorted(amends,key=lambda x:tuple(map(int,x[0].split()[1].split(':')))):
      text+='\n=== AMENDMENT '+a+' ===\n'+f.pdf(v,a.replace(' ','-').replace(':','-')+'.pdf')
     if amends: kind='base+amendments'; note='listed amendments '+', '.join(a for a,v in amends)
    elif cons:
     text=f.pdf(cons[0][0],fn+'-cons.pdf'); kind='consolidated'; note='agency consolidated PDF'
    else: raise ValueError(pdfs)
    if len(text.strip())<200: raise ValueError('empty PDF')
    (f.txt/(fn+'.txt')).write_text(text); rows.append([reg,title,'txt/'+fn+'.txt',kind,note,u,date.today().isoformat()]); f.save(rows)
    print(reg,kind,len(text),flush=True)
   except Exception as e:
    if 'robots.txt disallows' in str(e) or getattr(e,'code',0) in (401,403,429): raise
    print('FAIL',reg,repr(e),flush=True); failures.append((reg,str(e)))
 print('FAILURES',failures,flush=True)
if __name__=='__main__': main()
