#!/usr/bin/env python3
"""Fetch all three base regulations and their amendments, including EPM."""
import runpy
from pathlib import Path
x=runpy.run_path(str(Path(__file__).with_name('fetch_valfs.py')))
if __name__=='__main__':
 x['own_specs']('VRFS',[('VRFS 2013:1','VRFS 2013:1',['VRFS 2014:1','VRFS 2025:1'],'Godkännande för forskningshuvudmän att ta emot gästforskare'),('VRFS 2021:1','VRFS 2021:1',['VRFS 2024:1'],'Elektorsförsamlingars val'),('VRFS 2019:1','VRFS 2019:1',['VRFS 2019:2','VRFS 2021:2'],'Etikprövning av forskning')])
