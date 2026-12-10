#!/usr/bin/env python3
"""Fetch Arbetsgivarverkets current listed publications."""
from pathlib import Path
import runpy,re
from datetime import date
shared=runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch,links=shared['Fetch'],shared['links']
COLL='AGVFS'
LIST='https://www.arbetsgivarverket.se/avtal-och-skrifter?category=32'
def main():
 f=Fetch(COLL)
 pubs={}
 for i,url in enumerate([LIST,LIST+'&page=2'],1):
  p=f.get(url,f'list{i}.html').decode(errors='replace')
  print(re.findall(r'Visar alla Författningssamling[^"]*',p)[:1])
  for u,t in links(p,url):
   if re.match(r'AgVFS (?:2001:1|2003:5|2010:2 A3|2016:1)',t,re.I): pubs[re.search(r'\d{4}:\d+',t)[0]]=(u,t)
 parts=[]
 for n in sorted(pubs):
  u,t=pubs[n]
  p=f.get(u,n.replace(':','-')+'.html').decode(errors='replace')
  a=next(a for a,b in links(p,u) if '.pdf' in a.lower())
  txt=f.pdf(a,'AGVFS-'+n.replace(':','-')+'-printed.pdf')
  print(n,len(txt.strip()),flush=True)
  if n=='2001:1': base=a
  parts.append(('=== AMENDMENT AGVFS '+n+' ===\n' if n!='2001:1' else '')+txt)
 (f.txt/'AGVFS-2001-1.txt').write_text('\n'.join(parts))
 f.save([['AGVFS 2001:1',pubs['2001:1'][1],'txt/AGVFS-2001-1.txt','base+amendments','last listed amendment AGVFS 2016:1 A1',base,date.today().isoformat()]])
if __name__=='__main__': main()
