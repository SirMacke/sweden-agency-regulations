import csv, re, sys
base = sys.argv[1]
docs = list(csv.DictReader(open(f'{base}/docs.csv')))
pat = re.compile(r'(\d+\s?[a-z]?)\s*kap\.\s*(\d+\s?[a-z]?(?:\s*(?:,|och|–|-)\s*\d+\s?[a-z]?)*)\s*§§?\s+socialtjänstlagen(?!\s*\()')
pat2 = re.compile(pat.pattern.replace('socialtjänstlagen(?!\\s*\\()', r'SoL\b'))
rows = []; tot = 0; tot2 = 0
for d in docs:
    t = open(f"{base}/{d['text_file']}").read()
    t = re.sub(r'(\w)-\s*\n\s*(\w)', r'\1\2', t)
    t = re.sub(r'soci-\s+altjänst', 'socialtjänst', t)
    t = re.sub(r'\s+', ' ', t)
    n = len(pat.findall(t)); a = len(pat2.findall(t))
    if n or a:
        rows.append({'reg': d['reg'], 'named_sol_refs': n, 'sol_abbrev_refs': a,
                     'cites_2001_453': t.count('2001:453'), 'cites_2025_400': t.count('2025:400'),
                     'examples': ' | '.join(sorted({m.group(0) for m in list(pat.finditer(t))+list(pat2.finditer(t))})[:5])})
        tot += n; tot2 += a
with open(f'{base}/named_sol.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=['reg','named_sol_refs','sol_abbrev_refs','cites_2001_453','cites_2025_400','examples'])
    w.writeheader(); w.writerows(sorted(rows, key=lambda r: (-r['named_sol_refs'], -r['sol_abbrev_refs'])))
print('total', tot, 'SoL-abbrev', tot2, 'regs', len(rows), pat2.pattern)
for r in sorted(rows, key=lambda r: (-r['named_sol_refs'], -r['sol_abbrev_refs'])): print(r['reg'], r['named_sol_refs'], r['sol_abbrev_refs'], r['cites_2001_453'], r['cites_2025_400'])
