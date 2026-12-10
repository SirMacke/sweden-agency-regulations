#!/usr/bin/env python3
"""Inspect Jordbruksverket's regulation register and collection size."""
from pathlib import Path
import runpy
shared=runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch,links=shared['Fetch'],shared['links']
COLL='SJVFS'
LIST='https://jordbruksverket.se/om-jordbruksverket/forfattningar/om-forfattningssamlingen'
if __name__=='__main__':
 f=Fetch(COLL)
 for u,t in links(f.get(LIST,'list.html').decode(errors='replace'),LIST):
  if any(s in (u+' '+t).lower() for s in ('pdf','föreskrift','författning','sjvfs')): print(t,u)
 import re
 u=next(u for u,t in links(f.get(LIST,'list.html').decode(errors='replace'),LIST) if t.startswith('Aktuell förteckning'))
 txt=f.pdf(u,'register.pdf')
 headings=set(re.findall(r'(?m)^\s*([A-ZÅÄÖ]+FS)\s+(\d{4}:\d+)\s*$',txt))
 print('register chars',len(txt),'distinct standalone series-number headings',len(headings))
 (f.raw/'register.txt').write_text(txt)
