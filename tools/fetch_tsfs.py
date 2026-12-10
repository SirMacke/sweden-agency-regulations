#!/usr/bin/env python3
"""Import TSFS from local pinned lagar (transportstyrelsen.se listing timed out)."""
import runpy
from pathlib import Path
if __name__=='__main__':runpy.run_path(str(Path(__file__).with_name('fetch_kvfs.py')))['main']('TSFS')
