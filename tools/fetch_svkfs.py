#!/usr/bin/env python3
"""Fetch Svenska kraftnät's published current regulations."""
from pathlib import Path
import runpy
shared=runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch,links=shared['Fetch'],shared['links']
COLL='SvKFS'
LIST='https://www.svk.se/om-kraftsystemet/legalt-ramverk/svenska-kraftnats-foreskrifter/'
if __name__=='__main__':
 f=Fetch(COLL)
 for u,t in links(f.get(LIST,'list.html').decode(errors='replace'),LIST):
  if any(s in (u+' '+t).lower() for s in ('pdf','föreskrift','författning','svkfs')): print(t,u)
