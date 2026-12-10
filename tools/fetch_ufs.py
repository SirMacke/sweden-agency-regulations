#!/usr/bin/env python3
"""Fetch Upphandlingsmyndigheten regulations."""
from pathlib import Path
import runpy
shared=runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch,links=shared['Fetch'],shared['links']
COLL='UFS'
LIST='https://www.upphandlingsmyndigheten.se/rapporter-och-statistik/upphandlingsmyndighetens-forfattningssamling/'
from datetime import date

def main():
 f=Fetch(COLL)
 ls=list(links(f.get(LIST,'list.html').decode(errors='replace'),LIST)); rows=[]
 u=next(u for u,t in ls if t.startswith('Förteckning UHMs')); f.get(u,'register.pdf')
 for reg,am,title in [('UFS 2020:1','UFS 2023:1','Upphandlingsmyndighetens föreskrift om upphandlingsstatistik'),('UFS 2020:2','UFS 2023:2','Upphandlingsmyndighetens föreskrift om upphandlings-ID')]:
  u=next(u for u,t in ls if t==am and u.endswith('.pdf'))
  fn=reg.replace(' ','-').replace(':','-'); txt=f.pdf(u,am.replace(' ','-').replace(':','-')+'-printed.pdf'); assert txt.strip(),reg
  print(reg,len(txt.strip()),' '.join(txt.split()[:35]),flush=True)
  (f.txt/(fn+'.txt')).write_text(txt)
  rows.append([reg,title,'txt/'+fn+'.txt','base+amendments','omtryck '+am,u,date.today().isoformat()]); f.save(rows)
if __name__=='__main__': main()
