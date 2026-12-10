#!/usr/bin/env python3
"""Swedac current index, official Markdown dated metadata and printed PDFs for nonconverted texts."""
import csv, html, re, runpy
from datetime import date
from pathlib import Path
from urllib.parse import urljoin
s=runpy.run_path(str(Path(__file__).with_name('fetch_afs.py'))); Fetch=s['Fetch']
LIST='https://regelverk.swedac.se/foreskrifter/'
def main():
 f=Fetch('STAFS'); page=f.get(LIST,'list.html').decode(); docs={}; gaps=[]; future=[]; rows=[]; printed=[]; bases={}; amendments={}
 for r in re.findall(r'<tr>(.*?)</tr>',page,re.S):
  cells=re.findall(r'<td>(.*?)</td>',r,re.S)
  if len(cells)!=2: continue
  m=re.search(r'href="([^"]*stafs-[\d-]+)\.html"',cells[0])
  if not m: continue
  url=urljoin(LIST,m.group(1)); n=m.group(1).split('/')[-1]; title=html.unescape(re.sub('<[^>]+>','',cells[1])); reg='STAFS '+n[6:].replace('-',':'); is_am='om ändring' in title.lower()
  if not is_am: bases[reg]=title
  try:
   md=f.get(url+'.md',n+'.md').decode(); meta,body=md.split('---',2)[1:];
   effective=re.search(r'^verkstallande:\s*(\d{4}-\d{2}-\d{2})',meta,re.M)
   if effective and effective.group(1)>date.today().isoformat():
    future.append((reg,effective.group(1))); bases.pop(reg,None); continue
   if is_am:
    target=re.search(r'^andrar:\s*(?:STAFS )?(\d{4}:\d+)',meta,re.M)
    if not target: target=re.search(r'\((?:STAFS )?(\d{4}:\d+)\)',title)
    if not target: raise ValueError('cannot identify amended regulation')
    amendments.setdefault('STAFS '+target.group(1),[]).append(reg)
   if 'markdown_konverterad: false' in meta or len(body.strip())<200:
    body=f.pdf(url+'.pdf',n+'.pdf')
   # Convert Markdown links to their visible labels so the scanner sees (YYYY:N).
   body=re.sub(r'\[([^\]\n]+)\]\([^\)\n]+\)',r'\1',body)
   body=body.replace('**','').replace('__','')
   if len(body.strip())<100: raise ValueError('no usable text layer')
   docs[reg]=(body,url+'.html',url+'.pdf'); print(reg,len(body),flush=True)
  except Exception as e: gaps.append((reg,url,str(e))); print(reg,repr(e),flush=True)
 def num(reg):return tuple(map(int,reg.split()[1].split(':')))
 for reg,title in sorted(bases.items(),key=lambda t:num(t[0])):
  if reg not in docs: continue
  aa=sorted(amendments.get(reg,[]),key=num); parts=[docs[reg][0]]
  for a in aa:
   if a in docs: parts+=['=== AMENDMENT '+a+' ===\n'+docs[a][0]]
  fn=reg.replace(' ','-').replace(':','-')+'.txt'; (f.txt/fn).write_text('\n'.join(parts))
  rows.append([reg,title,'txt/'+fn,'base+amendments' if aa else 'base-only','official text with listed effective amendments '+(', '.join(aa) or 'none'),docs[reg][1],date.today().isoformat()]); f.save(rows)
  for a in [reg]+aa:
   if a in docs: printed.append([reg,a,docs[a][2]])
 with (f.out/'printed.csv').open('w') as h: csv.writer(h).writerows(printed)
 with (f.out/'gaps.csv').open('w') as h: csv.writer(h).writerows(gaps)
 print('in scope',len(bases),'scanned',len(rows),'future',future,'gaps',gaps,flush=True)
if __name__=='__main__': main()
