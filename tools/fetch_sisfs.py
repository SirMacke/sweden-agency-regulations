#!/usr/bin/env python3
"""Fetch current SiS regulations."""
from pathlib import Path
import runpy,re
from datetime import date
shared=runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch,links=shared['Fetch'],shared['links']
COLL='SISFS'
LIST='https://www.stat-inst.se/om-sis/lagar-forordningar-forfattningar/sis-forfattningssamling/'
def main():
 f=Fetch(COLL)
 ls=list(links(f.get(LIST,'list.html').decode(errors='replace'),LIST))
 u=next(u for u,t in ls if t.startswith('Förteckning över Statens')); f.get(u,'register.pdf')
 docs={m[0]:(u,t) for u,t in ls if (m:=re.match(r'(?:SiSFS|SiSUVFS) \d{4}:\d+',t))}
 rows=[]
 for reg,(u,t) in docs.items():
  if reg in ('SiSUVFS 2024:2','SiSUVFS 2025:1'): continue
  fn=reg.replace(' ','-').replace(':','-')
  txt=f.pdf(u,fn+'-printed.pdf')
  print(reg,len(txt.strip()),[l for l in txt.splitlines() if re.search('träder i kraft|upphör att gälla|upphävs',l,re.I)][-3:],flush=True)
  if not txt.strip(): continue
  parts=[txt]
  if reg=='SiSUVFS 2024:1':
   for a in ('SiSUVFS 2024:2','SiSUVFS 2025:1'):
    v,_=docs[a]; text=f.pdf(v,a.replace(' ','-').replace(':','-')+'-printed.pdf')
    print(a,len(text.strip()),flush=True)
    parts.append('=== AMENDMENT '+a+' ===\n'+text)
  kind='base+amendments' if len(parts)>1 else 'base-only'
  note='last listed amendment SiSUVFS 2025:1' if len(parts)>1 else 'no amendments listed'
  if reg=='SiSUVFS 2024:1':
   v=next(v for v,label in ls if label.startswith('Konsoliderad version av SiSUVFS 2024:1'))
   con=f.pdf(v,fn+'-consolidated.pdf')
   print('consolidated',len(con.strip()),con[:350],flush=True)
   if len(con.strip())>1000:
    parts=[con]; kind='consolidated'; note='consolidated with SiSUVFS 2025:1'; u=v
   else:
    print('FAILED base and latest amendment unreadable',flush=True); continue
  (f.txt/(fn+'.txt')).write_text('\n'.join(parts))
  rows.append([reg,t,'txt/'+fn+'.txt',kind,note,u,date.today().isoformat()]); f.save(rows)
if __name__=='__main__': main()
