#!/usr/bin/env python3
"""Fetch Trafikverket's regulations."""
from pathlib import Path
import runpy,re
shared=runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch,links=shared['Fetch'],shared['links']
COLL='TRVFS'
LIST='https://www.trafikverket.se/om-oss/var-verksamhet-vision-och-uppdrag/trafikverkets-forfattningssamling/'
def main():
 f=Fetch(COLL)
 for u,t in links(f.get(LIST,'list.html').decode(errors='replace'),LIST):
  if re.search(r'TRVFS|föreskrift|författning|regelförteckning|upphävd',t,re.I): print(t[:160],u)
if __name__=='__main__': main()
