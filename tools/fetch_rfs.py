#!/usr/bin/env python3
"""RFS: October 2026 official numerical register, matched to Riksdagen open-data printed PDFs."""
import csv, json, re, runpy, subprocess
from pathlib import Path
from datetime import date
s=runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch=s['Fetch']
REGISTER='https://www.riksdagen.se/sv/dokument-och-lagar/dokument/foreskrifter-i-riksdagsforvaltningens-forfattningssamling/numeriskt-register-over-gallande-rfs-forfattningar_zzd4reg/'
API='https://data.riksdagen.se/dokumentlista/?doktyp=rfs&utformat=json&sz=500'
# Transcribed from the register; omit 1996:4 (repealed, retained only for transitions).
SPECS={
'1983:1':['1991:2'], '1983:6':[], '1984:2':[], '1985:1':[], '1988:1':['1998:4'], '1988:2':[], '1992:3':[], '1995:1':[], '1998:2':[], '1998:5':[],
'2000:6':[], '2001:4':[], '2002:6':[], '2003:1':[], '2004:7':['2005:8','2009:3','2026:4'], '2006:5':['2011:12'],
'2009:1':['2012:10','2018:4'], '2011:6':[], '2011:10':['2014:4','2018:3','2019:7','2023:2'], '2012:1':['2014:8','2015:4','2026:2'], '2012:7':[], '2013:8':['2021:5'], '2014:2':['2019:12'], '2014:3':['2018:8','2021:7','2023:1'], '2015:7':['2020:7'], '2016:2':[], '2016:3':['2019:3'], '2016:4':[], '2016:6':[], '2016:7':[], '2016:8':['2020:1'], '2017:4':['2019:6','2021:9'], '2018:7':['2025:3'], '2019:1':['2021:6','2022:2','2024:3','2026:6'], '2022:1':['2023:4','2023:5','2024:1','2024:2','2025:2','2026:1','2026:3','2026:7'], '2025:1':['2025:4'], '2026:5':[]}
# Include the register's normative tillkännagivande and stadgar.
# 2004:7 and 2006:5 are scanned starting from the official reprint, superseding previous text.
REPRINT={'2004:7':'2005:8','2006:5':'2011:12'}
def main():
 f=Fetch('RFS'); f.get(REGISTER,'register.html')
 first=json.loads(f.get(API,'api.json'))['dokumentlista']; docs=first['dokument'][:]
 for p in range(2,int(first['@sidor'])+1): docs+=json.loads(f.get(API+'&p='+str(p),f'api-{p}.json'))['dokumentlista']['dokument']
 idx={}; corrections={}; full={}
 for d in docs:
  n=d['rm']+':'+d['beteckning']; typ=d['subtyp']; files=(d['filbilaga'] or {}).get('fil',[])
  if typ in ('Grund','Ändring','Omtryck') and files: idx[n]=d
  if typ=='Rättelseblad' and files: corrections[n]=d
  if typ=='Fulltext' and files: full[n]=d
 rows=[]; gaps=[]; urls=[]
 for n,am in SPECS.items():
  if n=='2025:1':
   # The printed base and previous online consolidation now return 404;
   # the current consolidation already incorporates the future RFS 2026:8.
   corpus=f.out.parent/'_lagar'
   ref=subprocess.check_output(['git','-C',str(corpus),'rev-parse','HEAD'],text=True).strip()
   md=subprocess.check_output(['git','-C',str(corpus),'show','HEAD:corpus/agency/regulations/rfs-2025-1.md'],text=True)
   assert 'amended_through: "RFS 2025:4"' in md
   fn='RFS-2025-1.txt'; (f.txt/fn).write_text(md.split('## Författningstext',1)[1])
   rows.append(['RFS '+n,full[n]['titel'],'txt/'+fn,'consolidated',f'lagar {ref[:7]}, collected 2026-10-30; consolidated through RFS 2025:4; newer consolidation incorporates future RFS 2026:8','https://data.riksdagen.se/dokument/HDD41f364.html','2026-10-30']); f.save(rows)
   continue
  ids=[n]+am
  if n in REPRINT: ids=ids[ids.index(REPRINT[n]):]
  parts=[]; failed=[]; source=''; title=idx.get(n,{}).get('titel','')
  for a in ids:
   if a=='2014:8':
    # This printed amendment timed out twice; use the official fulltext below.
    failed.append(a+': print PDF timed out twice'); continue
   d=idx.get(a)
   if not d: failed.append(a+': not in open data'); continue
   if d['datum']>date.today().isoformat(): continue
   for document in [d]+([corrections[a]] if a in corrections else []):
    url=next(x['url'] for x in document['filbilaga']['fil'] if x['typ']=='pdf').replace('http:','https:')
    fn='RFS-'+a.replace(':','-')+('-correction' if document['subtyp']=='Rättelseblad' else '')+'.pdf'
    try:
     txt=f.pdf(url,fn)
     if len(txt.strip())<100: raise ValueError('no usable text layer')
     if not parts: source=url
     parts.append(('=== AMENDMENT RFS '+a+' ===\n' if parts else '')+txt); urls.append([n,a,url,fn]); print(n,a,len(txt),flush=True)
    except Exception as e: failed.append(f'{a}: {url} {e}')
  kind='base+amendments' if len(parts)>1 or n in REPRINT else 'base-only'
  if (not parts or failed) and n in full and n!='2025:1':
   d=full[n]; url=next(x['url'] for x in d['filbilaga']['fil'] if x['typ']=='pdf').replace('http:','https:')
   try:
    txt=f.pdf(url,'RFS-'+n.replace(':','-')+'-full.pdf')
    if len(txt.strip())>100: parts=[txt]; source=url; kind='consolidated'; failed=[]
   except Exception as e: failed.append(f'fulltext {url}: {e}')
  if failed: gaps.append((n,'; '.join(failed)))
  if not parts or any(x.startswith(ids[0]+':') for x in failed): continue
  fn='RFS-'+n.replace(':','-')+'.txt'; (f.txt/fn).write_text('\n'.join(parts))
  note='printed '+('omtryck '+REPRINT[n] if n in REPRINT else 'base')+'; listed amendments '+(', '.join(am) or 'none')
  if kind=='consolidated': note='official fulltext; listed amendments '+(', '.join(am) or 'none')
  if failed: note+='; incomplete: '+'; '.join(failed)
  rows.append(['RFS '+n,title,'txt/'+fn,kind,note,source,date.today().isoformat()]); f.save(rows)
 with (f.out/'printed.csv').open('w') as h: csv.writer(h).writerows(urls)
 with (f.out/'gaps.csv').open('w') as h: csv.writer(h).writerows(gaps)
 print('in scope',len(SPECS),'scanned',len(rows),'gaps',gaps)
if __name__=='__main__': main()
