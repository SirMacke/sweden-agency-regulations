#!/usr/bin/env python3
"""Fill the findings sections of RAPPORT.md from data/findings.csv and data/verified/*.csv.

Usage: python3 -I tools/report_tables.py
"""
import csv, re
from collections import Counter
from pathlib import Path

F = list(csv.DictReader(open("data/findings.csv", encoding="utf-8")))
V = {c: list(csv.DictReader(open(f"data/verified/{c}.csv", encoding="utf-8"))) for c in ("FFFS", "SOS")}
NAME = {"BFS": "Boverket (BFS)", "FFFS": "Finansinspektionen (FFFS)", "SOS": "Socialstyrelsen (SOSFS, HSLF-FS)"}
CAND = {c: sum(1 for _ in csv.DictReader(open(f"data/verified/{c}-candidates.csv", encoding="utf-8")))
        for c in ("BFS", "FFFS", "SOS")}

def cell(x):
    return (x or "").replace("|", "/").replace("\n", " ")

live = [f for f in F if f["class"] == "live"]
legacy = [f for f in F if f["class"] == "legacy"]
typos = [(c, r) for c, rows in V.items() for r in rows if r["status"] == "typo"]
summary = [
    f"- **{len(F)} hänvisningar till lag som inte längre gäller**, i {len({f['reg'] for f in F})} föreskrifter. Alla har "
    "kontrollerats mot den gällande texten och bevisats i Lean.",
    f"  - **{len(live)} i bestämmelser som fortfarande tillämpas** ({len({f['reg'] for f in live})} föreskrifter). Det här "
    "är redaktionella fel som kan rättas vid nästa ändring.",
    f"  - **{len(legacy)} i föreskrifter som hör till en ordning som har upphört** ({len({f['reg'] for f in legacy})} "
    "föreskrifter). Här är frågan snarare om föreskriften behövs.",
    f"- **{len(typos) + 2} felskrivna SFS-nummer** (t.ex. \"inkassolagen (1974:82)\" för 1974:182). De kan inte bevisas "
    "i Lean och redovisas separat.",
    f"- Granskade kandidater: BFS {CAND['BFS']}, FFFS {CAND['FFFS']}, Socialstyrelsen {CAND['SOS']}. Övriga sorterades "
    "bort som övergångsbestämmelser, redan ändrade bestämmelser eller lag som träder i kraft efter 28 oktober 2026.",
]
by = Counter((f["coll"], f["class"]) for f in F)
tab = ["| Samling | Gällande lydelse, fel | Föreskrift för upphörd ordning |", "|---|---|---|"]
for c in ("BFS", "FFFS", "SOS"):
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
         "| Samling | Föreskrift | Var | Anmärkning |", "|---|---|---|---|",
         "| BFS | BFS 2013:6 (omtryck av BFS 2011:19) | ingressen | \"plan- och byggförordningen (2011:388)\"; rätt nummer är 2011:338. Kontrollerat i den tryckta PDF:en. |",
         "| BFS | BFS 2013:7 | ingressen | \"plan- och byggförordningen (2011:388)\"; rätt nummer är 2011:338. Kontrollerat i den tryckta PDF:en. |"]
for c, r in typos:
    rows.append(f"| {c} | {r['reg']} | {cell(r['prov'])} | {cell(r['note'])} |")
rows += ["", "Bevisen finns i `AgencyLaw/F/*.lean` (ett bevis per samling: `findings_ok`), med data i `data/findings.csv`."]

s = Path("RAPPORT.md").read_text(encoding="utf-8")
s = re.sub(r"<!-- FINDINGS-SUMMARY -->.*?(?=\n## )", "<!-- FINDINGS-SUMMARY -->\n" + "\n".join(summary) + "\n", s, flags=re.S)
s = re.sub(r"<!-- FINDINGS-TABLE -->.*?(?=\n## )", "<!-- FINDINGS-TABLE -->\n" + "\n".join(tab + [""] + rows) + "\n", s, flags=re.S)
Path("RAPPORT.md").write_text(s, encoding="utf-8")
print(len(F), len(live), len(legacy), len(typos) + 2)
