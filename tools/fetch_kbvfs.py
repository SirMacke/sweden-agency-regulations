#!/usr/bin/env python3
"""Import KBVFS from pinned local lagar (both official index URLs returned 404)."""
from pathlib import Path
import runpy
if __name__ == '__main__':
    runpy.run_path(str(Path(__file__).with_name('fetch_kvfs.py')))['main']('KBVFS')
