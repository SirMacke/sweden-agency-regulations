#!/usr/bin/env python3
"""Fetch Plikt- och prövningsverkets regulations."""
from pathlib import Path
import runpy
shared=runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch,links=shared['Fetch'],shared['links']
COLL='TPPVFS'
LIST='https://www.pliktverket.se/om-myndigheten/vart-uppdrag/lag-och-ratt/foreskrifter'
from datetime import date

def main():
 f=Fetch(COLL)
 ls=list(links(f.get(LIST,'list.html').decode(errors='replace'),LIST)); rows=[]
 for reg in ['TRMFS 2017:1','TPPVFS 2024:1','TRMFS 2017:4']:
  u,t=next((u,t) for u,t in ls if reg in t and u.endswith('.pdf'))
  fn=reg.replace(' ','-').replace(':','-'); txt=f.pdf(u,fn+'-printed.pdf'); assert txt.strip(),reg
  print(reg,len(txt.strip()),flush=True)
  (f.txt/(fn+'.txt')).write_text(txt)
  rows.append([reg,t,'txt/'+fn+'.txt','base-only','no amendments listed',u,date.today().isoformat()]); f.save(rows)
if __name__=='__main__': main()
