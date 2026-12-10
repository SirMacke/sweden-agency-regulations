#!/usr/bin/env python3
"""Fetch Tillväxtanalys regulations."""
from pathlib import Path
import runpy
shared=runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch,links=shared['Fetch'],shared['links']
COLL='MTFS'
LIST='https://www.tillvaxtanalys.se/statistik/tillvaxtanalysforeskrifter.125740.html'
import re
from datetime import date

def main():
 f=Fetch(COLL)
 page=f.get(LIST,'list.html').decode(errors='replace').split('id="h-Gallandeforeskrifter"',1)[1].split('id="h-Upphavdaforeskrifter"',1)[0]
 rows=[]
 for n,section in re.findall(r'>MTFS (\d{4}:\d+)</h3>(.*?)(?=<h[23]|$)',page,re.S):
  u,t=next((u,t) for u,t in links(section,LIST) if u.endswith('.pdf'))
  if 'upphävande' in t: continue
  reg='MTFS '+n; fn=reg.replace(' ','-').replace(':','-'); txt=f.pdf(u,fn+'-printed.pdf')
  print(reg,len(txt.strip()),flush=True)
  assert txt.strip(),reg
  (f.txt/(fn+'.txt')).write_text(txt)
  rows.append([reg,t,'txt/'+fn+'.txt','base-only','no amendments listed',u,date.today().isoformat()]); f.save(rows)
if __name__=='__main__': main()
