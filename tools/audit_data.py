"""Shared inputs for reporting and importing verified agency-regulation findings."""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_csv(path):
    with (ROOT / path).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def registry(phase1=False):
    rows = read_csv("data/checked.csv")
    if phase1:
        rows = [r for r in rows if r["phase"] == "1"]
    for col in ("dir", "prefix"):
        if len(rows) != len({r[col] for r in rows}):
            raise ValueError(f"Duplicate {col} in data/checked.csv")
    return rows


def checked(rows):
    return [r for r in rows if r["status"] == "checked"]


def print_checks():
    rows = read_csv("data/verified/print_check.csv")
    by_id = {r["id"]: r for r in rows}
    if len(by_id) != len(rows):
        raise ValueError("Duplicate print check ids")
    return by_id


# Literal alternatives checked in the December re-read. The catalogue key
# stays canonical, but the proof must check the token actually in the print.
# The two titles have distinct wording from their successors.
_ALTERNATIVE = {
    "1961:568": (
        r"1961(?:-12-01)?,? (?:\((?:SFS )?nr\.? 568\)|nr 568)"
        r"|förordning(?:en)?(?: den 1 dec(?:ember)? 1961| 1\.12\.1961)? om brandfarliga varor"
    ),
    "1975:69": r"lagen om explosiva och brandfarliga varor",
    "1981:574": r"1981: 574",
}


def print_token(sfs, words, *, literal_only=False):
    """Match one exact SFS token or one of the reviewed title/number forms."""
    if re.search(rf"(?<![0-9]){re.escape(sfs)}(?![0-9])", words):
        return sfs
    if not literal_only and sfs in _ALTERNATIVE:
        m = re.search(rf"(?<!\w)(?:{_ALTERNATIVE[sfs]})(?:(?!\w)|(?<=\)))", words)
        if m:
            return m[0]
    return None


def matching_print_check(coll, row, prints, *, typo=False, required=True):
    """Require an exact provision and SFS number in the evidence, not row order."""
    candidates = [p for p in prints.values()
                  if (re.fullmatch(rf"P2-{re.escape(coll)}-S?[0-9]+", p["id"]) or
                      (typo and p["id"] in (f"TYPO-{row['reg']}", f"TYPO-{row['reg']} ({row['prov']})")))
                  and p["reg"] == row["reg"] and p["prov"] == row["prov"]]
    sfs = row["cited_sfs"].strip()
    matches = [p for p in candidates
               if print_token(sfs, p["printed_quote"], literal_only=typo)]
    if not matches and not required:
        return None
    if len(matches) != 1:
        raise ValueError(f"{coll}: expected one print check for {row['reg']} / {row['prov']} / "
                         f"{row['cited_sfs']}; found {len(matches)} (provision matches: "
                         f"{[p['id'] for p in candidates]})")
    return matches[0]


# Historical manual checks lack BFS.csv; preserve the original wording.
BFS_TYPOS = [
    ("BFS", {"reg": reg, "prov": "ingressen", "note":
             '"plan- och byggförordningen (2011:388)"; rätt nummer är 2011:338. Kontrollerat i den tryckta PDF:en.'})
    for reg in ("BFS 2013:6 (omtryck av BFS 2011:19)", "BFS 2013:7")
]


def verified_typos(collections, prints):
    result = []
    for c in collections:
        coll = c["dir"]
        path = f"data/verified/{coll}.csv"
        if coll == "BFS" and c["phase"] == "1":
            result.extend(BFS_TYPOS)
        if not (ROOT / path).exists() and coll == "BFS" and c["phase"] == "1":
            continue
        for r in read_csv(path):
            if r["status"] != "typo":
                continue
            # Negative checks can quote a different SFS number. Only a
            # matching positive check qualifies a verified typo for publication.
            pc = matching_print_check(coll, r, prints, typo=True, required=False)
            if pc and pc["found"] == "yes":
                result.append((coll, r))
    return result


# These are documented Phase 1 consolidation discrepancies, not all withdrawn
# findings: a negative print check alone does not establish a consolidation error.
CONSOLIDATION_NOTES = {
    "FFFS-2": "Den tryckta ändringen FFFS 2024:8 gav 1 a kap. 10 § ny lydelse utan hänvisningen till 19 kap. 9 § lagen "
              "(2007:528). Den konsoliderade versionen (t.o.m. FFFS 2026:37) har kvar den äldre lydelsen från FFFS 2013:3.",
    "SOS-13": "Hänvisningen till lagen (1998:531) ändrades i den tryckta texten till patientsäkerhetslagen (2010:659) "
              "redan genom SOSFS 2011:16 (lydelser enligt HSLF-FS 2017:35 och HSLF-FS 2022:51). Den konsoliderade "
              "versionen på webben har kvar den gamla hänvisningen.",
    "TYPO-SOSFS 2009:31": "SOSFS 2011:16 rättade det felskrivna numret \"(2002:11)\" i 6 kap. 4 § till 2002:297. Den "
              "konsoliderade versionen har kvar felskrivningen. Lagen (2002:297) om biobanker är dessutom upphävd sedan "
              "2023 (se SOS-14 och SOS-15).",
    "TYPO-CSNFS 2001:1": "Den konsoliderade versionen (t.o.m. CSNFS 2025:4) anger studiestödsförordningen (2000:665) i "
              "inledningen till de allmänna råden till 3 kap. 23 § första stycket 2 i 12 kap. Den tryckta "
              "ändringsförfattningen CSNFS 2018:2 anger det rätta numret 2000:655.",
    "P2-AAFS-3": "Den tryckta ändringen ÅFS 2019:1 gav de allmänna råden till 6 § en hänvisning till 2 § lagen "
              "(2018:1250) om tillgodoräknande av tid för frihetsberövande. Den konsoliderade versionen av ÅFS 2013:3 har "
              "kvar den äldre hänvisningen till 19 a § lagen (1974:202).",
}


def consolidation_diffs(collections, prints):
    dirs = {c["dir"] for c in collections}
    for id_, coll in (("FFFS-2", "FFFS"), ("SOS-13", "SOS"), ("TYPO-SOSFS 2009:31", "SOS"), ("TYPO-CSNFS 2001:1", "CSNFS"), ("P2-AAFS-3", "AAFS")):
        if coll in dirs:
            p = prints[id_]
            if p["found"] != "no":
                raise ValueError(f"Expected negative print check for {id_}")
            yield coll, {**p, "note": CONSOLIDATION_NOTES[id_]}
