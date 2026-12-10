#!/usr/bin/env python3
"""Prepare SKOLFS base texts from pinned lagar, without assuming they're in force.

The agency search is JavaScript-only; no documented open register API or
static list found. The PDF host serves the Angular shell at /robots.txt.
Do not use the undocumented API or fetch PDFs without readable robots rules.
"""
import csv
import json
import re
import runpy
import subprocess
from collections import Counter
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LAGAR = ROOT / 'work/_lagar'
OUT = ROOT / 'work/SKOLFS'
FIELDS = ['reg', 'title', 'text_file', 'text_kind', 'version_note', 'source_url', 'retrieved']
metadata = runpy.run_path(str(Path(__file__).with_name('fetch_kvfs.py')))['metadata']


def main():
    sha = subprocess.check_output(['git', '-C', str(LAGAR), 'rev-parse', 'HEAD'], text=True).strip()
    assert sha.startswith('17d82d3'), sha
    entries = {e['number']: e for e in json.loads((LAGAR / 'sources/agency-pdf-manifest.json').read_text())['entries'] if e['number'].startswith('SKOLFS ')}
    (OUT / 'txt').mkdir(parents=True, exist_ok=True)
    rows, excluded, gaps = [], [], []
    amended = 0
    paths = sorted((LAGAR / 'corpus/agency/regulations').glob('skolfs-*.md'))
    assert len(paths) == len(entries), (len(paths), len(entries))
    for path in paths:
        d, body = metadata(path.read_text())
        reg, title, day = d['number'], d['title'], d['fetched_at'][:10]
        why = None
        if d['repealed'] and d['repealed'] <= date.today().isoformat() or d['in_force'] and d['in_force'] > date.today().isoformat():
            why = 'repealed/future'
        elif re.search(r'\bom upphävande av\b', title, re.I):
            why = 'pure repeal'
        elif re.match(r'Förordning\b', title, re.I):
            why = 'government ordinance'
        elif re.search(r'\b(?:om ändring i|ändringsföreskrifter)\b', title, re.I) and not re.search(r'\bföreskrifter om (?!ändring i)', title, re.I):
            why = 'pure amendment'
        elif 'allmänna råd' in title.lower() and 'föreskrift' not in title.lower():
            why = 'general advice only'
        if why:
            excluded.append((reg, why)); continue
        text = body.partition('## Författningstext\n')[2].strip()
        text = re.sub(r'^Texten är hämtad ur pdf:en .*?\. Den tryckta författningssamlingen är den officiella versionen\.\s*', '', text, count=1, flags=re.S)
        if len(text) < 100 or 'textlager' in text[:200].lower() or 'Texten är maskinläst (OCR)' in text[:400]:
            gaps.append((reg, 'no usable native text')); continue
        text = text.replace('**', '').replace('\\.', '.')
        files = entries[reg]['files']
        url = next(f['url'] for f in files if '/GRUNDFORFATTNING/' in f['url'])
        has_latest = any('/SENASTE_LYDELSE/' in f['url'] for f in files)
        amended += bool(d['amended_by'] or has_latest)
        note = f'lagar {sha[:7]}, collected {day}; original base text; in-force status not established'
        if d['amended_by']:
            note += '; listed amendments ' + ', '.join(d['amended_by'])
        if has_latest:
            note += '; consolidated PDF listed but not read'
        name = reg.replace(' ', '-').replace(':', '-') + '.txt'
        (OUT / 'txt' / name).write_text(text + '\n')
        rows.append(dict(zip(FIELDS, [reg, title, 'txt/' + name, 'base-only', note, url, day])))
    with (OUT / 'docs.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, FIELDS); w.writeheader(); w.writerows(rows)
    with (OUT / 'excluded.csv').open('w', newline='') as f:
        w = csv.writer(f); w.writerow(['reg', 'reason']); w.writerows(excluded + gaps)
    (OUT / 'REPORT.md').write_text(
        '# SKOLFS\n'
        '- Official search https://www.skolverket.se/styrning-och-ansvar/regler-och-ansvar/sok-forordningar-och-foreskrifter-skolfs#/ is JavaScript-only; no documented open SKOLFS API found. https://skolfs.skolverket.se/sitemap.xml and robots.txt return Angular HTML, not XML or robots rules. No undocumented API used.\n'
        f'- Text from lagar {sha}, collected {min(r["retrieved"] for r in rows)}–{max(r["retrieved"] for r in rows)} (per-doc dates in docs.csv): {len(paths)} entries designated base regulations, but null repeal dates do not establish in-force status. This is a preliminary scan, not a count of valid regulations.\n'
        f'- Exclusions: {len(excluded)}: {dict(Counter(reason for _, reason in excluded))}. Government ordinances are outside agency-only scope.\n'
        f'- {len(rows)} original base texts (status not established); {amended} have amendment metadata or consolidated PDF links, versions not incorporated.\n'
        f'- Gaps: {len(gaps)}: {", ".join(reg for reg, _ in gaps) or "none"}. See excluded.csv.\n'
    )
    print(len(paths), len(rows), len(excluded), len(gaps), amended)


if __name__ == '__main__':
    main()
