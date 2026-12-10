#!/usr/bin/env python3
"""Import pinned lagar records for batch 6 where the official list is not static."""
import runpy,csv,json,re,sys,subprocess
from pathlib import Path
from collections import Counter
from datetime import date
ROOT=Path(__file__).resolve().parents[1]
LAGAR=ROOT/'work/_lagar'
FIELDS=['reg','title','text_file','text_kind','version_note','source_url','retrieved']

def load(coll):
 slug={'RAFS':'ra-fs'}.get(coll,coll.lower())
 for p in sorted((LAGAR/'corpus/agency/regulations').glob(slug+'-*.md')):
  _,meta,body=p.read_text().split('---\n',2)
  yield {k:json.loads(v) for k,v in (l.split(': ',1) for l in meta.splitlines() if ': ' in l)},body

def main(coll='RAFS',reason='register requires JavaScript'):
 sha=subprocess.check_output(['git','-C',str(LAGAR),'rev-parse','HEAD'],text=True).strip(); out=ROOT/'work'/coll; (out/'txt').mkdir(parents=True,exist_ok=True)
 entries={e['number']:e for e in json.loads((LAGAR/'sources/agency-pdf-manifest.json').read_text())['entries']}
 rows=[]; gaps=[]; omitted=[]; unknown=[]; versions=[]
 for d,b in load(coll):
  reg=d['number']; title=d['title']; day=d['fetched_at'][:10]; t=b.partition('## Författningstext\n')[2].strip()
  if (d['repealed'] and d['repealed']<=date.today().isoformat()) or (d['in_force'] and d['in_force']>date.today().isoformat()) or re.search(r'\bom upphävande av\b',title,re.I) or ('allmänna råd' in title.lower() and 'föreskrift' not in title.lower()):
   omitted.append(reg); continue
  if not t or 'Texten är maskinläst (OCR)' in t[:400] or 'texten endast som pdf' in t[:400].lower() or 'textlager' in t[:250].lower() or len(t)<180:
   gaps.append(reg);continue
  m=re.match(r'Texten är hämtad ur pdf:en (.*?)\. Den tryckta författningssamlingen är den officiella versionen\.\s*',t,re.S); label=m.group(1) if m else ''
  if m:t=t[m.end():]
  t=t.replace('**','').replace('\\.','.').replace('\\\n','\n')
  kind='consolidated' if 'Version: Konsoliderad version' in b else 'base-only'
  files=entries.get(reg,{}).get('files',[]); candidates=[f for f in files if f['label']==label]
  if len(candidates)!=1 and kind=='consolidated':candidates=[f for f in files if re.search('konsolider|sammanställ',f['url']+' '+f['label'],re.I)]
  url=(candidates or files or [{'url':d['source']}])[0]['url']; note=f'lagar {sha[:7]}, collected {day}; {kind}'
  if d['amended_by']:note+='; listed amendments '+', '.join(d['amended_by'])
  if d['amended_by'] and kind=='base-only':versions.append(reg)
  if not d['in_force']:unknown.append(reg);note+='; entry into force date unknown'
  fn=reg.replace(' ','-').replace(':','-')+'.txt';(out/'txt'/fn).write_text(t+'\n');rows.append(dict(zip(FIELDS,[reg,title,'txt/'+fn,kind,note,url,day])))
 with (out/'docs.csv').open('w',newline='') as f:w=csv.DictWriter(f,FIELDS);w.writeheader();w.writerows(rows)
 (out/'REPORT.md').write_text(f'# {coll}\n- Own fetch: {reason}.\n- Text: lagar commit {sha}, collected dates in docs.csv; known repealed, future, pure repeal and advice-only excluded.\n- {len(rows)} texts: {dict(Counter(r["text_kind"] for r in rows))}.\n- Gaps: {len(gaps)}: {", ".join(gaps) or "none"}.\n- Excluded {len(omitted)}. {len(unknown)} records have unknown entry into force date; null repeal date is not independent proof of current status.\n- Base text with listed amendments not incorporated: {len(versions)}: {", ".join(versions) or "none"}.\n')
 print(coll,len(rows),len(gaps),len(unknown),len(versions))
if __name__=='__main__':main(*sys.argv[1:])
