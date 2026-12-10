#!/usr/bin/env python3
"""Fetch current IAF regulations."""
from pathlib import Path
import runpy,re
from datetime import date
shared=runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch,links=shared['Fetch'],shared['links']
COLL='IAFFS'
LIST='https://www.iaf.se/Lag-ratt/Foreskrifter/'
def main():
 f=Fetch(COLL)
 ls=list(links(f.get(LIST,'list.html').decode(errors='replace'),LIST))
 register=next(u for u,t in ls if t=='Författningsregister')
 for u,t in links(f.get(register,"register.html").decode(errors="replace"),register):
  if t.startswith("Förteckning över gällande"): f.get(u,"current-register.pdf")
 rows=[]
 for n in ('2025:7','2025:6','2025:5','2017:5'):
  u,t=next((u,t) for u,t in ls if 'Grundföreskrifter' in t and re.search(n.replace(':','[-:]'),t))
  reg='IAFFS '+n; fn=reg.replace(' ','-').replace(':','-')
  parts=[f.pdf(u,fn+'-printed.pdf')]
  if n=='2017:5':
   a=next(a for a,b in ls if b.startswith('IAFFS 2020:3'))
   parts.append('=== AMENDMENT IAFFS 2020:3 ===\n'+f.pdf(a,'IAFFS-2020-3-printed.pdf'))
  print(reg,[len(x.strip()) for x in parts])
  (f.txt/(fn+'.txt')).write_text('\n'.join(parts))
  title=next(b for a,b in ls if a.endswith('/iaffs-'+n.replace(':','')+'/'))
  rows.append([reg,title,'txt/'+fn+'.txt','base+amendments' if len(parts)>1 else 'base-only','last amendment IAFFS 2020:3' if len(parts)>1 else 'no amendments listed',u,date.today().isoformat()]); f.save(rows)
if __name__=='__main__': main()
