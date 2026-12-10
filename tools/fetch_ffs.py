#!/usr/bin/env python3
"""Inspect Försvarsmakten's public document catalogue for FFS."""
from pathlib import Path
import runpy
shared=runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch,links=shared['Fetch'],shared['links']
COLL='FFS'
LIST='https://www.forsvarsmakten.se/om-forsvarsmakten/myndighetsinformation/dokument/'
if __name__=='__main__':
 f=Fetch(COLL)
 for u,t in links(f.get(LIST,'list.html').decode(errors='replace'),LIST):
  if any(s in (u+' '+t).lower() for s in ('föreskrift','författning','ffs','regelförteckning')): print(t,u)
 for i,(u,t) in enumerate((u,t) for u,t in links(f.get(LIST,'list.html').decode(errors='replace'),LIST) if t.startswith('Gällande FFS')):
  print('\n',t,flush=True)
  for v,l in links(f.get(u,f'current-{i}.html').decode(errors='replace'),u):
   if '.pdf' in v.lower() or ('ffs' in (v+' '+l).lower() and '/lagrum/' in v): print(l,v,flush=True)
