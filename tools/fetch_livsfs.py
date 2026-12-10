#!/usr/bin/env python3
"""Fetch current LIVSFS and SLVFS based on annual status tables."""
import runpy,re,html,sys
from pathlib import Path
from datetime import date
x=runpy.run_path(str(Path(__file__).with_name('fetch_valfs.py')));F=x['Fetch'];links=x['links'];LIST=x['INVENTORY']['LIVSFS']['url']
plain=lambda s:' '.join(html.unescape(re.sub('<[^>]+>',' ',s)).split())
def specs(f):
 ls=list(links(f.get(LIST,'list.html').decode(errors='replace'),LIST)); years={int(m[1]):u for u,t in ls if (m:=re.fullmatch('Föreskrifter i nummerordning (\\d{4})',t))}; base={}; am={}; other=[]
 for year,u in sorted(years.items(),reverse=True):
  s=f.get(u,'current.html' if year==2026 else f'{year}.html').decode(errors='replace'); found=0
  for row in re.findall(r'<tr\b[^>]*>(.*?)</tr>',s,re.S|re.I):
   c=re.findall(r'<td\b[^>]*>(.*?)</td>',row,re.S|re.I)
   if len(c)!=3:continue
   nums=[(v,t) for v,t in links(c[0],u) if re.fullmatch(r'(?:(?:LIVSFS|SLVFS|SLV FS)\s*)?\d{4}:\d+',t,re.I)]
   if not nums:continue
   url,reg=nums[0];reg=reg.replace('SLV FS','SLVFS'); reg=reg if ' ' in reg else ('LIVSFS ' if year>=2002 else 'SLVFS ')+reg; status=plain(c[1]); title=plain(c[2]); found+=1
   if re.search(r'upphävd|upphör(?:de)? att gälla|upphävs|träder i kraft',status,re.I) and not re.search(r'Gällande',status,re.I):continue
   if re.search(r'upphävd|upphör(?:de)? att gälla|upphävs|inte gällande|ej gällande',status,re.I):continue
   m=re.search(r'Ändrar(?:/omtryck)?\s+((?:LIVSFS|SLVFS|SLV FS)\s*\d{4}:\d+)',status,re.I)
   if m:am.setdefault(m[1].replace('SLV FS','SLVFS'),[]).append((reg,url));continue
   if re.search(r'upphävande|^allmänna råd',title,re.I):continue
   if re.search(r'Gällande',status,re.I) or reg=='LIVSFS 2022:12' or status=='' and year==2026:base[reg]=(url,title,status)
   else:other.append((reg,status,title))
  print(year,found,flush=True)
 return base,am,other

def main():
 f=F('LIVSFS'); base,am,other=specs(f);print('BASE',len(base),'other',len(other),flush=True)
 for r in other:print('OTHER',r,flush=True)
 rows=[];gaps=[]
 for reg,(url,title,status) in sorted(base.items()):
  fn=reg.replace(' ','-').replace(':','-'); versions=sorted(am.get(reg,[]),key=lambda item:tuple(map(int,item[0].split()[-1].split(':')))); parts=[]; failure=[]; consolidated=False
  if '.pdf' not in url.lower():
   detail=f.get(url,fn+'-detail.html').decode(errors='replace'); choices=list(links(detail,url)); kons=next((u for u,t in choices if reg in t and 'konsoliderad' in t.lower() and '.pdf' in u.lower()),None)
   if kons:url=kons;versions=[];consolidated=True
  for i,(reg2,u) in enumerate([(reg,url)]+versions):
   try:
    rawname=reg2.replace(' ','-').replace(':','-');
    if '.pdf' not in u.lower():
     detail=f.get(u,rawname+'-detail.html').decode(errors='replace'); u=next(v for v,l in links(detail,u) if l.startswith(reg2) and '.pdf' in v.lower() and 'konsoliderad' not in l.lower())
    t=f.pdf(u,rawname+('-consolidated' if consolidated and i==0 else '')+'.pdf');assert len(t.strip())>100,'no text';parts.append(t if i==0 else '=== AMENDMENT '+reg2+' ===\n'+t)
   except Exception as e:
    failure.append(f'{reg2}: {e}');print('GAP',failure[-1],flush=True)
    if i==0:break
  if failure:gaps.extend(failure)
  if not parts:continue
  (f.txt/(fn+'.txt')).write_text('\n'.join(parts));rows.append([reg,title,'txt/'+fn+'.txt','consolidated' if consolidated else ('base+amendments' if versions else 'base-only'),'official consolidation' if consolidated else 'listed amendments '+', '.join(r for r,u in versions)+('; GAPS '+', '.join(failure) if failure else ''),url,date.today().isoformat()]);f.save(rows);print(reg,flush=True)
 (f.out/'REPORT.md').write_text(f'# LIVSFS\n- Own static annual tables 1995–2026; only Gällande rows, amendment rows attached when listed, future and repealed omitted. {len(base)} base rows; {len(rows)} extracted.\n- Gaps: {len(gaps)}: {gaps}.\n- Unclassified statuses: {len(other)}; see fetch log.\n')
if __name__=='__main__':main()
