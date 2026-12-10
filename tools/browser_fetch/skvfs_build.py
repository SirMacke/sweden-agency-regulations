"""Merge the slow SKVFS loop's raw files into incoming/SKVFS/ (called by skvfs_slow.mjs; see README.md).

Usage: python -I skvfs_build.py --repo REPO --stage %LOCALAPPDATA%/agency-fetch/skvfs --state .../skvfs-state.json
       [--pdftotext PATH]

Items fetched earlier (run 3, already in fetch-status.csv) keep their rows and texts; their individual texts are
cached once under STAGE/texts/ (combined base files are split at the AMENDMENT markers). Items in the state file
get their text from the printed PDF (pdftotext -enc UTF-8 -layout) or, when the detail page links no printed
PDF naming that issue, from the page's regulation text (div.body) with a [Skatteverket web text, ...] header.
docs.csv gets every base whose base and listed amendments all have text; the base file then holds the base
followed by each amendment after a line `=== AMENDMENT <reg> ===`.
"""
import argparse
import csv
import datetime
import hashlib
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prepare_skvfs import BodyText, fname, has_number  # noqa: E402

PDFTOTEXT = r'C:\Program Files\Git\mingw64\bin\pdftotext.exe'
SOURCE = {'pdf': 'printed PDF', 'web': 'web text (no printed PDF linked)', 'no-text': 'page fetched, no text or PDF'}
MARK = re.compile(r'\n=== AMENDMENT ((?:RSFS|SKVFS) \d{4}:\d+) ===\n')


def read_csv(path):
    with open(path, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def write_csv(path, rows, cols, quote_all=False):
    with open(path, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator='\n',
                           quoting=csv.QUOTE_ALL if quote_all else csv.QUOTE_MINIMAL)
        w.writeheader()
        w.writerows(rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', required=True)
    ap.add_argument('--stage', required=True)
    ap.add_argument('--state', required=True)
    ap.add_argument('--pdftotext', default=PDFTOTEXT)
    a = ap.parse_args()
    out = os.path.join(a.repo, 'incoming', 'SKVFS')
    cache = os.path.join(a.stage, 'texts')
    os.makedirs(cache, exist_ok=True)
    state = json.load(open(a.state, encoding='utf-8'))
    items = state['items']
    reg_rows = read_csv(os.path.join(a.repo, 'docs', 'collections', 'skvfs-register-2026.csv'))
    old_status = {r['reg']: r for r in read_csv(os.path.join(out, 'fetch-status.csv'))}
    old_docs = {r['reg']: r for r in read_csv(os.path.join(out, 'docs.csv'))}
    printed = read_csv(os.path.join(out, 'printed-status.csv'))
    detail = {r['reg']: r['detail_url'] for r in printed}

    def cached(reg):
        p = os.path.join(cache, fname(reg) + '.txt')
        return open(p, encoding='utf-8').read() if os.path.exists(p) else None

    def put_cache(reg, text):
        open(os.path.join(cache, fname(reg) + '.txt'), 'w', encoding='utf-8').write(text)

    # 1. seed texts of items obtained before this loop (run 3)
    for reg, st in old_status.items():
        if reg in items or st['source'] not in (SOURCE['pdf'], SOURCE['web']) or cached(reg) is not None:
            continue
        path = os.path.join(out, 'txt', fname(reg) + '.txt')
        if os.path.exists(path):
            put_cache(reg, MARK.split(open(path, encoding='utf-8').read())[0])

    # 2. texts and status rows of items fetched by the loop
    status, texts, new_pdf_rows = [], {}, []
    kinds = {r['reg']: r for r in reg_rows}
    image_only = []
    for r in reg_rows:
        reg = r['reg']
        it = items.get(reg)
        if not it:
            st = dict(old_status.get(reg) or {'reg': reg, 'kind': r['kind'], 'base_reg': r['base_reg'],
                                              'detail_url': detail.get(reg, ''), 'source': 'not fetched',
                                              'pdf_url': '', 'number_in_text': '', 'note': ''})
            if not st.get('detail_url'):
                st['detail_url'] = detail.get(reg, '')
            if st['source'] in (SOURCE['pdf'], SOURCE['web']):
                t = cached(reg)
                if t is not None:
                    texts[reg] = t
            status.append(st)
            continue
        st = {'reg': reg, 'kind': r['kind'], 'base_reg': r['base_reg'], 'detail_url': it['detail_url'],
              'source': SOURCE.get(it['status'], 'page not obtained (%s)' % it['status']),
              'pdf_url': '', 'number_in_text': '', 'note': it.get('note', '')}
        text = None
        if it['status'] == 'pdf':
            st['pdf_url'] = it['pdf']['url']
            stamp = os.path.join(cache, fname(reg) + '.sha256')
            text = cached(reg)
            if text is None or not os.path.exists(stamp) or open(stamp).read() != it['pdf']['sha256']:
                pdf = os.path.join(a.stage, it['pdf']['name'])
                data = open(pdf, 'rb').read()
                if hashlib.sha256(data).hexdigest() != it['pdf']['sha256']:
                    raise SystemExit('hash mismatch for ' + pdf)
                tmp = os.path.join(cache, fname(reg) + '.pdftext')
                subprocess.run([a.pdftotext, '-enc', 'UTF-8', '-layout', pdf, tmp], check=True)
                text = open(tmp, encoding='utf-8').read()
                os.remove(tmp)
                put_cache(reg, text)
                open(stamp, 'w').write(it['pdf']['sha256'])
            if len(re.sub(r'\s', '', text)) < 200:
                image_only.append(reg)
                st['note'] = '; '.join(x for x in (st['note'], 'image-only PDF (no text layer)') if x)
                text = None
            new_pdf_rows.append({'reg': reg, 'file_role': 'base' if r['kind'] == 'base' else reg,
                                 'source_url': it['pdf']['url'], 'sha256': it['pdf']['sha256'],
                                 'bytes': it['pdf']['bytes']})
        elif it['status'] == 'web':
            bp = BodyText()
            bp.feed(open(os.path.join(a.stage, it['html']), encoding='utf-8').read())
            body = bp.text()
            lop = re.sub(r'\s+', ' ', ' '.join(bp.lopnr)).strip()
            if len(body) > 50:
                text = '[Skatteverket web text, %s]\n\n%s' % (lop, body)
                if not has_number(reg, lop):
                    st['note'] = '; '.join(x for x in (st['note'], 'Löpnr on page differs') if x)
            else:
                st['source'] = SOURCE['no-text']
            put_cache(reg, text or '')
        others = [x['text'] for x in it.get('attachments', []) if x['href'] != st['pdf_url']]
        if others:
            st['note'] = '; '.join(x for x in (st['note'], 'other attachments: ' + ', '.join(sorted(set(others)))) if x)
        if text:
            texts[reg] = text
            st['number_in_text'] = 'yes' if has_number(reg, text) else 'NO'
        status.append(st)

    # 3. individual texts, then complete groups
    os.makedirs(os.path.join(out, 'txt'), exist_ok=True)
    for reg, t in texts.items():
        if reg in items:
            open(os.path.join(out, 'txt', fname(reg) + '.txt'), 'w', encoding='utf-8').write(t)
    amends = {}
    for r in reg_rows:
        if r['kind'] == 'amendment':
            amends.setdefault(r['base_reg'], []).append(r['reg'])
    src = {s['reg']: s['source'] for s in status}
    today = datetime.date.today().isoformat()
    docs = []
    for r in reg_rows:
        if r['kind'] != 'base':
            continue
        base = r['reg']
        group = [base] + amends.get(base, [])
        if not all(g in texts for g in group):
            continue
        if base in old_docs and not any(g in items for g in group):
            docs.append(old_docs[base])  # run 3 group, unchanged
            continue
        tf = 'txt/%s.txt' % fname(base)
        if len(group) > 1:
            body = texts[base] + ''.join('\n=== AMENDMENT %s ===\n%s' % (am, texts[am]) for am in group[1:])
            open(os.path.join(out, tf), 'w', encoding='utf-8').write(body)
        web = [g for g in group if src[g] != SOURCE['pdf']]
        note = ('last amendment %s' % group[-1]) if len(group) > 1 else 'no amendments listed'
        if web:
            note += '; web text, no printed PDF: ' + ' '.join(web)
        docs.append({'reg': base, 'title': r['title'], 'text_file': tf,
                     'text_kind': 'base+amendments' if len(group) > 1 else 'base-only',
                     'version_note': note, 'source_url': detail.get(base, ''), 'retrieved': today})

    cols = ['reg', 'title', 'text_file', 'text_kind', 'version_note', 'source_url', 'retrieved']
    write_csv(os.path.join(out, 'docs.csv'), docs, cols)
    old_pdfs = read_csv(os.path.join(out, 'pdfs.csv'))
    seen = {(p['reg'], p['source_url']) for p in old_pdfs}
    pdf_rows = old_pdfs + [p for p in new_pdf_rows if (p['reg'], p['source_url']) not in seen]
    write_csv(os.path.join(out, 'pdfs.csv'), pdf_rows, ['reg', 'file_role', 'source_url', 'sha256', 'bytes'])
    write_csv(os.path.join(out, 'fetch-status.csv'), status,
              ['reg', 'kind', 'base_reg', 'detail_url', 'source', 'pdf_url', 'number_in_text', 'note'])
    for p in printed:
        it = items.get(p['reg'])
        if it:
            p['pdf_url'] = it.get('pdf', {}).get('url', '')
            p['status'] = 'printed PDF fetched (run 4)' if it['status'] == 'pdf' else \
                'no exact printed PDF link (run 4)' if it['status'] in ('web', 'no-text') else it['status']
    write_csv(os.path.join(out, 'printed-status.csv'), printed, ['reg', 'detail_url', 'pdf_url', 'status'],
              quote_all=True)

    # 4. NOTES.md: keep runs 1-3, regenerate the run 4 section
    notes_path = os.path.join(out, 'NOTES.md')
    notes = open(notes_path, encoding='utf-8').read().split('\n## Run 4')[0].rstrip('\n').split('\n')
    stale = ('Base regulations listed', 'Image-only:', 'Missing/failed parts')
    notes = [l for l in notes if not l.startswith(stale)]
    counts = {}
    for s in status:
        counts[s['source']] = counts.get(s['source'], 0) + 1
    loop = [i for i in items.values()]
    stop = state.get('stop') or {}
    runs = state.get('runs', [])
    notes += ['', '## Run 4, from 2026-12-10 (dedicated Chrome, slow loop; generated by skvfs_build.py)',
              'One request at a time, at least 30 s apart; each run starts with one normal load of the listing, then '
              'reads detail pages and exact-issue printed PDFs with single same-origin requests '
              '(`tools/browser_fetch/skvfs_slow.mjs`). Stops for good at the first rejection.',
              'Loop: %d items (%d printed PDFs, %d web texts, %d other), %d requests in %d run(s); last stop: %s %s %s.'
              % (len(loop), sum(i['status'] == 'pdf' for i in loop), sum(i['status'] == 'web' for i in loop),
                 sum(i['status'] not in ('pdf', 'web') for i in loop), len(state.get('requests', [])), len(runs),
                 stop.get('kind', 'running'), stop.get('time', ''), stop.get('reason', '')),
              'All 413 register items now: %s. Bases complete in docs.csv: %d of 318. Image-only PDFs: %s.'
              % ('; '.join('%s %d' % (k, v) for k, v in sorted(counts.items())), len(docs),
                 ', '.join(image_only) or 'none'),
              'Attachments other than the printed PDF (zip/xml/xlsx annexes) are listed in fetch-status.csv notes, '
              'not fetched. 2026 issues (2026-listing.csv) are outside this register run.']
    open(notes_path, 'w', encoding='utf-8').write('\n'.join(notes) + '\n')
    print(json.dumps({'docs': len(docs), 'pdfs': len(pdf_rows), 'sources': counts,
                      'number_missing': [s['reg'] for s in status if s['number_in_text'] == 'NO'],
                      'image_only': image_only}, ensure_ascii=False))


if __name__ == '__main__':
    main()
