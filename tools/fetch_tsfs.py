#!/usr/bin/env python3
"""Fetch current TSFS texts from the official search and publication histories.

The pinned lagar corpus is a fallback only, with provenance preserved. The
public GET search form lists bases, including future and predecessor series;
exclude those, general-advice-only acts and pure repeals. Cache all responses.
"""
import csv
import html
import hashlib
import json
import re
import runpy
import sys
from collections import Counter
from datetime import date
from pathlib import Path
from urllib.parse import quote, urljoin
from urllib.error import HTTPError

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'work/TSFS'
RAW = OUT / 'raw'
TXT = OUT / 'txt'
HOST = 'https://www.transportstyrelsen.se'
SEARCH = HOST + '/sv/om-oss/dina-rattigheter-lagar-och-regler/forfattningssamling/sok-ts-foreskrifter/'
Fetch = runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))['Fetch']
FIELDS = ['reg','title','text_file','text_kind','version_note','source_url','retrieved']


def clean(s):
    return ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', s)).split())


def absolute(url):
    return quote(urljoin(HOST, html.unescape(url)), safe=':/?&=%')


def listing(fetch):
    url = SEARCH + 'Update/?typ=Grundregel'
    first = fetch.get(url, 'current-bases.html').decode()
    count = int(re.search(r'(\d+)\s+författningar\.', first).group(1))
    rows = []
    for skip in range(0, count, 20):
        page = first if skip == 0 else fetch.get(url + f'&nonempty=true&skip={skip}', f'current-bases-{skip}.html').decode()
        for item in re.findall(r'<li class="row tsfs-item">(.*?)</li>', page, re.S):
            reg = clean(re.search(r'<div[^>]*>(.*?)</div>', item, re.S).group(1))
            href, title = re.search(r'<a\b[^>]*href="([^"]+)"[^>]*>(.*?)</a>', item, re.S).groups()
            rows.append(dict(reg=reg,title=clean(title),url=absolute(href),description=clean(item)))
    if len(rows) != count or len({r['reg'] for r in rows}) != count:
        raise RuntimeError(f'Incomplete or duplicate listing: {len(rows)} rows, {count} expected')
    return rows


def history(fetch, row):
    suffix = row['reg'].split()[1].replace(':','-')
    page = fetch.get(row['url'], f'detail-{suffix}.html').decode()
    page = re.search(r'<main id="huvudinnehall">(.*?)</main>', page, re.S).group(1)
    links = []
    for heading, block in re.findall(r'<h2>(.*?)</h2>(.*?)(?=<h2>|$)', page, re.S):
        for item in re.findall(r'<div class="list-group-item">(.*?)(?=<div class="list-group-item">|$)', block, re.S):
            m = re.search(r'<a href="([^"]+)"[^>]*>(.*?)</a>', item, re.S)
            if not m or '.pdf' not in m[1].lower(): continue
            label = clean(m[2]); num = re.search(r'TSFS\s+\d{4}:\d+', label)
            dates = re.findall(r'I kraft (\d{4}-\d\d-\d\d)', clean(item))
            links.append(dict(kind=clean(heading), reg=num[0] if num else row['reg'], url=absolute(m[1]),
                              date=dates[0] if dates else '', description=clean(item)))
    return links


def pdf(fetch, link):
    label = link['reg'].replace(' ','-').replace(':','-')
    kind = '-consolidated' if 'Konsoliderad' in link['kind'] else (
        '-correction-' + hashlib.sha256(link['url'].encode()).hexdigest()[:8] if 'Rättelse' in link['kind'] else '')
    name = label + kind + '.pdf'
    data = fetch.get(link['url'], name)
    if not data.startswith(b'%PDF-'): raise ValueError('not a PDF: ' + link['url'])
    # Cache extracted text as well as PDF (large annexes can be slow).
    cache = RAW / (name + '.txt')
    if not cache.exists():
        from pypdf import PdfReader
        t = '\n'.join(p.extract_text() or '' for p in PdfReader(RAW / name).pages)
        if len(t.strip()) < 100: raise ValueError('no usable text: '+link['url'])
        cache.write_text(t)
    return cache.read_text()


def current(fetch, row, links):
    active = [l for l in links if not l['date'] or l['date'] <= date.today().isoformat()]
    consolidated = [l for l in active if 'Konsoliderad' in l['kind']]
    base = [l for l in active if 'Grundform' in l['kind']]
    amendments = [l for l in active if 'Ändring' in l['kind'] or 'Rättelse' in l['kind']]
    amendments.sort(key=lambda l:(l['date'], tuple(map(int,l['reg'].split()[1].split(':')))))
    note = 'official Transportstyrelsen PDF; publication history checked; listed amendments ' + ', '.join(l['reg'] for l in amendments)
    if consolidated:
        try:
            t = pdf(fetch, consolidated[0])
            marker = re.search(r'ändring.{0,60}t\.?\s*o\.?\s*m\.?\s*(TSFS\s*\d{4}:\d+)', t[:5000], re.I | re.S)
            dated = [l for l in amendments if l['date'] and 'Ändring' in l['kind']]
            latest = max(dated, key=lambda l: (tuple(map(int,l['reg'].split()[1].split(':'))))) if dated else None
            if marker:
                version = re.sub(r'\s+', ' ', marker[1].upper())
                if latest and version != latest['reg']:
                    raise ValueError(f'consolidation says {version}, latest active amendment is {latest["reg"]}')
                note += '; consolidation through ' + version
            else:
                note += '; no consolidation version marker extracted'
            return t, 'consolidated', note, consolidated[0]['url']
        except HTTPError as e:
            if e.code in (401,403,429): raise
            if not base: raise
        except ValueError:
            if not base: raise
    if len(base) != 1: raise ValueError(f'expected one Grundform, got {len(base)}')
    parts = [pdf(fetch,base[0])]
    for amendment in amendments:
        parts.extend(['=== AMENDMENT '+amendment['reg']+' ===', pdf(fetch,amendment)])
    return '\n\n'.join(parts), 'base+amendments' if amendments else 'base-only', note, base[0]['url']


def main():
    f = Fetch('TSFS')
    day = date.today().isoformat()
    # Preserve the previously imported fallback even if a rerun is interrupted.
    fallback_csv = RAW/'lagar-docs.csv'
    if not fallback_csv.exists():
        if not (OUT/'docs.csv').exists() and (ROOT/'work/_lagar/sources/agency-pdf-manifest.json').exists():
            runpy.run_path(str(Path(__file__).with_name('fetch_kvfs.py')))['main']('TSFS')
        fallback_dir = RAW/'lagar-txt'; fallback_dir.mkdir(exist_ok=True)
        old_rows = (list(csv.DictReader((OUT/'docs.csv').open())) if (OUT/'docs.csv').exists() else [])
        old_rows = [r for r in old_rows if r['version_note'].startswith('lagar')]
        with fallback_csv.open('w', newline='') as file:
            writer = csv.DictWriter(file, FIELDS); writer.writeheader(); writer.writerows(old_rows)
        for r in old_rows:
            (fallback_dir / Path(r['text_file']).name).write_bytes((OUT/r['text_file']).read_bytes())
    fallback = {r['reg']:r for r in csv.DictReader(fallback_csv.open())}
    listed = listing(f)
    selected = [r for r in listed if r['reg'].startswith('TSFS ') and 'Kommande' not in r['description'] and not
                ('allmänna råd' in r['title'].lower() and 'föreskrift' not in r['title'].lower()) and not
                re.search(r'\bom upphävande av\b', r['title'], re.I)]
    manifest = ROOT/'work/_lagar/sources/agency-pdf-manifest.json'
    if manifest.exists():
        # The search's details URLs redirect to the canonical numbered entries.
        urls = {e['number']:e['detail_url'] for e in json.loads(manifest.read_text())['entries']}
        for row in selected:
            if row['reg'] in urls and urls[row['reg']].startswith(HOST+'/'):
                # Observed canonical redirect adds the trailing slash before
                # the query; request that public URL directly to avoid a
                # needless additional request per regulation.
                row['url'] = urls[row['reg']].replace('/details?', '/details/?')
    if len(sys.argv) > 1:
        priorities = {r['reg'] for r in csv.DictReader(open(sys.argv[1], encoding='utf-8'))}
        selected.sort(key=lambda row: row['reg'] not in priorities)
    print(f'{len(listed)} listed; {len(selected)} TSFS bases in force in scope',flush=True)
    rows = {}; failures = []; histories = json.loads((RAW/'histories.json').read_text()) if (RAW/'histories.json').exists() else {}
    previous = ({r['reg']:r for r in csv.DictReader((OUT/'docs.csv').open())}
                if (OUT/'docs.csv').exists() else {})
    # Keep all in-scope fallback texts represented even if interrupted.
    for row in selected:
        reg = row['reg']
        if reg in previous and previous[reg]['version_note'].startswith('official Transportstyrelsen PDF'):
            rows[reg] = previous[reg]
        elif reg in fallback:
            old = fallback[reg].copy()
            old['version_note'] += '; official search confirms current listing; PDF fetch pending'
            rows[reg] = old
    blocked = False
    for n,row in enumerate(selected,1):
        reg = row['reg']; fn = reg.replace(' ','-').replace(':','-')+'.txt'
        try:
            if blocked: raise RuntimeError('official host stopped after access block')
            links = history(f,row); histories[reg] = links
            t, kind, note, url = current(f,row,links)
            (TXT/fn).write_text(t+'\n')
            rows[reg] = dict(zip(FIELDS,[reg,row['title'],'txt/'+fn,kind,note,url,day]))
        except Exception as e:
            if isinstance(e,HTTPError) and e.code in (401,403,429) or 'robots.txt disallows' in str(e): blocked=True
            failures.append((reg,str(e)))
            if reg in fallback:
                old = fallback[reg].copy()
                (TXT/fn).write_bytes((RAW/'lagar-txt'/fn).read_bytes())
                old['version_note'] += '; fallback: official text unavailable ('+str(e)+')'
                rows[reg] = old
            print('fallback/gap',reg,str(e),flush=True)
        # A complete, inspectable checkpoint after every item, no stale documents in CSV.
        with (OUT/'docs.csv').open('w',newline='') as out:
            w=csv.DictWriter(out,FIELDS); w.writeheader(); w.writerows(rows.values())
        (RAW/'histories.json').write_text(json.dumps(histories,ensure_ascii=False,indent=2))
        (RAW/'fetch-failures.json').write_text(json.dumps(failures,ensure_ascii=False,indent=2))
        if n%10==0 or n==len(selected): print(n,'/',len(selected),'texts',len(rows),'failures',len(failures),flush=True)
    (OUT/'REPORT.md').write_text(f'# TSFS\n- Official search: {SEARCH}Update/?typ=Grundregel (no repealed; exclude future, other series, general advice only and pure repeal).\n- {len(listed)} search hits; {len(selected)} eligible; {len(rows)} texts.\n- Text kinds: {dict(Counter(r["text_kind"] for r in rows.values()))}.\n- Official text failures/fallbacks: {len(failures)} (raw/fetch-failures.json); {sum(r["version_note"].startswith("lagar") for r in rows.values())} lagar fallback.\n')


if __name__ == '__main__':main()
