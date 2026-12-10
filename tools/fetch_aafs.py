#!/usr/bin/env python3
"""ÅFS: current September register, newest consolidated text where listed, otherwise printed base."""
import runpy,re,csv,sys
from pathlib import Path
from datetime import date
x=runpy.run_path(str(Path(__file__).with_name('fetch_valfs.py')));F=x['Fetch'];links=x['links'];LIST=x['INVENTORY']['ÅFS']['url']
REG='https://www.aklagare.se/globalassets/dokument/afs-forfattningssamling-alla-utom-konsoliderade/regelforteckning-september-2026.pdf'
def maplinks(f):
 ls=list(links(f.get(LIST,'list.html').decode(errors='replace'),LIST)); maps={}
 for name,label in [('current','Gällande författningar i dess nuvarande lydelse'),('base','Gällande grundförfattningar'),('amends','Ändringsförfattningar')]:
  u=next(v for v,t in ls if t==label); s=f.get(u,name+'.html').decode(errors='replace'); maps[name]={}
  for v,t in links(s,u):
   if (m:=re.match(r'ÅFS (\d{4}):0*(\d+)\b',t)) and '/globalassets/' in v:maps[name]['ÅFS '+m[1]+':'+m[2]]=(v,t)
 # unfiltered listing contains post-register changes, and more cards
 maps['all']={}
 for v,t in ls:
  if (m:=re.match(r'ÅFS (\d{4}):0*(\d+)\b',t)) and '/globalassets/' in v:maps['all']['ÅFS '+m[1]+':'+m[2]]=(v,t)
 return maps

def main():
 f=F('AAFS'); maps=maplinks(f);t=f.pdf(REG,'register.pdf');(f.raw/'register.txt').write_text(t); parts=re.split(r'(?m)^Grundförfattning\s+(ÅFS \d{4}:\d+)\s+',t); rows=[];gaps=[]
 for i in range(1,len(parts),2):
  reg=parts[i];body=parts[i+1];title=' '.join(body.split('Bemyndigande')[0].split());
  if 'allmänna råd' in title.lower() and 'föreskrifter' not in title.lower():continue
  d=maps['current'].get(reg) or maps['base'].get(reg) or maps['all'].get(reg);kind='consolidated' if reg in maps['current'] else 'base-only'
  am=[n for n in dict.fromkeys(re.findall(r'Ändringsförfatt-\s*ning\s+(ÅFS \d{4}:\d+)',body)) if n!=reg]
  if not d:gaps.append(reg);continue
  u,_=d;fn=reg.replace(' ','-').replace(':','-')
  try:s=f.pdf(u,fn+('-consolidated' if kind=='consolidated' else '')+'.pdf');assert len(s.strip())>100,'no native text'
  except Exception as e:gaps.append(reg+': '+str(e));continue
  note='official current page; register 2026-09-30; listed amendments '+', '.join(am)
  if reg=='ÅFS 2007:3':note+='; consolidated 2026-12-01 (ÅFS 2026:3)'
  if kind=='base-only' and am:note+='; amendments not incorporated'
  (f.txt/(fn+'.txt')).write_text(s);rows.append([reg,title,'txt/'+fn+'.txt',kind,note,u,date.today().isoformat()]);f.save(rows);print(reg,kind,flush=True)
 (f.out/'REPORT.md').write_text(f'# ÅFS\n- Own September 2026 register, excludes two advice-only acts and the obsolete entries on the consolidated page. {len(rows)} texts, {len(gaps)} gaps {gaps}. Consolidated page includes Dec update of 2007:3.\n')
if __name__=='__main__':main()
