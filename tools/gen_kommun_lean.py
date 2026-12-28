"""Generate municipal claims and their separate proof register from reviewed site inputs."""
import argparse
import csv
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_kommun_site import DATA, ROOT, build, indexed, read_csv, require

OUT = ROOT / "AgencyLaw/Municipal"
# Exact tokens in the print checks. Only the two unique titles in the pinned
# catalogue are accepted by name. No general fuzzy number or title matching.
TOKENS = {
    "M2-101": "1990: 1183", "M2-102": "1971 :511", "M2-103": "1971 :807",
    "M10-97": "1990: 1183", "M10-98": "1971 :511", "M10-99": "1971 :807",
    "M2-105": "1971.511", "M2-106": "1990:1 183",
    **dict.fromkeys(("M3-87", "M7-213", "M7-214"), "lagen om tillfällig försäljning"),
    **dict.fromkeys(("M3-88", "M4-76", "M4-77", "M4-78", "M4-86"), "renhållningslagen"),
}
NAMES = {"lagen om tillfällig försäljning": "1990:1183", "renhållningslagen": "1979:596"}


def literal(value):
    return json.dumps(value, ensure_ascii=False)


def citation(r, printed, context):
    """Use one continuous excerpt. Context from separate clauses cannot supply a number."""
    vid, sfs = r["verdict_id"], r["cited_sfs"]
    pages = ";".join(map(str, r["pages"]))
    if vid == "M6-194":
        # The second review and M6-14 preserve the lowercase L in this print.
        require("197l:807" in printed and "1971:807" not in printed, vid)
        return printed, pages, "", "ambiguous_glyph"
    if sfs in printed:
        return printed, pages, sfs, "number"
    if vid in TOKENS:
        token = TOKENS[vid]
        require(token in printed and NAMES.get(token, token.replace(" ", "").replace(".", ":")) == sfs, vid)
        if vid == "M7-213":  # The scan excerpt skips text immediately after the heading.
            printed = printed[printed.index(token):]
        return printed, pages, token, "name" if token in NAMES else "number_variant"
    if context:
        quote = context["quote"]
        require(sfs in quote and sfs == "2020:614", vid)
        if vid == "B4-212":
            return quote, context["page"], sfs, "parallel_citation"
        require("3 a–c §§" in printed and "3 a–c §§" in quote and "samma förordning" in quote
                and context["page"] == pages, vid)
        return quote, pages, sfs, "preceding_sentence"
    return printed, pages, "", "ambiguous_title" if vid == "M7-212" else "separate_edition_reference"


def designation(r, quote):
    if "repealed" in r:
        return "", ""
    chapter, part = r["chapter"], r["section"]
    require(re.fullmatch(r"[23]", chapter) and re.fullmatch(r"\d+[a-z]?", part), r["id"])
    article = f"{chapter}:{part}"
    if article in ("3:3a", "3:3b", "3:3c") and "3 kap. 3 a–c §§" in quote:
        return article, "3 kap. 3 a–c §§"
    match = re.search(rf"\b{chapter} [kK]ap\.? {part[:-1]} ?{part[-1]} ?§", quote)
    require(match, f"Missing section in {r['id']}")
    return article, match[0]


def excerpt(words, token, marker):
    """Bound kernel work to the contiguous citation. Preserve the full quote in the register."""
    start = words.index(token)
    end = start + len(token)
    if marker:
        pos = words.index(marker)
        start, end = min(start, pos), max(end, pos + len(marker))
    # Include the preceding act name where printed immediately before a number.
    name = re.search(r"[A-Za-zÅÄÖåäö-]+ +\($", words[:start])
    if name:
        start = name.start()
    if "3 a–c §§" in marker:
        # Keep the antecedent and reference in order. The full two sentences
        # are retained in the CSV. Short expressions bound kernel reduction.
        end = words.index("samma förordning", end) + len("samma förordning")
        return words[start:words.index(")", start)+1] + " […] " + words[words.index(marker):end]
    if words[end:end+1] in (")", "]"):
        end += 1
    return words[start:end]


def claim(r, v, pages, words, token, article, marker, act, key, digest):
    words = excerpt(words, token, marker)
    cat = f"{act['module']}.cat {act['ci']} {literal(key)}"
    if article:
        ev, kind = f".noArt {cat} {literal(article)}", ".danglingRef"
    else:
        ev, kind = f".actInactive {cat}", ".refToInactive"
    site = [r["kommunkod"], v["coll"] + " / " + r["reg"], "PDF " + pages, "SHA256 " + digest, r["url"]]
    return (f"  ⟨⟨{literal(r['id'])}, {kind},\n"
            f"    ⟨{', '.join(map(literal, site))}⟩,\n"
            f"    {literal(words)}, {literal(token)},\n"
            f"    {ev}, {literal(r['verdict_id'])}⟩, {literal(marker)}⟩")


def future_wording(laws, act):
    # SweLaw identifies the right provision but doesn't model its date marker.
    # Pin the Lexifina section itself, never infer a date from the Swedish quote.
    file = "2020/614/kap-4/8.md"
    raw = (laws.parent / file).read_bytes()
    require(hashlib.sha256(raw).hexdigest() == "d5971ed52cba5c31e9555a372f60a969dba8b393b8340dede91a51a1502ad08e",
            "4:8 wording has changed. Check the statute snapshot and all affected claims.")
    heading = re.search(r"^8 § /Träder i kraft I:2028-01-01/", raw.decode(), re.M)[0]
    ai, = [a["ai"] for a in act["arts"] if a["id"] == "4:8"]
    return f"""noncomputable def wording : FutureWording :=
  ⟨⟨{act['module']}.cat, {act['ci']}, "sfs-2020-614", some {ai}, "4:8", "", none⟩,
    {literal(file)}, {literal(heading)}, 20261028, 20280101⟩

"""


def future_claim(r, v, digest, words, pages):
    require((r["cited_sfs"], r["chapter"], r["section"], r["future_from"]) ==
            ("2020:614", "4", "8", "2028-01-01"), r["id"])
    marker = re.search(r"4 (?:kap\.? 8 §|kapitlet 8 §|kap 8-9§§)", words)[0]
    token = "2020:614" if "2020:614" in words else "avfallsförordningen"
    require(token in words, r["id"])
    site = [r["kommunkod"], v["coll"] + " / " + r["reg"], "PDF " + pages, "SHA256 " + digest, r["url"]]
    entry = (f"  ⟨{literal(r['id'])}, ⟨{', '.join(map(literal, site))}⟩,\n"
             f"    {literal(words)}, {literal(token)}, {literal(marker)}, {literal(r['verdict_id'])}⟩")
    return token, marker, entry


def paired_claim(r, v, digest, words, pages, anchor_data, act, key):
    # Every context row has a numbered citation in 1 § and a separate operative
    # use in the same print. Do not insert the number into the second quote.
    require(anchor_data["sha256"] == digest and key == "sfs-2011-927" and act["status"] == "repealed",
            r["id"])
    anchor = "avfallsförordningen (2011:927)"
    require(anchor in anchor_data["printed_quote"], r["id"])
    marker = {"12": "12 § Avfallsförordningen", "24": "24 § Avfallsförordningen",
              "74": "Avfallsförordningen 74§ 4p.", "": "bilaga 4 till avfallsförordningen"}[r["section"]]
    require(marker in words and r["cited_sfs"] not in words, r["id"])
    both = ";".join(dict.fromkeys([anchor_data["page"], pages]))
    first = claim(r, v, both, anchor, "2011:927", "", "", act, key, digest)
    return anchor, marker, both, f"  ⟨{first.strip()},\n    {literal(words)}, {literal(marker)}⟩"


def module(batch, claims, modules, wording):
    kind = {"Dec25Context": "ContextClaim", "Dec25Future": "FutureClaim"}.get(batch, "Claim")
    check = "(wording.ok && findings.all FutureClaim.ok)" if wording else f"findings.all {kind}.ok"

    imports = "".join(f"import {m}\n" for m in sorted(modules))
    namespace = "AgencyLaw.Municipal." + batch
    items = ",\n".join(claims)
    return f"""import AgencyLaw.Municipal.Check
{imports}
-- Generated by tools/gen_kommun_lean.py from the independent municipal reviews.
namespace {namespace}
open SweLaw AgencyLaw AgencyLaw.Municipal

{wording}noncomputable def findings : List {kind} := [
{items}
]

theorem findings_ok : {check} = true := by decide +kernel
theorem count : findings.length = {len(claims)} := by decide +kernel

end {namespace}
"""


def generate(laws, index):
    evidence = {}
    site = build(laws, evidence=evidence)
    require(site == json.loads((ROOT / "site/data/kommuner.json").read_text()), "Site differs from review")
    pilot = indexed(read_csv(DATA / "publication_M0.csv"), "id")
    contexts = indexed(read_csv(DATA / "proof_context.csv"), "sha256")
    anchors = {p["sha256"]: p for _, _, p in evidence.values()
               if "corrected_quote" in p and "avfallsförordningen (2011:927)" in p.get("printed_quote", "")}
    groups, modules, rows = defaultdict(list), defaultdict(set), []
    for r in site["records"]:
        if "intended" in r:
            continue
        vid, sfs = r["verdict_id"], r["cited_sfs"]
        batch, v, p = evidence[vid]
        digest = p["sha256"]
        printed = pilot[vid]["quote"] if batch == "M0" else p.get("printed_quote") or p["quote"]
        if vid == "M6-194":
            other = evidence["M6-14"][2]
            require((other["sha256"], other["page"]) == (digest, p["page"]), vid)
            printed = other["printed_quote"]
        printed = p.get("corrected_quote", printed).replace("\ufffe", "")
        pages = ";".join(map(str, r["pages"]))
        key = "sfs-" + sfs.replace(":", "-")
        act = index[key]
        article = anchor = ""
        if "future_from" in r:
            batch = "Dec25Future"
            words = printed
            token, marker, entry = future_claim(r, v, digest, words, pages)
            basis = "future_wording_number" if token == sfs else "future_wording_title"
        elif digest in anchors and sfs == "2011:927" and sfs not in printed:
            batch = "Dec25Context"
            words = printed
            anchor, marker, pages, entry = paired_claim(r, v, digest, words, pages, anchors[digest], act, key)
            token, basis = marker, "edition_in_1"
        else:
            context = contexts.get(digest) if batch != "Dec25" else None
            require(not context or context["municipality"] == p["municipality"], vid)
            words, pages, token, basis = citation(r, printed, context)
            article, marker = designation(r, words)
            if article:
                require(act["status"] == "inForce" and all(a["id"] != article for a in act["arts"]), vid)
            else:
                require(act["status"] == "repealed", vid)
            if token:
                entry = claim(r, v, pages, words, token, article, marker, act, key, digest)
        require(bool(token) != r.get("unproved", False), f"Proof status mismatch for {vid}")
        if token:
            groups[batch].append(entry)
            modules[batch].add(act["module"])
        rows.append(dict(id=r["id"], verdict_id=vid, municipality=v["coll"], reg=r["reg"],
                         cited_sfs=sfs, missing_section=article, proof="proved" if token else "unproved",
                         module=f"AgencyLaw.Municipal.{batch}" if token else "", basis=basis,
                         token=token, section_marker=marker, quote=words, page=pages,
                         site_pages=";".join(map(str, r["pages"])), url=r["url"], sha256=digest,
                         future_from=r.get("future_from", ""), edition_quote=anchor))
    require(len(rows) == len(evidence), "Unexpected review size")
    for batch, claims in groups.items():
        wording = future_wording(laws, index["sfs-2020-614"]) if batch == "Dec25Future" else ""
        (OUT / f"{batch}.lean").write_text(module(batch, claims, modules[batch], wording), encoding="utf-8")
    imports = ["Test", *groups]
    OUT.with_suffix(".lean").write_text("".join(f"import AgencyLaw.Municipal.{b}\n" for b in imports))
    with (ROOT / "results/municipal.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(Counter(r["basis"] for r in rows), Counter(r["proof"] for r in rows))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--laws", type=Path, default=Path.home() / "src/sweden-law/laws.csv")
    args = parser.parse_args()
    generate(args.laws, json.loads((ROOT / "build/sfs_index.json").read_text()))
