#!/usr/bin/env python3
"""Fetch Lantmäteriet's published regulations in force, including LMVFS."""
from pathlib import Path
import runpy,re,html
from datetime import date
shared=runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch,links=shared['Fetch'],shared['links']
COLL='LMFS'
LIST='https://www.lantmateriet.se/sv/Om-Lantmateriet/Rattsinformation/Foreskrifter/'
def main():
 f=Fetch(COLL)
 page=f.get(LIST,'list.html').decode().split('Gällande föreskrifter',1)[1].split('Upphävda föreskrifter',1)[0]
 items={}; amendments={}
 for m in re.finditer(r'<h3[^>]*>(.*?)</h3>(.*?)(?=<h3|$)',page,re.S):
  h,block=m.groups()
  reg=re.search(r'LMV?FS \d{4}:\s*\d+',h)
  if not reg: continue
  reg=reg.group()
  u,label=next((u,t) for u,t in links(block,LIST) if '.pdf' in u.lower())
  title=' '.join(html.unescape(re.sub(r'<[^>]*>',' ',block.split('<a ',1)[0])).split())
  if reg in ('LMFS 2026:4','LMFS 2024:1'): continue
  if 'om ändring' in title:
   target=re.search(r'\((?:(LMV?FS)\s+)?(\d{4}:\d+)\)',title)
   assert target,(reg,title)
   base=(target[1] or 'LMFS')+' '+target[2]
   amendments.setdefault(base,[]).append((reg,u))
  else: items[reg]=(title,u)
 assert set(amendments)<=set(items),set(amendments)-set(items)
 rows=[]
 for reg,(title,u) in items.items():
  fn=reg.replace(' ','-').replace(':','-')
  parts=[f.pdf(u,fn+'-base.pdf')]
  if not parts[0].strip():
   print('FAILED empty text',reg,flush=True); continue
  ams=list(reversed(amendments.get(reg,[])))
  for am,v in ams:
   parts.append('=== AMENDMENT '+am+' ===\n'+f.pdf(v,am.replace(' ','-').replace(':','-')+'-printed.pdf'))
  (f.txt/(fn+'.txt')).write_text('\n'.join(parts))
  rows.append([reg,title,'txt/'+fn+'.txt','base+amendments' if ams else 'base-only','last amendment '+ams[-1][0] if ams else 'no amendments listed',u,date.today().isoformat()])
  f.save(rows); print(reg,len(''.join(parts)),flush=True)
if __name__=='__main__': main()
