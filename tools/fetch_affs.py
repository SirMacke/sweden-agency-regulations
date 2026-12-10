#!/usr/bin/env python3
"""Fetch current Arbetsförmedlingen regulations."""
from pathlib import Path
import runpy,re
from datetime import date
shared=runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch,links=shared['Fetch'],shared['links']
COLL='AFFS'
LIST='https://arbetsformedlingen.se/om-oss/var-verksamhet/styrning-och-resultat/forfattningssamling-AFFS'
def main():
 f=Fetch(COLL)
 for u,t in links(f.get(LIST,'list.html').decode(errors='replace'),LIST):
  if re.search(r'AFFS|författning|föreskrift|\.pdf',t+' '+u,re.I): print(t,u)
if __name__=='__main__': main()
