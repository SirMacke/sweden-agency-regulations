#!/usr/bin/env python3
"""Build an index of the SFS structure from lean-swedish-law's generated Lean files (SweLaw/S).

For each act: the catalogue module and position (cat, ci) that the Lean proofs use, its status, and its paragraphs
(position ai, designation "3:1" / "12" / "kap-3", status, stycken). Reading the Lean files themselves (not the
Python intermediates) keeps the proofs and the scanner on exactly the same data.

Usage: python3 -I tools/sfs_index.py ../lean-swedish-law > build/sfs_index.json
"""
import csv, json, re, sys
from pathlib import Path

root = Path(sys.argv[1]) / "SweLaw" / "S"
ACT = re.compile(r'noncomputable def «([^»]+)»\.act : Act := ⟨"([^"]+)", \.(\w+), (\d+), \[(.*?)\]⟩')
ART = re.compile(r'noncomputable def «([^»]+)»\.a(\d+) : Art := ⟨"([^"]*)", \.(\w+), \[(.*?)\]⟩')
SUB = re.compile(r'\("([^"]+)", \.(\w+)\)')
CAT = re.compile(r'def cat : List Act := \[(.*?)\]', re.S)
acts, arts, cats = {}, {}, {}
for f in sorted(root.rglob("*.lean")):
    s = f.read_text(encoding="utf-8")
    ns = re.search(r"namespace (SweLaw\.S\.[\w.]+)", s)
    for m in ACT.finditer(s):
        acts[m.group(1)] = dict(status=m.group(3), year=int(m.group(4)),
                                art_refs=re.findall(r"\.a(\d+)", m.group(5)))
    for m in ART.finditer(s):
        arts[(m.group(1), int(m.group(2)))] = dict(id=m.group(3), status=m.group(4),
                                                   subs=SUB.findall(m.group(5)))
    c = CAT.search(s)
    if c and ns:
        cats[ns.group(1)] = re.findall(r"«([^»]+)»\.act", c.group(1))
out = {}
for mod, ids in cats.items():
    for ci, aid in enumerate(ids):
        a = acts.get(aid)
        if a is None:
            continue
        out[aid] = dict(module=mod, ci=ci, status=a["status"], year=a["year"],
                        arts=[dict(ai=j, **arts[(aid, int(n))]) for j, n in enumerate(a["art_refs"])
                              if (aid, int(n)) in arts])
# SweLaw includes some sections whose only wording starts after the snapshot.
# Keep the original status and catalogue position for the proof generator.
with (Path(__file__).resolve().parents[1] / "data/section_starts.csv").open(encoding="utf-8") as f:
    for row in csv.DictReader(f):
        year, number, *parts = row["section"].split("/")
        designation = ":".join(parts).removeprefix("kap-")
        act = out[f"sfs-{year}-{number}"]
        art, = (a for a in act["arts"] if a["id"] == designation)
        if art["status"] != "inForce" or row["effective"] <= "2026-10-28" or "future_from" in art:
            raise ValueError(f"Stale section start: {row}")
        art["future_from"] = row["effective"]

json.dump(out, sys.stdout, ensure_ascii=False)
print(f"{len(out)} acts, {sum(len(v['arts']) for v in out.values())} paragraphs", file=sys.stderr)
