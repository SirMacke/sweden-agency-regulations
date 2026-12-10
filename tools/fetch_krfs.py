#!/usr/bin/env python3
"""Fetch Kulturrådet shared regulation collection."""
from pathlib import Path
import runpy
shared=runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch,links=shared['Fetch'],shared['links']
COLL='KRFS'
LIST='https://www.kulturradet.se/om-oss/forfattningssamling/'
import re
from datetime import date

def main():
 f=Fetch(COLL)
 ls=list(links(f.get(LIST,'list.html').decode(errors='replace'),LIST))
 docs={}
 for u,t in ls:
  if u.endswith('.pdf') and (m:=re.match(r'KRFS (\d{4}):(\d+) ',t)):
   docs[m[1]+':'+str(int(m[2]))]=(u,t)
 specs=[('2014:1','2023:1'),('2013:2','2018:5','2021:3'),('2021:2',),('2025:1',),('2021:1',),('2022:1',),('2018:3',),('2017:2',),('2017:1','2018:6'),('2016:1','2018:4'),('2012:2','2013:4')]
 rows=[]
 for n,*am in specs:
  u,t=docs[n]; reg='KRFS '+n; fn=reg.replace(' ','-').replace(':','-'); txt=f.pdf(u,fn+'-printed.pdf')
  print(reg,len(txt.strip()),'first lines',' '.join(txt.split()[:22]),flush=True)
  assert txt.strip(),reg
  for a in am:
   au,at=docs[a]; atxt=f.pdf(au,'KRFS-'+a.replace(':','-')+'-printed.pdf'); assert atxt.strip(),a
   txt+='\n=== AMENDMENT KRFS '+a+' ===\n'+atxt
  (f.txt/(fn+'.txt')).write_text(txt)
  rows.append([reg,t,'txt/'+fn+'.txt','base+amendments' if am else 'base-only','last listed amendment KRFS '+am[-1] if am else 'no amendments listed',u,date.today().isoformat()]); f.save(rows)
if __name__=='__main__': main()
