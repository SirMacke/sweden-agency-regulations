#!/usr/bin/env python3
"""Fetch current SGU regulations."""
from pathlib import Path
import runpy,re
from datetime import date
shared=runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch,links=shared['Fetch'],shared['links']
COLL='SGUFS'
LIST='https://www.sgu.se/om-sgu/verksamhet/foreskrifter/'
def main():
 f=Fetch(COLL)
 ls=list(links(f.get(LIST,'list.html').decode(errors='replace'),LIST))
 u=next(u for u,t in ls if t.startswith('SGU:s regelförteckning')); f.get(u,'register.pdf')
 docs={m[1]:(u,t) for u,t in ls if (m:=re.match(r'SGU-FS (\d{4}:\d+)',t))}
 amendments={'2015:1':'2024:3','2023:1':'2024:1'}
 rows=[]
 for n in ('2015:1','2020:1','2017:1','2023:1','2023:2','2024:2'):
  u,t=docs[n]; reg='SGU-FS '+n; fn=reg.replace(' ','-').replace(':','-')
  parts=[f.pdf(u,fn+'-printed.pdf')]
  if n in amendments:
   a=amendments[n]; v,_=docs[a]
   parts.append('=== AMENDMENT SGU-FS '+a+' ===\n'+f.pdf(v,'SGU-FS-'+a.replace(':','-')+'-printed.pdf'))
  print(reg,[len(x.strip()) for x in parts],flush=True)
  if not parts[0].strip(): continue
  (f.txt/(fn+'.txt')).write_text('\n'.join(parts))
  rows.append([reg,t,'txt/'+fn+'.txt','base+amendments' if n in amendments else 'base-only','last listed amendment SGU-FS '+amendments[n] if n in amendments else 'no amendments listed',u,date.today().isoformat()]); f.save(rows)
if __name__=='__main__': main()
