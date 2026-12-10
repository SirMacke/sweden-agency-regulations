#!/usr/bin/env python3
"""Import the eleven browser-confirmed SKOLFS bases and their printed amendments offline."""
import csv
import re
from pathlib import Path
from shutil import copy2

ROOT = Path(__file__).resolve().parents[1]
MARKER = re.compile(r'^=== AMENDMENT (SKOLFS \d{4}:\d+) ===$', re.M)


def number(reg):
    return tuple(map(int, reg.split()[-1].split(':')))


def read_rows(path):
    with path.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def main():
    source = ROOT / 'incoming/SKOLFS'
    dest = ROOT / 'work/SKOLFS_B'
    docs = read_rows(source / 'docs.csv')
    pdfs = read_rows(source / 'pdfs.csv')
    register = {r['reg']: r for r in read_rows(source / 'register-search.csv')}
    assert len(docs) == len(register) == 11 and len(pdfs) == 61
    for row in docs:
        reg = row['reg']
        entry = register[reg]
        assert entry['status'] == 'Gällande'
        assert entry['printed_pdf_url'] == row['source_url']
        expected = {'SKOLFS ' + n.strip() for n in entry['amendments'].split(';')}
        parts = MARKER.split((source / row['text_file']).read_text(encoding='utf-8'))
        amendments = dict(zip(parts[1::2], parts[2::2]))
        assert len(amendments) == (len(parts) - 1) // 2 and set(amendments) == expected, reg
        printed = [p for p in pdfs if p['reg'] == reg]
        assert len(printed) == len(expected) + 1 and {p['file_role'] for p in printed} == expected | {'base'}, reg
        assert all(p['sha256'] and int(p['bytes']) > 0 for p in printed)
        assert all(t.strip() for t in [parts[0], *amendments.values()]), reg
        target = dest / row['text_file']
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(parts[0] + ''.join(f'=== AMENDMENT {a} ===' + amendments[a] for a in sorted(amendments, key=number)), encoding='utf-8')
    copy2(source / 'docs.csv', dest / 'docs.csv')
    copy2(source / 'pdfs.csv', dest / 'pdfs.csv')
    print(f'SKOLFS_B: {len(docs)} bases, {len(pdfs) - len(docs)} amendments imported')


if __name__ == '__main__':
    main()
