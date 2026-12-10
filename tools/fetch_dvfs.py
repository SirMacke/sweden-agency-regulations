#!/usr/bin/env python3
"""Use lagar text against Domstolsverket's February 2026 official in-force list."""
import csv,re,runpy,json
from pathlib import Path
x=runpy.run_path(str(Path(__file__).with_name('fetch_valfs.py'))); importer=runpy.run_path(str(Path(__file__).with_name('fetch_rafs.py'))); REG='https://www.domstol.se/globalassets/filer/gemensamt-innehall/for-professionella-aktorer/dvfs/domstolsverkets-forteckning-enligt-18-c--forfattningssamlingsforordningen-2026.pdf'
def main():
 f=x['Fetch']('DVFS');t=f.pdf(REG,'register.pdf');(f.raw/'register.txt').write_text(t)
 importer['main']('DVFS','JavaScript register; filter lagar against official annual register of regulations in force, 2026-02-17')
 manifest={k['label']:k['url'] for e in json.loads((f.out.parent/'_lagar/sources/agency-pdf-manifest.json').read_text())['entries'] for k in e['files'] if k['label'].startswith('DVFS ')}; rows=list(csv.DictReader((f.out/'docs.csv').open())); d={r['reg']:r for r in rows}; keep=[]; gaps=[]; omitted=[]; sections=re.split(r'(?m)^\s*(\d{4}:\d+)\s+(?=[A-ZÅÄÖ])',t)
 for i in range(1,len(sections),2):
  reg='DVFS '+sections[i]; body=sections[i+1]; title=body.split('Bemyndigande:')[0]
  if re.search(r'upphävande|upphörande|allmänna råd',title,re.I) and ('föreskrifter och allmänna råd' not in title.lower()):continue
  if reg not in d:gaps.append(reg);continue
  r=d[reg]; a=re.findall(r'(?m)^DVFS\s+(\d{4}:\d+),',body)
  if a:
   r['version_note']+='; official register amendments '+', '.join('DVFS '+n for n in a)
   src=f.out/r['text_file'];parts=[src.read_text()];failed=[]
   for n in a:
    rr=d.get('DVFS '+n)
    if rr is not None: tt=(f.out/rr['text_file']).read_text()
    else:
     try: tt=f.pdf(manifest['DVFS '+n],'DVFS-'+n.replace(':','-')+'.pdf'); assert len(tt.strip())>100
     except Exception:failed.append(n);continue
    parts.append('=== AMENDMENT DVFS '+n+' ===\n'+tt)
   if failed:r['version_note']+='; missing amendments '+', '.join(failed)
   if len(parts)>1:r['text_kind']='base+amendments';src.write_text('\n'.join(parts))
  keep.append(r)
 with (f.out/'docs.csv').open('w',newline='') as p:w=csv.DictWriter(p,rows[0].keys());w.writeheader();w.writerows(keep)
 with (f.out/'REPORT.md').open('a') as p:p.write(f'\n- Filtered to official annual register ({REG}): {len(keep)} current base texts incl. Notarienämnden; {len(gaps)} missing: {gaps}. Register dated 2026-02-17; lagar has only DVFS 2026:1 in 2026.\n')
 print('filtered',len(keep),gaps)
if __name__=='__main__':main()
