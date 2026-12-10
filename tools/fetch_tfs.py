#!/usr/bin/env python3
"""Tullverket: import pinned lagar texts for the POST-loaded document register, incl. ISP."""
from pathlib import Path
import runpy
if __name__=='__main__':runpy.run_path(str(Path(__file__).with_name('fetch_rafs.py')))['main']('TFS','Tullverket document search uses POST form; no static register or PDF links')
