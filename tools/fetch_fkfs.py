#!/usr/bin/env python3
"""Försäkringskassan: import pinned lagar FKFS texts from dynamic register."""
from pathlib import Path
import runpy
if __name__=='__main__':runpy.run_path(str(Path(__file__).with_name('fetch_rafs.py')))['main']('FKFS','Lagrummet register has JavaScript-loaded entries; the separate PDF register provides scope')
