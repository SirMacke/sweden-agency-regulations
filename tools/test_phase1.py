#!/usr/bin/env python3
"""Compare Phase 1 output byte-for-byte with the published pilot, in a temporary tree."""
import difflib
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# The last pilot data commit before generalising the publishing tools.
BASE = "3601b56"
OUTPUTS = ["site/data/collections.json", "site/data/findings.json", "site/data/summary.json", "RAPPORT.md"]

with tempfile.TemporaryDirectory(prefix="phase1-regression-") as tmp:
    tree = Path(tmp)
    archive = subprocess.Popen(["git", "archive", BASE, "data", "site/data", "RAPPORT.md"], cwd=ROOT,
                               stdout=subprocess.PIPE)
    with archive.stdout:
        subprocess.run(["tar", "-x", "-C", tmp], stdin=archive.stdout, check=True)
    if archive.wait():
        raise SystemExit("Could not read the pilot snapshot")
    shutil.copyfile(ROOT / "data/checked.csv", tree / "data/checked.csv")
    (tree / "tools").mkdir()
    for name in ("audit_data.py", "report_tables.py", "build_site_data.py"):
        shutil.copyfile(ROOT / "tools" / name, tree / "tools" / name)
    original = {p: (tree / p).read_bytes() for p in OUTPUTS}
    for script in ("build_site_data.py", "report_tables.py"):
        subprocess.run([sys.executable, "-I", f"tools/{script}", "--phase1"], cwd=tree, check=True)
    failed = False
    for p, before in original.items():
        after = (tree / p).read_bytes()
        if before != after:
            failed = True
            print("".join(difflib.unified_diff(before.decode().splitlines(True), after.decode().splitlines(True),
                                             fromfile=f"pilot/{p}", tofile=f"generated/{p}")))
        else:
            print(f"{p}: empty diff (byte-identical)")
    if failed:
        raise SystemExit(1)
