#!/usr/bin/env python3
"""Fill the findings sections of RAPPORT.md from data/findings.csv and data/verified/*.csv.

Usage: python3 -I tools/report_tables.py
"""
import argparse
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from audit_data import ROOT, checked, consolidation_diffs, print_checks, read_csv, registry, verified_typos

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--phase1", action="store_true", help="reproduce the original Phase 1 tables")
args = parser.parse_args()
collections = checked(registry(args.phase1))
dirs = [r["dir"] for r in collections]
F = [r for r in read_csv("data/findings.csv") if r["status"] == "confirmed" and r["coll"] in dirs]
PC = print_checks()
for f in F:
    if PC.get(f["id"], {}).get("found") != "yes":
        raise ValueError(f"Confirmed finding lacks a positive print check: {f['id']}")
inventory = {r["prefix"]: r for r in read_csv("data/inventory.csv")}
NAME = {r["dir"]: r["report_name"] or f"{inventory[r['prefix']]['agency']} ({r['prefix']})" for r in collections}
CAND = {c: len(read_csv(f"data/verified/{c}-candidates.csv")) for c in dirs}
candidate_counts = ", ".join(f"{r['candidate_label'] or r['prefix']} {CAND[r['dir']]}" for r in collections)

def cell(x):
    return (x or "").replace("|", "/").replace("\n", " ")

live = [f for f in F if f["class"] == "live"]
legacy = [f for f in F if f["class"] == "legacy"]
typos = verified_typos(collections, PC)
cons = [r for _, r in consolidation_diffs(collections, PC)]
summary = [
    f"- **{len(F)} hänvisningar till lag som inte längre gäller**, i {len({f['reg'] for f in F})} föreskrifter. Alla har "
    "kontrollerats mot den gällande texten och bevisats i Lean.",
    f"  - **{len(live)} i bestämmelser som fortfarande tillämpas** ({len({f['reg'] for f in live})} föreskrifter). Det här "
    "är redaktionella fel som kan rättas vid nästa ändring.",
    f"  - **{len(legacy)} i föreskrifter som hör till en ordning som har upphört** ({len({f['reg'] for f in legacy})} "
    "föreskrifter). Här är frågan snarare om föreskriften behövs.",
    f"- **{len(typos)} felskrivna SFS-nummer** (t.ex. \"inkassolagen (1974:82)\" för 1974:182). De kan inte bevisas "
    "i Lean och redovisas separat.",
    f"- **{len(cons)} ställen där myndighetens konsoliderade version avviker från den tryckta texten**: den "
    "konsoliderade versionen har kvar en hänvisning som en ändringsförfattning redan har tagit bort.",
    "- Alla fynd har också jämförts med den tryckta författningen. Tio tidigare kandidater återkallades vid den "
    "kontrollen.",
    f"- Granskade kandidater: {candidate_counts}. Övriga sorterades "
    "bort som övergångsbestämmelser, redan ändrade bestämmelser eller lag som träder i kraft efter 28 oktober 2026.",
]
by = Counter((f["coll"], f["class"]) for f in F)
tab = ["| Samling | Gällande lydelse, fel | Föreskrift för upphörd ordning |", "|---|---|---|"]
for c in dirs:
    tab.append(f"| {NAME[c]} | {by[(c, 'live')]} | {by[(c, 'legacy')]} |")
rows = ["### Fel i bestämmelser som tillämpas", "",
        "| Id | Föreskrift | Bestämmelse | Hänvisar till | Upphävd | Upphävd genom | Anmärkning |", "|---|---|---|---|---|---|---|"]
for f in live:
    rows.append(f"| {f['id']} | {f['reg']} | {cell(f['prov'])} | {cell(f['words'])} | {f['repealed'] or 'se anm.'} | "
                f"{f['replaced_by'] and 'SFS ' + f['replaced_by']} | {cell(f['note'])} |")
rows += ["", "### Föreskrifter som hör till en ordning som har upphört", "",
         "| Id | Föreskrift | Hänvisar till | Upphävd | Anmärkning |", "|---|---|---|---|---|"]
for f in legacy:
    rows.append(f"| {f['id']} | {f['reg']} | {cell(f['words'])} | {f['repealed'] or 'se anm.'} | {cell(f['note'])} |")
rows += ["", "### Felskrivna SFS-nummer (inte bevisade i Lean)", "",
         "| Samling | Föreskrift | Var | Anmärkning |", "|---|---|---|---|"]
for c, r in typos:
    rows.append(f"| {c} | {r['reg']} | {cell(r['prov'])} | {cell(r['note'])} |")
rows += ["", "### Konsoliderad version avviker från tryckt text (inte bevisade i Lean)", "",
         "| Fynd | Föreskrift | Tryckt text | Anmärkning |", "|---|---|---|---|"]
for r in cons:
    rows.append(f"| {r['id']} | {r['reg']} | {cell(r['printed_doc'])} | {cell(r['note'])} |")
rows += ["", "Bevisen finns i `AgencyLaw/F/*.lean` (ett bevis per samling: `findings_ok`), med data i `data/findings.csv`."]

s = (ROOT / "RAPPORT.md").read_text(encoding="utf-8")
s = re.sub(r"<!-- FINDINGS-SUMMARY -->.*?(?=\n## )", "<!-- FINDINGS-SUMMARY -->\n" + "\n".join(summary) + "\n", s, flags=re.S)
s = re.sub(r"<!-- FINDINGS-TABLE -->.*?(?=\n## )", "<!-- FINDINGS-TABLE -->\n" + "\n".join(tab + [""] + rows) + "\n", s, flags=re.S)
(ROOT / "RAPPORT.md").write_text(s, encoding="utf-8")
print(len(F), len(live), len(legacy), len(typos))
