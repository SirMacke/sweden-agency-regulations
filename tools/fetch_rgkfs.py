#!/usr/bin/env python3
"""Fetch current Riksgälden regulations from the register and printed list."""
from pathlib import Path
import runpy,re
from datetime import date
shared=runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch,links=shared['Fetch'],shared['links']
COLL='RGKFS'
LIST='https://www.riksgalden.se/press-och-publicerat/foreskrifter/'
def main():
 f=Fetch(COLL)
 ls=list(links(f.get(LIST,'list.html').decode(errors='replace'),LIST))
 f.get(next(u for u,t in ls if t.startswith('Förteckning över Riksgäldens')),'register.pdf')
 pdfs={u.rsplit('/',1)[-1]:(u,t) for u,t in ls if u.endswith('.pdf')}
 def item(prefix):
  return next((u,t) for fn,(u,t) in pdfs.items() if fn.startswith(prefix))
 specs=[
 ('2006:1','Föreskrifter och allmänna råd om statliga myndigheters betalningar och medelsförvaltning',[('2011:1','rgkfs_2011_1'),('2015:1','rgkfs_2015_1'),('2017:1','rgkfs_2017-1')]),
 ('2011:2','Föreskrifter om instituts skyldighet att lämna uppgifter om insättare och deras insättningar',[('2011:2','rgkfs_2011_2'),('2013:1','rgkfs_2013_1'),('2016:3','rgkfs_2016_3'),('2022:3','rgkfs-3-2022')]),
 ('2015:2','Föreskrifter om resolution',[('2015:2','rgkfs_2015_2'),('2016:1','rgkfs_2016_1'),('2021:1','rgkfs-2021-1'),('2022:2','rgkfs-2-2022'),('2023:1','rgkfs_2023-1'),('2025:1','riksgaldskontorets-foreskrifter-rgkfs-20251')]),
 ('2016:2','Föreskrifter om insättningsgaranti',[('2016:2','rgkfs_2016_2'),('2016:4','rgkfs_2016_4'),('2016:5','rgkfs_2016_5'),('2020:2','rgkfs-2020-2'),('2020:3','rgkfs-2020-3'),('2021:2','rgkfs-2021-2'),('2021:3','rgkfs-2021-3'),('2022:1','rgkfs-1-2022'),('2024:1','rgkfs-2024-1'),('2025:2','rgkfs-2-2025'),('2026:1','rgkfs_1_2026')]),
 ('2020:1','Föreskrifter om finansiering av kärntekniska restprodukter',[('2020:1','rgkfs-2020-1')])]
 rows=[]
 for n,title,docs in specs:
  reg='RGKFS '+n; fn=reg.replace(' ','-').replace(':','-'); parts=[]; applied=[]
  for a,prefix in docs:
   u,t=item(prefix)
   txt=f.pdf(u,'RGKFS-'+a.replace(':','-')+'-printed.pdf')
   print(a,len(txt.strip()),[l for l in txt.splitlines() if 'träder i kraft' in l][-2:],flush=True)
   if a=='2026:1' and re.search(r'träder i kraft den \d+ januari 2027',txt): continue
   if not parts: base=u
   parts.append(('=== AMENDMENT RGKFS '+a+' ===\n' if parts else '')+txt)
   applied.append(a)
  (f.txt/(fn+'.txt')).write_text('\n'.join(parts))
  rows.append([reg,title,'txt/'+fn+'.txt','base+amendments' if len(parts)>1 else 'base-only','last listed amendment RGKFS '+applied[-1] if len(parts)>1 else 'no amendments listed',base,date.today().isoformat()]); f.save(rows)
 # The same register separately includes this agency rule published in SFS.
 u,t=item('riksgaldskontorets-foreskrifter-1990_978')
 txt=f.pdf(u,'SFS-1990-978-printed.pdf')
 print('SFS 1990:978',len(txt.strip()),txt[:450],flush=True)
 if txt.strip():
  (f.txt/'SFS-1990-978.txt').write_text(txt)
  rows.append(['SFS 1990:978',t,'txt/SFS-1990-978.txt','base+amendments','omtryck SFS 1995:343',u,date.today().isoformat()]); f.save(rows)
if __name__=='__main__': main()
