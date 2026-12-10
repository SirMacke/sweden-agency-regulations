#!/usr/bin/env python3
"""Probe Naturvårdsverket's regulation list (skipped: JavaScript pagination)."""
from pathlib import Path
import runpy,re,csv
from datetime import date
shared=runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch,links=shared['Fetch'],shared['links']
COLL='NFS'
LIST='https://www.naturvardsverket.se/nfs'
if __name__=='__main__':
 f=Fetch(COLL)
 for u,l in links(f.get(LIST,'list.html').decode(),LIST):
  if 'föreskrift' in l.lower() or 'NFS' in l or '.pdf' in u: print(l,u)
