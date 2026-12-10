#!/usr/bin/env python3
"""Sjöfartsverket: follow systematic register's static subject tables and amendments."""
import runpy,re,sys,html
from pathlib import Path
from datetime import date
x=runpy.run_path(str(Path(__file__).with_name('fetch_valfs.py'))); Fetch=x['Fetch'];links=x['links'];LIST=x['INVENTORY']['SJÖFS']['url']
plain=lambda s:' '.join(html.unescape(re.sub('<[^>]+>',' ',s)).split())
def specs(f):
 items={}
 ls=list(links(f.get(LIST,'list.html').decode(errors='replace'),LIST))
 for i,(u,t) in enumerate((u,t) for u,t in ls if '/systematisk-forteckning-n/' in u and u!=LIST):
  if not t or '#' in u:continue
  s=f.get(u,f'sub-{i}.html').decode(errors='replace')
  for row in re.findall(r'<tr\b[^>]*>(.*?)</tr>',s,re.S|re.I):
   cells=re.findall(r'<td\b[^>]*>(.*?)</td>',row,re.S|re.I)
   if len(cells)!=2:continue
   a,b=cells; aa=[(v,l) for v,l in links(a,u) if re.fullmatch(r'\d{4}:[A-Z]?\d+',l)]
   if not aa or re.search('upphävd|upphört|träder i kraft.*2027',plain(a),re.I):continue
   base,num=aa[0]; title=plain(re.split(r'</p>',b,1)[0]).strip()
   if re.search(r'^bekantgörande|^tillkännagivande|om upphävande|^upphävande|^allmänna råd|^avtal mellan',title,re.I):continue
   am=[(v,l) for v,l in links(b,u) if re.fullmatch(r'\d{4}:[A-Z]?\d+',l) or l=='Rättelseblad']
   reg='SJÖFS '+num
   if reg=='SJÖFS 2006:1':continue # explicitly repealed in the skrov table
   items.setdefault(reg,(reg,title,base,am))
 return list(items.values())
def main():
 f=Fetch('SJOFS'); ss=specs(f); print('LIST',len(ss),flush=True);rows=[];gaps=[]
 for reg,title,base,am in ss:
  print(reg,title[:120],len(am),flush=True); fn=reg.replace(' ','-').replace(':','-');parts=[];failure=[]
  for i,(url,label) in enumerate([(base,reg)]+am):
   try:
    t=f.pdf(url,fn+(f'-{i}' if i else '')+'.pdf')
    if len(t.strip())<30:raise ValueError('no native text')
    parts.append(t if i==0 else '=== AMENDMENT SJÖFS '+label+' ===\n'+t)
   except Exception as e:failure.append(f'{label}: {e}'); print('GAP',label,str(e)[:130],flush=True)
  if failure:gaps.append(reg+' ('+'; '.join(failure)+')')
  if not parts or failure and failure[0].startswith(reg+':'):continue
  (f.txt/(fn+'.txt')).write_text('\n'.join(parts)); rows.append([reg,title,'txt/'+fn+'.txt','base+amendments' if am else 'base-only','listed amendments '+', '.join(l for v,l in am)+(('; GAPS '+', '.join(failure)) if failure else ''),base,date.today().isoformat()]);f.save(rows)
 (f.out/'REPORT.md').write_text(f'# SJÖFS\n- Own static systematic list, subject tables; omitted rows marked upphävd and notices. Includes older letter-number designations. {len(ss)} rows, {len(rows)} texts.\n- Missing original or amendment text ({len(gaps)}): '+ '; '.join(gaps)+'\n')
if __name__=='__main__':main()
