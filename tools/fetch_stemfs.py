#!/usr/bin/env python3
"""Fetch Energimyndighetens printed regulations from the static paginated catalogue."""
from pathlib import Path
import runpy,re,html,urllib.parse,urllib.error
from datetime import date
shared=runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch,links=shared['Fetch'],shared['links']
COLL='STEMFS'
LIST='https://energimyndigheten.a-w2m.se/System/TemplateNavigate.aspx?p=Arkitektkopia&l=t&view=672&cat=%2FF%C3%B6reskrifter'
REGISTER='https://www.energimyndigheten.se/4ab70a/globalassets/om-oss/foreskrifter/regelforteckning-18-c.pdf'
def main():
 f=Fetch(COLL); f.get(REGISTER,'regelforteckning.pdf')
 # Current bases in the June 2026 register and later publications.
 bases='2011:4 2012:7 2013:1 2013:4 2014:2 2014:3 2015:1 2016:1 2016:3 2017:2 2017:3 2018:2 2018:3 2018:4 2020:4 2020:8 2020:11 2020:14 2021:1 2021:7 2021:10 2021:11 2021:12 2022:4 2023:2 2023:4 2024:1 2024:2 2024:5 2024:6 2024:7 2024:8 2024:9 2024:10 2024:11 2025:1 2025:2 2025:3 2025:4 2025:5 2025:6 2025:7 2025:8 2026:2 2026:3 2026:4 2026:5 2026:6 2026:7'.split()
 ams={'2011:4':['2016:2','2023:5','2024:4'],'2015:1':['2017:1'],'2016:1':['2018:5'],'2016:3':['2018:1'],'2017:2':['2020:9','2024:3'],'2017:3':['2021:2'],'2018:2':['2021:8','2021:9'],'2018:4':['2019:1','2021:4'],'2021:1':['2021:5']}
 items={}; pageurl=LIST
 for i in range(1,4):
  page=f.get(pageurl,'list.html' if i==1 else f'list-{i}.html').decode(errors='replace')
  for a in re.finditer(r'<a[^>]*class="text"[^>]*>(.*?)</a>(.*?)(?=<a[^>]*class="text"|$)',page,re.S):
   t=html.unescape(re.sub('<[^>]*>',' ',a[1])).replace('\u200b','')
   m=re.fullmatch(r'STEMFS (\d{4}:\d+)',t)
   if not m: continue
   b=a[2]
   x=re.search(r'<div[^>]*class="value[^"]*"[^>]*>(.*?)</div>',b,re.S)
   title=' '.join(html.unescape(re.sub('<[^>]*>',' ',x[1])).replace('\xad','').split()) if x else t
   pdfs=[v for v,l in links(b,pageurl) if 'GetTemplateResource' in v and '.pdf' in l.lower()]
   if pdfs: items[m[1]]=(urllib.parse.quote(pdfs[0],safe=':/?&=%'),title)
  # Some catalogue cards use a longer title or have irregular markup.
  for v,l in links(page,pageurl):
   m=re.search(r'STEMFS[_ ]+(\d{4})[ _:-]+(\d+)',l,re.I)
   if m and 'GetTemplateResource' in v:
    n=m[1]+':'+str(int(m[2])); items.setdefault(n,(urllib.parse.quote(v,safe=':/?&=%'),l))
  nextpage=next((u for u,t in links(page,pageurl) if t=='Nästa'),None)
  if not nextpage: break
  # Port 443 is the same host; normalize to keep rate limit and robots cache.
  pageurl=nextpage.replace(':443/','/')
 # Superseded by new rules, as established by final clauses and current register.
 skip=set()
 texts={}
 for n in bases+[a for k,v in ams.items() if k not in SKIP for a in v]:
  if n in SKIP: continue
  if n not in items: print('MISSING',n,flush=True); continue
  u,t=items[n]; fn='STEMFS-'+n.replace(':','-')
  try: s=f.pdf(u,fn+'-printed.pdf')
  except (TimeoutError,urllib.error.URLError) as e:
   if isinstance(e,urllib.error.HTTPError) or 'timed out' not in str(e): raise
   print('FAILED timeout',n,flush=True); continue
  texts[n]=s
  print(n,len(s),flush=True)
  # Separate actual repeal clauses from references to other regulations.
  if n.startswith(('2025:','2026:')):
   for line in s.splitlines():
    if 'träder i kraft' in line or 'upphör att gälla' in line or 'upphävs' in line:
     print('DATE',n,line[:150],flush=True)
 # Exclusions verified against later printed rules; update after first retrieval.
 skip.update(SKIP)
 rows=[]
 for n in bases:
  if n in skip or n not in texts or not texts[n].strip(): continue
  u,t=items[n]; reg='STEMFS '+n; fn=reg.replace(' ','-').replace(':','-')
  a=[x for x in ams.get(n,[]) if x in texts]
  parts=[texts[n]]+['=== AMENDMENT STEMFS '+x+' ===\n'+texts[x] for x in a]
  (f.txt/(fn+'.txt')).write_text('\n'.join(parts))
  missing=[x for x in ams.get(n,[]) if x not in texts]
  note=('last available amendment STEMFS '+a[-1] if a else 'no amendments downloaded' if missing else 'no amendments listed')
  if missing: note+='; missing amendment '+', '.join('STEMFS '+x for x in missing)
  rows.append([reg,t,'txt/'+fn+'.txt','base+amendments' if a or missing else 'base-only',note,u,date.today().isoformat()])
 f.save(rows)
SKIP=set('2017:3 2018:2 2020:4 2021:1 2021:7 2021:11 2026:3 2026:4 2026:5 2026:6 2026:7'.split())
if __name__=='__main__': main()
