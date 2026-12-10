#!/usr/bin/env python3
"""Fetch current Revisorsinspektionen regulations."""
from pathlib import Path
import runpy,re
from datetime import date
shared=runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch,links=shared['Fetch'],shared['links']
COLL='RIFS'
LIST='https://www.revisorsinspektionen.se/regelverk/samtliga-foreskrifter/'
def main():
 f=Fetch(COLL)
 ls={t[5:]:u for u,t in links(f.get(LIST,'list.html').decode(errors='replace'),LIST) if re.fullmatch(r'RIFS \d{4}:\d+',t)}
 specs=[('2018:1','Föreskrifter om revisorsexamen','2020:1 2024:1 2025:1'),('2018:2','Föreskrifter om villkor för revisorers och registrerade revisionsbolags verksamhet','2018:4 2019:2 2020:2 2021:2 2024:2 2025:2'),('2019:1','Föreskrifter om auktorisation och godkännande',''),('2021:1','Föreskrifter om åtgärder mot penningtvätt och finansiering av terrorism','')]
 rows=[]
 for n,title,am in specs:
  reg='RIFS '+n; fn=reg.replace(' ','-').replace(':','-')
  parts=[]
  for a in [n]+am.split():
   txt=f.pdf(ls[a],'RIFS-'+a.replace(':','-')+'-printed.pdf')
   print(a,len(txt.strip()),flush=True)
   parts.append(('=== AMENDMENT RIFS '+a+' ===\n' if a!=n else '')+txt)
  (f.txt/(fn+'.txt')).write_text('\n'.join(parts))
  rows.append([reg,title,'txt/'+fn+'.txt','base+amendments' if am else 'base-only','last listed amendment RIFS '+am.split()[-1] if am else 'no amendments listed',ls[n],date.today().isoformat()]); f.save(rows)
if __name__=='__main__': main()
