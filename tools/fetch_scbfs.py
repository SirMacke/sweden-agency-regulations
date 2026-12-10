#!/usr/bin/env python3
"""Fetch SCB-FS printed texts and apply listed amendment/repeal histories."""
from pathlib import Path
import runpy,re,html
from datetime import date
shared=runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch,links=shared['Fetch'],shared['links']
COLL='SCBFS'
LIST='https://www.scb.se/om-scb/scbs-verksamhet/regelverk-och-policyer/foreskrifter/'
def normal(s):
 m=re.search(r'(\d{4}):(\d+)',s)
 return m[1]+':'+str(int(m[2])) if m else None
def main():
 f=Fetch(COLL)
 page=f.get(LIST,'list.html').decode()
 items={}; ams={}; repealed=set(); pure=set()
 for tr in re.findall(r'<tr>(.*?)</tr>',page,re.S):
  c=[' '.join(html.unescape(re.sub('<[^>]*>',' ',v)).split()) for v in re.findall(r'<td>(.*?)</td>',tr,re.S)]
  if not c or not c[0].startswith('SCB-FS'): continue
  n=normal(c[0]); u,t=next(links(tr,LIST)); items[n]=(u,t)
  if 'upphäv' in t.lower() or 'upphör att gälla' in t.lower() or 'Upphörande' in t or 'Upphävandeföreskrift' in c:
   pure.add(n)
   if target:=normal(t): repealed.add(target)
  elif 'om ändring' in t.lower():
   if target:=normal(t): ams.setdefault(target,[]).append(n)
   else: print('UNLINKED amendment',n,t,flush=True)
   pure.add(n)
 # Official-statistics regulations are listed on a separate linked page.
 off=next(u for u,t in links(page,LIST) if t.startswith('SCB:s föreskrifter för Sveriges'))
 for u,t in links(f.get(off,'officiell.html').decode(),off):
  m=re.search(r'/scb-fs-(\d{4})(\d{2})/$',u)
  if not m: continue
  n=m[1]+':'+str(int(m[2])); items[n]=(u,t)
  if 'om ändring' in t.lower():
   target=normal(t)
   if target: ams.setdefault(target,[]).append(n); pure.add(n)
 # Some website titles omit the amendment wording or the base number.
 for n,k in [('2025:7','2017:5'),('2024:12','2017:5'),('2023:23','2021:33')]:
  pure.add(n); ams.setdefault(k,[]).append(n)

 for n in ('1998:7','1997:15','2020:6'): pure.add(n)
 def read(n):
  u,t=items[n]; fn='SCB-FS-'+n.replace(':','-')
  b=f.get(u,fn+'.html')
  if b.startswith(b'%PDF'):
   (f.raw/(fn+'.pdf')).write_bytes(b); v=u
  else:
   ls=[(v,l) for v,l in links(b.decode(errors='replace'),u) if '.pdf' in v.lower() or '(pdf)' in l.lower()]
   if not ls: raise RuntimeError('no linked PDF '+n)
   key=n.replace(':','-')
   v,l=next(((v,l) for v,l in ls if re.search(r'scb[-_ ]?fs[-_ ]?'+re.escape(key),v.lower())),ls[0])
  f.get(v,fn+'.pdf')
  from pypdf import PdfReader
  pages=[]
  for page in PdfReader(f.raw/(fn+'.pdf')).pages:
   t=page.extract_text() or ''
   # Several SCB PDFs retain invisible templates for unrelated acts.
   # Keep header blocks belonging to this regulation, not older template text.
   heads=list(re.finditer(r'Statistiska centralbyråns\s+författningssamling',t,re.I))
   if len(heads)>1:
    parts=[]
    for i,h in enumerate(heads):
     block=t[h.start():heads[i+1].start() if i+1<len(heads) else len(t)]
     ident=re.search(r'SCB\s*-?\s*FS\s*(\d{4}:\s*\d+)',block,re.I)
     if ident and normal(ident[1].replace(' ',''))==n: parts.append(block)
    if parts: t='\n'.join(dict.fromkeys(parts))
   pages.append(t)
  return '\n'.join(pages),v
 # Obtain all texts listed, including standalone repeals, to identify bases no longer in force.
 texts={}
 for n in items:
  if n in repealed and n not in pure: continue
  try:
   t,v=read(n); texts[n]=(t,v); print(n,len(t),flush=True)
  except Exception as e:
   # Do not continue after access denial or automated access block.
   if 'HTTP Error 403' in str(e) or 'HTTP Error 429' in str(e) or 'robots.txt disallows' in str(e): raise
   print('FAILED',n,str(e)[:200],flush=True)
 # Repeal rules within the new regulation's final clauses.
 future={'2026:21','2026:20'}
 for n,(t,v) in texts.items():
  if n in future: continue
  for line in re.findall(r'(?is)(?:upphör|upphävs)[^.]{0,180}|[^.]{0,180}(?:upphör att gälla|ska upphöra att gälla)',t):
   for x in re.findall(r'SCB\s*-?\s*FS\s*(\d{4}:\s*\d+)',line,re.I):
    k=normal(x.replace(' ',''))
    if k!=n: repealed.add(k)
  if n=='2025:7':
   target=re.search(r'SCB\s*-?\s*FS\s*(\d{4}:\s*\d+)',t[100:1500],re.I)
   if target:
    k=normal(target[1].replace(' ',''))
    if k!=n: ams.setdefault(k,[]).append(n)
 print('REPEALED',sorted(repealed),'AMENDMENTS',ams,flush=True)
 rows=[]
 for n,(t,v) in texts.items():
  if n in pure or n in repealed or n in future or not t.strip(): continue
  reg='SCB-FS '+n; fn=reg.replace(' ','-').replace(':','-')
  a=[k for k in sorted(set(ams.get(n,[])),key=lambda x:tuple(map(int,x.split(':')))) if k in texts and k not in future]
  parts=[t]+['=== AMENDMENT SCB-FS '+k+' ===\n'+texts[k][0] for k in a]
  (f.txt/(fn+'.txt')).write_text('\n'.join(parts))
  rows.append([reg,items[n][1],'txt/'+fn+'.txt','base+amendments' if a else 'base-only','last amendment SCB-FS '+a[-1] if a else 'no amendments listed',v,date.today().isoformat()])
 f.save(rows)
if __name__=='__main__': main()
