#!/usr/bin/env python3
"""Import KOVFS from pinned local lagar (official listing HTTP 403)."""
from pathlib import Path
import runpy
if __name__ == '__main__':
    runpy.run_path(str(Path(__file__).with_name('fetch_kvfs.py')))['main']('KOVFS')
