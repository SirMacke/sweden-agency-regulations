#!/usr/bin/env python3
"""Fetch PFS bases and amendment history from Pensionsmyndigheten."""
from pathlib import Path
import runpy,re
from datetime import date
shared=runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch,links=shared['Fetch'],shared['links']
COLL='PFS'
LIST='https://www.pensionsmyndigheten.se/om-pensionsmyndigheten/allmanna-handlingar/lagar-och-regler'
def main():
 f=Fetch(COLL)
 page=f.get(LIST,'list.html').decode()
 listing,revoked=page.split('Upphävda föreskrifter',1)
 items={}; amendments={}
 for u,t in links(listing,LIST):
  m=re.search(r'PFS (\d{4}:\d+)',t)
  if not m or '.pdf' not in u.lower(): continue
  n=m[1]
  if n in ('2026:4','2026:5','2026:6'): continue
  if 'om ändring i' in t:
   target=re.search(r'\((?:PFS )?(\d{4}:\d+)\)',t[m.end():])
   assert target,(n,t)
   amendments.setdefault(target[1],[]).append((n,u))
  else: items[n]=(u,t)
 # The agency lists the 2018 reprint of 2012:9 in the repealed section;
 # include it in the amendment history between 2018:1 and 2019:2.
 for u,t in links(revoked,LIST):
  if t.startswith('Föreskrifter (PFS 2018:12)'):
   amendments['2012:9'].append(('2018:12',u)); break
 assert set(amendments)<=set(items),set(amendments)-set(items)
 rows=[]
 for n,(u,t) in items.items():
  reg='PFS '+n; fn=reg.replace(' ','-').replace(':','-')
  parts=[f.pdf(u,fn+'-base.pdf')]
  ams=sorted(amendments.get(n,[]),key=lambda x:tuple(map(int,x[0].split(':'))))
  for a,v in ams:
   parts.append('=== AMENDMENT PFS '+a+' ===\n'+f.pdf(v,'PFS-'+a.replace(':','-')+'-printed.pdf'))
  if not parts[0].strip(): print('FAILED empty text',reg,flush=True); continue
  (f.txt/(fn+'.txt')).write_text('\n'.join(parts))
  rows.append([reg,t,'txt/'+fn+'.txt','base+amendments' if ams else 'base-only','last amendment PFS '+ams[-1][0] if ams else 'no amendments listed',u,date.today().isoformat()]); f.save(rows)
  print(reg,len(parts[0]),flush=True)
if __name__=='__main__': main()
