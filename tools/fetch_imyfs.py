#!/usr/bin/env python3
"""Fetch current IMY regulations."""
from pathlib import Path
import runpy,re
from datetime import date
shared=runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch,links=shared['Fetch'],shared['links']
COLL='IMYFS'
LIST='https://www.imy.se/om-oss/beslut-publikationer-och-remisser/foreskrifter-och-allmanna-rad/'
def main():
 f=Fetch(COLL)
 rows=[]
 for u,t in links(f.get(LIST,'list.html').decode(errors='replace'),LIST):
  m=re.match(r'IMYFS (\d{4}:\d+)',t)
  if not m: continue
  reg=m[0]; fn=reg.replace(' ','-').replace(':','-')
  if reg=="IMYFS 2023:1": continue  # pure repeal
  txt=f.pdf(u,fn+'-printed.pdf')
  print(reg,len(txt.strip()),txt[:250],flush=True)
  if not txt.strip(): continue
  (f.txt/(fn+'.txt')).write_text(txt)
  rows.append([reg,'Föreskrifter om behandling av personuppgifter som rör lagöverträdelser','txt/'+fn+'.txt','base-only','no amendments listed',u,date.today().isoformat()]); f.save(rows)
if __name__=='__main__': main()
