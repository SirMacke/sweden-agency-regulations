#!/usr/bin/env python3
"""Fetch Spelinspektionen's current regulations."""
from pathlib import Path
import runpy,re
shared=runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch,links=shared['Fetch'],shared['links']
COLL='SIFS'
LIST='https://www.spelinspektionen.se/lagar-regler/foreskrifter/'
def main():
 f=Fetch(COLL)
 for u,t in links(f.get(LIST,'list.html').decode(),LIST):
  if re.search(r'SIFS|föreskrift|författning|regelförteckning|upphävd',t,re.I): print(t[:160],u)
if __name__=='__main__': main()
