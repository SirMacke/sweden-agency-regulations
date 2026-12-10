#!/usr/bin/env python3
"""Fetch current Kommerskollegium regulations."""
from pathlib import Path
import runpy,re
from datetime import date
shared=runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch,links=shared['Fetch'],shared['links']
COLL='KFS'
LIST='https://www.kommerskollegium.se/uppdrag/forfattningssamling/'
def main():
 f=Fetch(COLL)
 rows=[]
 for u,t in links(f.get(LIST,'list.html').decode(errors='replace'),LIST):
  if not (t.startswith('Kommerskollegiums föreskrifter') and u.endswith('.pdf')): continue
  n='2020:1' if u.endswith('kfs120.pdf') else ':'.join(re.search(r'kfs-(\d{4})-(\d+)',u).groups())
  reg='KFS '+n; fn=reg.replace(' ','-').replace(':','-')
  txt=f.pdf(u,fn+'-printed.pdf')
  print(reg,len(txt.strip()),flush=True)
  if not txt.strip(): continue
  (f.txt/(fn+'.txt')).write_text(txt)
  rows.append([reg,t,'txt/'+fn+'.txt','base-only','no amendments listed',u,date.today().isoformat()]); f.save(rows)
if __name__=='__main__': main()
