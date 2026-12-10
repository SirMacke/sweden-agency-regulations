#!/usr/bin/env python3
"""Fetch current UHR regulations."""
from pathlib import Path
import runpy,re
from datetime import date
shared=runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch,links=shared['Fetch'],shared['links']
COLL='UHRFS'
LIST='https://www.uhr.se/publikationer/lagar-och-regler-for-hogre-utbildning/Universitets--och-hogskoleradets-forfattningssamling/'
def main():
 f=Fetch(COLL)
 ls=list(links(f.get(LIST,'list.html').decode(errors='replace'),LIST))
 u=next(u for u,t in ls if t.startswith('Förteckning över UHR:s gällande grundföreskrifter'))
 cur=list(links(f.get(u,'current-list.html').decode(errors='replace'),u))
 base={}; con={}
 for a,b in cur:
  if not a.endswith('.pdf'): continue
  if b.startswith('Universitets- och högskolerådets föreskrifter') and (m:=re.search(r'/uhrfs-(\d{4})-(\d+)',a)):
   n=m[1]+':'+str(int(m[2])); base[n]=(a,b)
  elif (m:=re.search(r'konsoliderad version av UHRFS (\d{4}:\d+) till och med UHRFS (\d{4}:\d+)',b)):
   con[m[1]]=(a,m[2])
 rows=[]
 for n,(a,b) in base.items():
  reg='UHRFS '+n; fn=reg.replace(' ','-').replace(':','-')
  u,v=con.get(n,(a,''))
  txt=f.pdf(u,fn+('-consolidated.pdf' if v else '-printed.pdf'))
  print(reg,len(txt.strip()),v,[l for l in txt.splitlines()[:25] if re.search(r'gäller|lydelse|kraft',l,re.I)],flush=True)
  if not txt.strip(): continue
  (f.txt/(fn+'.txt')).write_text(txt)
  rows.append([reg,b,'txt/'+fn+'.txt','consolidated' if v else 'base-only','consolidated through UHRFS '+v if v else 'no amendments listed',u,date.today().isoformat()]); f.save(rows)
if __name__=='__main__': main()
