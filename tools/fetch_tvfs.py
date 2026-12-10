#!/usr/bin/env python3
"""Fetch shared Tillväxtverket regulation collection."""
from pathlib import Path
import runpy
shared=runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch,links=shared['Fetch'],shared['links']
COLL='TVFS'
LIST='https://tillvaxtverket.se/tillvaxtverket/omtillvaxtverket/varverksamhet/foreskrifter.595.html'
from datetime import date

def main():
 f=Fetch(COLL)
 ls=list(links(f.get(LIST,'list.html').decode(errors='replace'),LIST))
 u=next(u for u,t in ls if t.startswith('Årlig förteckning')); f.get(u,'register.pdf')
 specs=[('TVFS 2025:3','TVFS 2025:3',''),('TVFS 2021:1','TVFS 2021:1',''),('TVFS 2015:1','TVFS 2019:1','TVFS 2019:1'),('TVFS 2014:1','TVFS 2016:3','TVFS 2016:3'),('TVFS 2009:2','TVFS 2016:2','TVFS 2016:2'),('TVFS 2009:1','TVFS 2019:2','TVFS 2019:2'),('NUTFS 1996:4','NUTFS 1996:4','')]
 rows=[]
 for reg,match,reprint in specs:
  u,t=next((u,t) for u,t in ls if match in t and u.endswith('.pdf') and 'tillgänglig version' not in t)
  fn=reg.replace(' ','-').replace(':','-'); txt=f.pdf(u,fn+'-printed.pdf')
  print(reg,len(txt.strip()),' '.join(txt.split()[:30]),flush=True)
  if not txt.strip() and reprint:
   v,l=next((u,t) for u,t in ls if match in t and 'tillgänglig version' in t); txt=f.pdf(v,fn+'-accessible.pdf')
  assert txt.strip(),reg
  (f.txt/(fn+'.txt')).write_text(txt)
  rows.append([reg,t,'txt/'+fn+'.txt','base+amendments' if reprint else 'base-only','omtryck '+reprint if reprint else 'no amendments listed',u,date.today().isoformat()]); f.save(rows)
 esf=next(u for u,t in ls if u.startswith('https://www.esf.se/uppfoljning'))
 u,t=next((u,t) for u,t in links(f.get(esf,'esf-list.html').decode(errors='replace'),esf) if 'Foreskrifter-Socialfonden-2014-2020' in u)
 txt=f.pdf(u,'esf-printed.pdf'); print('ESF',len(txt.strip()),' '.join(txt.split()[:45]),flush=True)
 assert txt.strip()
 (f.txt/'TVFS-2016-1.txt').write_text(txt)
 rows.append(['TVFS 2016:1',t,'txt/TVFS-2016-1.txt','base-only','no amendments listed by ESF-rådet',u,date.today().isoformat()]); f.save(rows)
if __name__=='__main__': main()
