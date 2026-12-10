#!/usr/bin/env python3
"""Fetch Digg's current regulations."""
from pathlib import Path
import runpy
shared=runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch,links=shared['Fetch'],shared['links']
COLL='MDFFS'
LIST='https://www.digg.se/om-oss/forfattningssamling'
import re,html
from datetime import date

def content(page):
 parts=re.findall(r'<div class="sv-text-portlet-content">(.*?)</div>',page,re.S)
 return '\n'.join(html.unescape(re.sub('<[^>]+>',' ',re.sub(r'</(?:p|h[1-6]|li|tr)>','\n',p))) for p in parts)

def document(f, url, page, reg):
 pdfs=[u for u,t in links(page,url) if u.lower().endswith(".pdf")]
 if pdfs:
  return f.pdf(pdfs[0],reg.replace(" ","-").replace(":","-")+"-printed.pdf"), pdfs[0]
 return content(page),url

def main():
 f=Fetch(COLL)
 ls=list(links(f.get(LIST,'list.html').decode(errors='replace'),LIST))
 rows=[]
 for u,t in ls:
  if not t.startswith('Grundförfattning (MDFFS'): continue
  reg=re.search(r'MDFFS \d{4}:\d+',t).group(); fn=reg.replace(' ','-').replace(':','-')
  page=f.get(u,reg.split()[1].replace(':','-')+'.html').decode(errors='replace')
  txt,source=document(f,u,page,reg); title=html.unescape(re.search(r'<title>(.*?)</title>',page,re.S)[1]).strip()
  parent=u.rsplit('/',1)[0]+'/'
  am=[]
  for v,l in ls:
   if v.startswith(parent) and l.startswith('Ändringsförfattning'):
    a=re.search(r'MDFFS \d{4}:\d+',l).group(); p=f.get(v,a.replace(' ','-').replace(':','-')+'.html').decode(errors='replace'); at,au=document(f,v,p,a)
    print(a,len(at),[i.strip()[:160] for i in at.splitlines() if 'träder i kraft' in i],flush=True)
    if a == "MDFFS 2026:3": continue  # effective 2027-01-01
    am.append(a); txt+='\n=== AMENDMENT '+a+' ===\n'+at
  assert txt.strip(),reg
  print(reg,len(txt),[i.strip()[:160] for i in txt.splitlines() if 'träder i kraft' in i],flush=True)
  (f.txt/(fn+'.txt')).write_text(txt)
  rows.append([reg,title,'txt/'+fn+'.txt','base+amendments' if am else 'base-only','last effective amendment '+am[-1] if am else 'no effective amendments listed',source,date.today().isoformat()]); f.save(rows)
if __name__=='__main__': main()
