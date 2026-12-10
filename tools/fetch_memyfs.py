#!/usr/bin/env python3
"""Fetch Mediemyndigheten's current regulations."""
from pathlib import Path
import runpy
shared=runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch,links=shared['Fetch'],shared['links']
COLL='MEMYFS'
LIST='https://mediemyndigheten.se/om-oss/lagar-forordningar-och-foreskrifter/'
from datetime import date

def main():
 f=Fetch(COLL)
 ls=list(links(f.get(LIST,'list.html').decode(errors='replace'),LIST))
 u=next(u for u,t in ls if t.startswith('Mediemyndighetens regelförteckning'))
 f.get(u,'register.pdf')
 specs=[('MEMYFS 2024:1','foreskrifter-om-mediestod-memyfs-20241.pdf','MEMYFS 2024:2','foreskrifter-om-andring-i-mediemyndighetens-foreskrifter-memyfs-2024_1-om-mediestod.pdf'),('MEMYFS 2025:1','foreskrifter-om-tillganglighetskrav-for-audiovisuella-medietjanster.pdf'),('MEMYFS 2025:2','memyfs-2025-2.pdf'),('MEMYFS 2025:3','memyfs-2025_3.pdf'),('MEMYFS 2026:1','memyfs-2026-1.pdf'),('MPRTFS 2021:3','mprtfs-2021-3---foreskrifter-om-redovisning-av-program-med-europeiskt-ursprung2.pdf'),('MPRTFS 2023:1','mprtfs-2023_1.pdf')]
 rows=[]
 for reg,suffix,*am in specs:
  u,t=next((u,t) for u,t in ls if u.endswith(suffix)); fn=reg.replace(' ','-').replace(':','-')
  txt=f.pdf(u,fn+'-printed.pdf')
  if am:
   a,v=am; au=next(u for u,t in ls if u.endswith(v)); txt+='\n=== AMENDMENT '+a+' ===\n'+f.pdf(au,a.replace(' ','-').replace(':','-')+'-printed.pdf')
  assert txt.strip(),reg
  (f.txt/(fn+'.txt')).write_text(txt)
  rows.append([reg,t,'txt/'+fn+'.txt','base+amendments' if am else 'base-only','last amendment '+am[0] if am else 'no amendments listed',u,date.today().isoformat()]); f.save(rows)
  print(reg,len(txt),flush=True)
if __name__=='__main__': main()
