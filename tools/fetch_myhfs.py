#!/usr/bin/env python3
"""Fetch MYHFS's current list, excluding repeal and amendment-only documents."""
import runpy,re,sys
from pathlib import Path
from datetime import date
x=runpy.run_path(str(Path(__file__).with_name('fetch_valfs.py')));F=x['Fetch'];links=x['links'];LIST=x['INVENTORY']['MYHFS']['url']+'/gallande-foreskrifter-och-allmanna-rad'
def main():
 f=F('MYHFS'); ls=list(links(f.get(LIST,'current.html').decode(errors='replace'),LIST)); specs={};am={}
 for u,t in ls:
  m=re.search(r'MYHFS-nummer\s*:?\s*(\d{4}:\d+)',t)
  if not m or '.pdf' not in u.lower():continue
  num=m[1]; title=t.split('(pdf,')[0].strip(); date_match=re.search(r'I kraft:\s*(\d{4}-\d\d-\d\d)',t)
  if date_match and date_match[1]>date.today().isoformat():continue
  if re.search(r'upphävande av|^upphävande|^allmänna råd',title,re.I):continue
  if re.search(r'om ändring',title,re.I):
   base=re.search(r'MYHFS\s+(\d{4}:\d+)',title); 
   if base:am.setdefault(base[1],[]).append((num,u))
  else:specs[num]=(u,title)
 rows=[];gaps=[]
 for n,(u,t) in specs.items():
  reg='MYHFS '+n; fn='MYHFS-'+n.replace(':','-');parts=[]; al=am.get(n,[])
  try:
   for i,(n2,url) in enumerate([(n,u)]+al):
    s=f.pdf(url,fn+f'-{i}.pdf');assert len(s.strip())>100,'no native text';parts.append(s if i==0 else '=== AMENDMENT MYHFS '+n2+' ===\n'+s)
  except Exception as e:
   if not rows:raise
   gaps.append(reg+' '+str(e));continue
  (f.txt/(fn+'.txt')).write_text('\n'.join(parts));rows.append([reg,t,'txt/'+fn+'.txt','base+amendments' if al else 'base-only','listed amendments '+', '.join(n2 for n2,url in al),u,date.today().isoformat()]);f.save(rows);print(reg,flush=True)
 (f.out/'REPORT.md').write_text(f'# MYHFS\n- Current list {LIST}; repeal acts and future dates omitted; amendments attached to bases. {len(specs)} bases, {len(rows)} extracted.\n- Gaps: {gaps}.\n')
if __name__=='__main__':main()
