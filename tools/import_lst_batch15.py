#!/usr/bin/env python3
"""Import the local browser gap-fill texts and scan just batch 15 (no network).

Run: .venv/bin/python -I tools/import_lst_batch15.py
Prior scan results are preserved; batch15-* CSVs isolate this increment.
"""
import csv
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
DATES = {'13': '2020-12-31', '17': '2026-01-01', '22': '2024-12-31'}
COLS = 'reg,title,text_file,text_kind,version_note,source_url,retrieved'.split(',')


def read(path):
    with path.open(newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def write(path, rows, columns):
    with path.open('w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, columns)
        writer.writeheader()
        writer.writerows(rows)


def main():
    redirects = Path.home() / 'src/lean-swedish-law/results/redirects.csv'
    for code, date in DATES.items():
        src = ROOT / 'incoming' / f'LST{code}'
        dst = ROOT / 'work' / f'LST{code}'
        listed = {r['reg']: r for r in read(dst / 'list.csv')}
        urls = {r['reg']: r['source_url'] for r in read(src / 'pdfs.csv') if r['file_role'] == 'base'}
        docs = read(src / 'docs.csv')
        for r in docs:
            r['version_note'] = 'printed PDF text layer; gap-fill base only'
        if (src / 'ocr.csv').exists():
            for o in read(src / 'ocr.csv'):
                reg = o['reg']
                docs.append(dict(reg=reg, title=listed[reg]['title'], text_file=o['text_file'],
                                 text_kind='base-only', version_note=f"unverified machine OCR ({o['pages_ocr']} pages; mean confidence {o['mean_confidence']}); gap-fill base only",
                                 source_url=urls[reg], retrieved='2026-12-10'))
        for r in docs:
            reg = r['reg']
            listing = listed[reg]
            r['title'] = listing['title']
            r['version_note'] += f'; listed as at {date}; amendment status not reassessed'
            if listing['amendments']:
                r['version_note'] += '; missing amendments: ' + listing['amendments']
            if reg == '17FS 1989:16':
                r['version_note'] += '; part I only'
            if code == '13':
                r['version_note'] += '; withheld (stale list)'
            source = src / r['text_file']
            r['text_file'] = 'txt/' + source.name
            shutil.copyfile(source, dst / r['text_file'])
        new_regs = {r['reg'] for r in docs}
        previous = [r for r in read(dst / 'docs.csv') if r['reg'] not in new_regs]
        write(dst / 'docs.csv', previous + docs, COLS)
        write(dst / 'batch15-docs.csv', docs, COLS)
        for name, args in [('citations', ['scan.py', ROOT / 'build/sfs_index.json', dst / 'batch15-docs.csv']),
                           ('candidates', ['candidates.py', dst / 'batch15-citations.csv', redirects])]:
            result = dst / f'batch15-{name}.csv'
            with result.open('w') as f:
                subprocess.run([sys.executable, '-I', ROOT / 'tools' / args[0], *args[1:]], stdout=f, check=True)
            current = dst / f'{name}.csv'
            with result.open() as f:
                columns = next(csv.reader(f))
            if not columns:
                # candidates.py emits a blank header if there were no citations.
                with (dst / 'batch15-citations.csv').open() as f:
                    columns = next(csv.reader(f)) + ['redirect', 'occurrences']
                write(result, [], columns)
            rows = [r for r in read(current) if r['reg'] not in new_regs]
            write(current, rows + read(result), columns)
        print(code, len(docs), 'new texts')


if __name__ == '__main__':
    main()
