"""Build incoming/SKVFS/ from an in-page SKVFS browser fetch (see README.md).

Usage: python -I prepare_skvfs.py UNPACK_DIR REGISTER_CSV OUT_DIR --pdftotext PATH [--retrieved YYYY-MM-DD]

UNPACK_DIR is the unpacked tar made in the Skatteverket tab: pdf/<REG>.pdf (printed issues whose
link text or filename names exactly that issue number), html/<REG>.html (the detail page's <main>)
and meta.json (item list, log, all PDF links seen, stop reason). For each register item the text
comes from the printed PDF when one was fetched, otherwise from the detail page's regulation text
(div.body), which Skatteverket publishes for older issues instead of a PDF. docs.csv only gets
base regulations whose base and every listed amendment were obtained; fetch-status.csv records
every register item.
"""
import argparse
import csv
import hashlib
import html.parser
import json
import os
import re
import subprocess

BASE = 'https://www4.skatteverket.se'


class BodyText(html.parser.HTMLParser):
    """Collect text of the first <div class="body ..."> with paragraph breaks."""

    BLOCK = {'p', 'div', 'br', 'li', 'tr', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'table'}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.depth = 0
        self.done = False
        self.out = []
        self.lopnr = []
        self.in_ref = 0

    def handle_starttag(self, tag, attrs):
        cls = dict(attrs).get('class') or ''
        if self.done:
            return
        if self.depth:
            if tag == 'div':
                self.depth += 1
            if tag in self.BLOCK:
                self.out.append('\n')
            if tag in ('td', 'th'):
                self.out.append('\t')
        elif tag == 'div' and 'body' in cls.split():
            self.depth = 1
        if tag == 'div' and 'referenceProperties' in cls.split():
            self.in_ref = 1
        elif self.in_ref and tag == 'div':
            self.in_ref += 1

    def handle_endtag(self, tag):
        if self.depth and tag == 'div':
            self.depth -= 1
            if not self.depth:
                self.done = True
        if self.depth and tag in self.BLOCK:
            self.out.append('\n')
        if self.in_ref and tag == 'div':
            self.in_ref -= 1

    def handle_data(self, data):
        if self.depth:
            self.out.append(data)
        if self.in_ref:
            self.lopnr.append(data)

    def text(self):
        t = ''.join(self.out).replace('\xa0', ' ')
        t = re.sub(r'[ \t]+', ' ', t)
        t = re.sub(r' *\n *', '\n', t)
        return re.sub(r'\n{3,}', '\n\n', t).strip() + '\n'


def fname(reg):
    return reg.replace(' ', '-').replace(':', '-')


def has_number(reg, text):
    pre, yn = reg.split(' ')
    y, n = yn.split(':')
    return re.search(pre + r'\s*' + y + r'\s*:\s*' + n + r'(?!\d)', text) is not None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('unpack')
    ap.add_argument('register')
    ap.add_argument('out')
    ap.add_argument('--pdftotext', required=True)
    ap.add_argument('--retrieved', default='2026-12-10')
    a = ap.parse_args()

    meta = json.load(open(os.path.join(a.unpack, 'meta.json'), encoding='utf-8'))
    urls = {i['reg']: BASE + i['url'] for i in meta['items']}
    pdfmeta = {}
    for p in meta['pdfs']:
        pdfmeta.setdefault(p['reg'], []).append(p)
    reg_rows = list(csv.DictReader(open(a.register, encoding='utf-8')))
    os.makedirs(os.path.join(a.out, 'txt'), exist_ok=True)

    texts, status, pdf_rows = {}, [], []
    for r in reg_rows:
        reg = r['reg']
        st = {'reg': reg, 'kind': r['kind'], 'base_reg': r['base_reg'], 'detail_url': urls.get(reg, ''),
              'source': 'not fetched', 'pdf_url': '', 'number_in_text': '', 'note': ''}
        hpath = os.path.join(a.unpack, 'html', fname(reg) + '.html')
        if reg in pdfmeta:
            parts = []
            for p in pdfmeta[reg]:
                path = os.path.join(a.unpack, 'pdf', p['name'])
                data = open(path, 'rb').read()
                tmp = path + '.txt'
                subprocess.run([a.pdftotext, '-enc', 'UTF-8', '-layout', path, tmp], check=True)
                t = open(tmp, encoding='utf-8').read()
                os.remove(tmp)
                if len(re.sub(r'\s', '', t)) < 200:
                    st['note'] = 'image-only PDF (no text layer)'
                parts.append(t)
                pdf_rows.append({'reg': reg, 'file_role': 'base' if r['kind'] == 'base' else reg,
                                 'source_url': p['url'], 'sha256': hashlib.sha256(data).hexdigest(),
                                 'bytes': len(data)})
                st['pdf_url'] = p['url']
            texts[reg] = '\n'.join(parts)
            st['source'] = 'printed PDF'
        elif os.path.exists(hpath):
            bp = BodyText()
            bp.feed(open(hpath, encoding='utf-8').read())
            t = bp.text()
            if len(t) > 50:
                lop = re.sub(r'\s+', ' ', ' '.join(bp.lopnr)).strip()
                texts[reg] = '[Skatteverket web text, %s]\n\n%s' % (lop, t)
                st['source'] = 'web text (no printed PDF linked)'
                if not has_number(reg, lop):
                    st['note'] = 'Löpnr on page differs'
            else:
                st['source'] = 'page fetched, no text or PDF'
            others = [l for l in meta['links'].get(reg, [])]
            if others:
                st['note'] = (st['note'] + '; ' if st['note'] else '') + \
                    'other attachments: ' + ', '.join(sorted({l['text'][:60] for l in others}))
        if reg in texts:
            st['number_in_text'] = 'yes' if has_number(reg, texts[reg]) else 'NO'
            open(os.path.join(a.out, 'txt', fname(reg) + '.txt'), 'w', encoding='utf-8').write(texts[reg])
        status.append(st)

    # docs.csv: complete groups only
    amends = {}
    for r in reg_rows:
        if r['kind'] == 'amendment':
            amends.setdefault(r['base_reg'], []).append(r['reg'])
    docs = []
    for r in reg_rows:
        if r['kind'] != 'base':
            continue
        base = r['reg']
        group = [base] + amends.get(base, [])
        if not all(g in texts for g in group):
            continue
        body = texts[base]
        for am in amends.get(base, []):
            body += '\n=== AMENDMENT %s ===\n' % am + texts[am]
        tf = 'txt/%s.txt' % fname(base)
        if len(group) > 1:
            open(os.path.join(a.out, tf), 'w', encoding='utf-8').write(body)
        web = [g for g in group if not any(p['reg'] == g for p in pdf_rows)]
        note = ('last amendment %s' % group[-1]) if len(group) > 1 else 'no amendments listed'
        if web:
            note += '; web text, no printed PDF: ' + ' '.join(web)
        docs.append({'reg': base, 'title': r['title'], 'text_file': tf,
                     'text_kind': 'base+amendments' if len(group) > 1 else 'base-only',
                     'version_note': note, 'source_url': urls.get(base, ''), 'retrieved': a.retrieved})

    def write(name, rows, cols):
        with open(os.path.join(a.out, name), 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, fieldnames=cols, lineterminator='\n')
            w.writeheader()
            w.writerows(rows)

    write('docs.csv', docs, ['reg', 'title', 'text_file', 'text_kind', 'version_note', 'source_url', 'retrieved'])
    write('pdfs.csv', pdf_rows, ['reg', 'file_role', 'source_url', 'sha256', 'bytes'])
    write('fetch-status.csv', status, ['reg', 'kind', 'base_reg', 'detail_url', 'source', 'pdf_url',
                                       'number_in_text', 'note'])
    counts = {}
    for s in status:
        counts[s['source']] = counts.get(s['source'], 0) + 1
    print(json.dumps({'docs': len(docs), 'pdfs': len(pdf_rows), 'sources': counts,
                      'number_missing': [s['reg'] for s in status if s['number_in_text'] == 'NO'],
                      'notes': {s['reg']: s['note'] for s in status if s['note']}}, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
