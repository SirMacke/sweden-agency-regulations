#!/usr/bin/env python3
"""Import Post- och telestyrelsen's current browser-fetched texts; no network requests."""
from pathlib import Path
from shutil import copy2, copytree
import csv

ROOT = Path(__file__).resolve().parents[1]
COLL = 'PTSFS'


def main():
    source = ROOT / 'incoming' / COLL
    dest = ROOT / 'work' / COLL
    with (source / 'docs.csv').open(encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        if not (source / row['text_file']).read_text(encoding='utf-8').strip():
            raise ValueError(f"Empty text: {row['reg']}")
    dest.mkdir(parents=True, exist_ok=True)
    copytree(source / 'txt', dest / 'txt', dirs_exist_ok=True)
    copy2(source / 'docs.csv', dest / 'docs.csv')
    copy2(source / 'pdfs.csv', dest / 'pdfs.csv')
    print(f'{COLL}: {len(rows)} regulations imported')


if __name__ == '__main__':
    main()
