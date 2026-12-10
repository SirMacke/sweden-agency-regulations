"""Supplement scan.py with a transparent named-act (no immediate SFS number)
occurrence inventory. This is a lexical count, not a legal/paragraphed verification."""
import csv
import re
from pathlib import Path

NAMES = (
    "ordningslagen", "avfallsförordningen", "miljöbalken",
    "renhållningslagen", "hälsoskyddslagen", "hälsoskyddsförordningen",
    "livsmedelslagen", "livsmedelsförordningen", "alkohollagen",
    "fastighetstaxeringslagen", "plan- och bygglagen", "plan- och byggförordningen",
    "miljöprövningsförordningen", "arbetsmiljölagen", "arbetsmiljöförordningen",
    "marknadsföringslagen", "brottsbalken", "jordabalken", "kommunallagen",
    "förvaltningslagen", "lagen om tillfällig försäljning",
    "lagen om allmänna vattentjänster", "lagen om tillsyn över hundar och katter",
    "lagen om brandfarliga och explosiva varor", "lagen om skydd mot olyckor",
    "lagen om gaturenhållning och skyltning", "lagen om folkbokföring",
    "lagen om tobak och liknande produkter", "tobakslagen",
    "förordningen om producentansvar för förpackningar",
    "förordningen om producentansvar för elutrustning",
    "förordningen om producentansvar för returpapper",
    "förordningen om producentansvar för batterier",
    "förordningen om producentansvar för däck",
    "förordningen om producentansvar för bilar",
    "förordningen om miljöfarlig verksamhet och hälsoskydd",
)
pattern = re.compile(r"\b(?:" + "|".join(map(re.escape, NAMES)) + r")\b", re.I)
root=Path("work/kommun")
with Path("data/kommun_pilot/named.csv").open("w",encoding="utf-8",newline="") as f:
    w=csv.writer(f)
    w.writerow(["municipality","reg","page","name","context"])
    for d in sorted(root.glob("*/docs.csv")):
        for doc in csv.DictReader(d.open()):
            p=d.parent/doc["text_file"]
            for page,raw in enumerate(p.read_text().split("\f"),1):
                text=re.sub(r"(\w)-\s*\n\s*(\w)",r"\1\2",raw)
                text=" ".join(text.split())
                for m in pattern.finditer(text):
                    if re.match(r"\s*\(?\s*(?:SFS\s*)?\d{3,4}\s*:\s*\d+",text[m.end():],re.I):
                        continue
                    # Long-form titles may have SFS number inserted before "om";
                    # the match cannot span that number, so those are excluded.
                    w.writerow([d.parent.name,doc["reg"],page,m.group().lower(),text[max(0,m.start()-60):m.end()+60]])
