#!/usr/bin/env python3
"""Archive a checked collection's scanner inputs, without changing verification or publication files."""
import argparse
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from audit_data import ROOT, checked, registry

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("collections", nargs="+", help="collection directories from data/checked.csv")
args = parser.parse_args()
known = {r["dir"] for r in checked(registry())}
for coll in args.collections:
    if coll not in known:
        parser.error(f"not a checked collection: {coll}")
    source = ROOT / "work" / coll
    copies = {"citations.csv": f"data/citations/{coll}.csv",
              "docs.csv": f"data/citations/{coll}-docs.csv",
              "candidates.csv": f"data/verified/{coll}-candidates.csv"}
    for name in copies:
        if not (source / name).is_file():
            parser.error(f"missing {source / name}")
    for name, dest in copies.items():
        shutil.copyfile(source / name, ROOT / dest)
