#!/usr/bin/env python3
"""Fetch Kammarkollegiet and co-publishers' current regulations."""
from pathlib import Path
import runpy,re,unicodedata
from datetime import date
shared=runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch,links=shared['Fetch'],shared['links']
COLL='KAMFS'
LIST='https://www.kammarkollegiet.se/om-oss/kammarkollegiets-forfattningssamling-kamfs'
FMI='https://fmi.se/det-har-ar-fmi/lag-och-ratt/foreskrifter/'
TRAFA='https://www.trafa.se/sidor/kvalitetsarbete-inom-statistik/foreskrifter/'
def main():
 f=Fetch(COLL)
 mainlinks=list(links(f.get(LIST,'list.html').decode(),LIST))
 u=next(u for u,t in mainlinks if t.startswith('Förteckning gällande'))
 f.get(u,'regelforteckning.pdf')
 # Current non-expired rules identified from the 2026 register and current
 # publisher pages. Annual historical amounts and expressly revoked acts excluded.
 bases='2006:1 2021:5 2021:7 2022:5 2023:1 2023:4 2024:1 2025:1 2025:2 2025:3 2026:4 2026:5'.split()
 items={}
 for u,t in mainlinks:
  m=re.search(r'KAMFS (\d{4}:\d+)',t)
  if m and m[1] in bases: items[m[1]]=(u,t)
 for u,t in links(f.get(FMI,'fmi.html').decode(),FMI):
  m=re.match(r'KAMFS (\d{4}:\d+)',t)
  if m and '.pdf' in u: items[m[1]]=(u,t)
 mapping={'2012:1':'2012:1','2012:2':'2012:2','2012:3':'2012:3','2013:1':'2013:1','2015:1':'2015:3','2014:1':'2014:1','2014:2':'2014:4','2020:1':'2020:3'}
 for u,t in links(f.get(TRAFA,'trafa.html').decode(),TRAFA):
  m=re.match(r'TRAFAFS (\d{4}:\d+)',t)
  if m and m[1] in mapping and '.pdf' in u: items[mapping[m[1]]]=(u,t)
 amendments={'2012:1':'2014:4','2012:3':'2014:1','2015:3':'2020:3'}
 rows=[]
 for n,(u,t) in items.items():
  if n in amendments.values() or n=='2026:5': continue  # 2026:5 checked separately below
  reg='KAMFS '+n; fn=reg.replace(' ','-').replace(':','-')
  parts=[f.pdf(u,fn+'-base.pdf')]
  if n in amendments:
   a=amendments[n]; v,_=items[a]; parts.append('=== AMENDMENT KAMFS '+a+' ===\n'+f.pdf(v,'KAMFS-'+a.replace(':','-')+'-printed.pdf'))
  if not parts[0].strip(): print('FAILED empty text',reg,flush=True); continue
  (f.txt/(fn+'.txt')).write_text('\n'.join(parts))
  rows.append([reg,unicodedata.normalize('NFC',t),'txt/'+fn+'.txt','base+amendments' if n in amendments else 'base-only','last amendment KAMFS '+amendments[n] if n in amendments else 'no amendments listed',u,date.today().isoformat()]); f.save(rows)
  print(reg,len(parts[0]),flush=True)
 v,_=items['2026:5']
 s=f.pdf(v,'KAMFS-2026-5-base.pdf')
 print('2026:5 dates', [x for x in s.splitlines() if 'träder i kraft' in x or 'upphör att gälla' in x])
if __name__=='__main__': main()
