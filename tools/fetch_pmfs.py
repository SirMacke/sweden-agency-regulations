#!/usr/bin/env python3
"""Fetch Polismyndighetens current printed regulation groups (PMFS/RPSFS)."""
from pathlib import Path
import runpy,re,html
from datetime import date
shared=runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch,links=shared['Fetch'],shared['links']
COLL='PMFS'
LIST='https://polisen.se/Lagar-och-regler/Polismyndighetens-forfattningssamling/'
def ident(t):
 m=re.search(r'(PMFS|RPSFS|SÄPOFS)\s+(\d{4})\s*[:-]\s*(\d+)',t,re.I)
 return m[1].upper()+' '+m[2]+':'+str(int(m[3])) if m else None
def main():
 f=Fetch(COLL); p=f.get(LIST,'list.html').decode()
 regurl=next((u for u,t in links(p,LIST) if 'regelförteckning' in t),None)
 if regurl: f.get(regurl,'regelforteckning.pdf')
 pages=[(LIST,p)]
 for u,t in links(p,LIST):
  if re.fullmatch(r'sida [2-9]\d* i listningen',t): pages.append((u,f.get(u,'list-'+t.split()[1]+'.html').decode()))
 rows=[]; seen=set()
 for pageurl,p in pages:
  for block in re.findall(r'<div class="c-regulation">(.*?)</li>',p,re.S):
   title=' '.join(html.unescape(re.sub('<[^>]*>',' ',re.search(r'<h3[^>]*>(.*?)</h3>',block,re.S)[1])).split())
   if 'allmänna råd' in title.lower() and 'föreskrift' not in title.lower(): continue
   # Current list groups base and each amending document with effective dates.
   docs=[]; cons=[]
   for h,b in re.findall(r'<h4[^>]*>(.*?)</h4>(.*?)(?=<h4|$)',block,re.S):
    ls=list(links(b,pageurl)); dates=re.findall(r'<time datetime="([^"]+)"',b)
    for i,(u,t) in enumerate(ls):
     reg=ident(t)
     if not reg: continue
     if i<len(dates) and dates[i]>date.today().isoformat(): continue
     if 'Sammanställd' in h: cons.append((reg,u))
     else: docs.append((reg,u,h))
   if not docs: print('NO CURRENT BASE',title[:100],flush=True); continue
   reg,u,h=docs[0]
   if 'Grundföreskrift' not in h or reg in seen: continue
   seen.add(reg); fn=reg.replace(' ','-').replace(':','-')
   parts=[]
   try:
    text=f.pdf(u,fn+'-base.pdf')
    if not text.strip(): print('FAILED empty text',reg,flush=True); continue
    parts.append(text)
    for a,v,h in docs[1:]:
     parts.append('=== AMENDMENT '+a+' ===\n'+f.pdf(v,a.replace(' ','-').replace(':','-')+'-printed.pdf'))
   except Exception as e:
    if 'HTTP Error 403' in str(e) or 'HTTP Error 429' in str(e) or 'robots.txt disallows' in str(e): raise
    print('FAILED',reg,str(e)[:150],flush=True); continue
   (f.txt/(fn+'.txt')).write_text('\n'.join(parts))
   rows.append([reg,title,'txt/'+fn+'.txt','base+amendments' if len(docs)>1 else 'base-only','last amendment '+docs[-1][0] if len(docs)>1 else 'no amendments listed',u,date.today().isoformat()]); f.save(rows)
   print(reg,len(text),len(docs),flush=True)
if __name__=='__main__': main()
