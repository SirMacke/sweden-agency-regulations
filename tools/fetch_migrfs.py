#!/usr/bin/env python3
"""Fetch Migrationsverkets current printed texts from its current listing."""
from pathlib import Path
import runpy,re,html
from datetime import date
shared=runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch,links=shared['Fetch'],shared['links']
COLL='MIGRFS'
LIST='https://www.migrationsverket.se/om-migrationsverket/styrning-och-uppfoljning/foreskrifter.html'
def main():
 f=Fetch(COLL); p=f.get(LIST,'list.html').decode(errors='replace')
 ls=list(links(p,LIST))
 titles={}
 for block in re.findall(r'<li class="sv-channel-item[^"]*"[^>]*>(.*?)</li>',p,re.S):
  m=re.search(r'MIGRFS (\d{4}:\d+|\d+/\d{4})',block)
  if not m: continue
  ts=[html.unescape(t).strip() for t in re.findall(r'<span class="mv-font-normal">([^<]+)</span>',block)]
  if ts: titles[m[1]]=ts[0]
 f.get(next(u for u,t in ls if t.startswith('Förteckning över MIGRFS')),'register.xlsx')
 rows=[]
 for u,t in ls:
  m=re.match(r'MIGRFS (\d{4}:\d+|\d+/\d{4})',t)
  if not m or '.pdf' not in u.lower(): continue
  n=m[1]
  if '/' in n:
   a,y=n.split('/'); n=y+':'+str(int(a))
  reg='MIGRFS '+n; fn=reg.replace(' ','-').replace(':','-')
  text=f.pdf(u,fn+'-printed.pdf')
  title=titles.get(m[1],reg)
  print(n,len(text),title[:180],flush=True)
  if n in ('2026:9','2026:8','2026:2','2025:12','2025:2','2022:6'): continue
  if not text.strip(): print('FAILED empty',n,flush=True); continue
  (f.txt/(fn+'.txt')).write_text(text)
  rows.append([reg,title[:220],'txt/'+fn+'.txt','base-only','no amendments listed',u,date.today().isoformat()]); f.save(rows)
if __name__=='__main__': main()
