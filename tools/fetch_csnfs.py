#!/usr/bin/env python3
"""Fetch CSN's current fulltext versions; printed checks use linked print versions."""
from pathlib import Path
import runpy,re,html
from datetime import date
shared=runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch,links=shared['Fetch'],shared['links']
COLL='CSNFS'
LIST='https://www.csn.se/om-csn/lag-och-ratt/forfattningssamling'
def main():
 f=Fetch(COLL); p=f.get(LIST,'list.html').decode(); rows=[]
 for a in re.finditer(r'<h[2-5][^>]*>(.*?)</h[2-5]>(.*?)(?=<h[2-5]|$)',p,re.S):
  h=' '.join(html.unescape(re.sub('<[^>]*>',' ',a[1])).split())
  if not h.startswith('Fulltext'): continue
  for u,t in links(a[2],LIST):
   m=re.match(r'(\d{4}:\d+)',t)
   if not m or '.pdf' not in u.lower(): continue
   reg='CSNFS '+m[1]; fn=reg.replace(' ','-').replace(':','-')
   text=f.pdf(u,fn+'-cons.pdf')
   if not text.strip(): print('FAILED empty',reg,flush=True); continue
   (f.txt/(fn+'.txt')).write_text(text)
   ids=re.findall(r'CSNFS\s+(\d{4}:\d+)',text[:1500])
   newest=max(ids,key=lambda n:tuple(map(int,n.split(':')))) if ids else m[1]
   rows.append([reg,t,'txt/'+fn+'.txt','consolidated','agency fulltext through CSNFS '+newest,u,date.today().isoformat()]); f.save(rows)
   print(reg,len(text),flush=True)
if __name__=='__main__': main()
