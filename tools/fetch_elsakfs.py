#!/usr/bin/env python3
"""Probe Elsäkerhetsverket's regulation list (skipped: JavaScript pagination)."""
from pathlib import Path
import runpy, re, csv
from datetime import date
shared = runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch, links = shared['Fetch'], shared['links']
COLL = 'ELSAKFS'
LIST = 'https://elsakerhetsverket.se/lag-och-ratt/foreskrifter'
if __name__ == '__main__':
    f = Fetch(COLL)
    for u,l in links(f.get(LIST,'list.html').decode(), LIST):
        if 'föreskrift' in l.lower() or 'ELSÄK' in l or '.pdf' in u: print(l,u)
