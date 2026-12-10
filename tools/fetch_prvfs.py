#!/usr/bin/env python3
"""Official PRV A1 and A2 lists; attach amendments and exclude repeal/notice acts."""
import runpy,re,html
from pathlib import Path
from datetime import date
x=runpy.run_path(str(Path(__file__).with_name('fetch_valfs.py'))); F=x['Fetch']; links=x['links']; LIST=x['INVENTORY']['PRVFS']['url']
def main():
 f=F('PRVFS'); ls=list(links(f.get(LIST,'list.html').decode(errors='replace'),LIST)); spec={};am={};partial={}
 for n in ('a1','a2'):
  u=next(v for v,t in ls if f'/avdelning-{n}---' in v); s=f.get(u,n+'.html').decode(errors='replace')
  for p in re.findall(r'<p\b[^>]*>(.*?)</p>',s,re.S|re.I):
   l=[(v,'PRVFS '+m[1]+':'+m[2]) for v,t in links(p,u) if '.pdf' in v.lower() and (m:=re.match(r'(?:PRVFS\s+)?(\d{4}):\s*(\d+)',t))]
   if not l:continue
   title=' '.join(html.unescape(re.sub('<[^>]+>',' ',p)).split()); baseurl,reg=l[0]
   if reg=='PRVFS 2023:1':am.setdefault('PRVFS 1977:1',[]).append((baseurl,reg));continue
   if n=='a2':
    if reg=='PRVFS 2023:2':am.setdefault('PRVFS 2009:11',[]).append((baseurl,reg))
    continue
   if re.search(r'tillkännagivande|föreskrif?n?t? om upphävande|föreskrifter om upphävande',title,re.I):continue
   spec[reg]=(baseurl,title);am.setdefault(reg,[]).extend(l[1:])
 rows=[];gaps=[]
 for reg,(url,title) in spec.items():
  fn=reg.replace(' ','-').replace(':','-'); parts=[];fail=[];a=list(dict.fromkeys(am.get(reg,[])))
  for i,(u,n) in enumerate([(url,reg)]+a):
   try:
    t=f.pdf(u,n.replace(' ','-').replace(':','-')+'.pdf');assert len(t.strip())>100,'no native text';parts.append(t if i==0 else '=== AMENDMENT '+n+' ===\n'+t)
   except Exception as e:
    fail.append(n+': '+str(e));print('GAP',fail[-1],flush=True)
    if i==0:break
  gaps.extend(fail)
  if not parts:continue
  (f.txt/(fn+'.txt')).write_text('\n'.join(parts));rows.append([reg,title,'txt/'+fn+'.txt','base+amendments' if a else 'base-only','listed amendments '+', '.join(n for u,n in a)+('; GAPS '+', '.join(fail) if fail else ''),url,date.today().isoformat()]);f.save(rows);print(reg,flush=True)
 (f.out/'REPORT.md').write_text(f'# PRVFS\n- Own A1/A2 official lists, excluded notices and pure repeal, attached partial repeal PRVFS 2023:1 to 1977:1. {len(spec)} bases, {len(rows)} texts; gaps {gaps}.\n')
if __name__=='__main__':main()
