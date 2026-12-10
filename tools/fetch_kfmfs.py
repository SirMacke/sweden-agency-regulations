#!/usr/bin/env python3
"""Fetch Kronofogdemyndigheten's current regulations."""
from pathlib import Path
import runpy,re,csv
from datetime import date
shared=runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch,links=shared['Fetch'],shared['links']
COLL='KFMFS'
LIST='https://www.kronofogden.se/om-kronofogden/dina-rattigheter-lagar-och-regler/foreskrifter-allmanna-rad-och-meddelanden'
def main():
 f=Fetch(COLL); rows=[]
 for u,title in dict(links(f.get(LIST,'list.html').decode(),LIST)).items():
  a=re.search(r'KFMFS \d{4}:\d+',title)
  if not a or '.pdf' not in u: continue
  reg=a.group(); fn=reg.replace(' ','-').replace(':','-')
  if reg=='KFMFS 2026:3': continue  # 2027 annual regulation, not yet in force
  t=f.pdf(u,fn+'-base.pdf'); (f.txt/(fn+'.txt')).write_text(t)
  rows.append([reg,title.split(' | ')[0],'txt/'+fn+'.txt','base-only','no amendments listed',u,date.today().isoformat()]);f.save(rows)
  print(reg,len(t),flush=True)
if __name__=='__main__': main()
