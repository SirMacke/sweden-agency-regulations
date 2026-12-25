"""Find old-style SFS citations: 'den 1 december 1961 (nr 568)', '1961-12-01 (nr 568)', '(1961 nr 568)', 'SFS nr 568/1961', 'SFS 1961 nr 568'."""
import csv,glob,json,os,re
W='/home/t3/foreskrifter/'
M='januari|februari|mars|april|maj|juni|juli|augusti|september|oktober|november|december'
rx=re.compile(r'(?:\b\d{1,2}\s+(?:'+M+r')\s+(?P<a>1[89]\d\d|20\d\d)|\b(?P<b>1[89]\d\d|20\d\d)-\d\d-\d\d|\b(?P<c>1[89]\d\d|20\d\d))\s*,?\s*\(?\s*(?:SFS\s*)?nr\.?\s*(?P<n>\d{1,4})\b|\bSFS\s*(?:nr\.?\s*)?(?P<n2>\d{1,4})\s*/\s*(?P<d>1[89]\d\d|20\d\d)\b',re.I)
law=re.compile(r'(lag|balk|förordning|kungörelse|stadga|cirkulär|brev|reglemente|instruktion|SFS)\w*',re.I)
idx=json.load(open(W+'build/sfs_index.json'))
pub=[(r['regulation'],r['cited_sfs']) for r in csv.DictReader(open(W+'results/findings.csv'))]
fs=sorted({f for b in ('work/*/txt','incoming/*/txt','work/dec25/*/txt') for f in glob.glob(W+b+'/**/*',recursive=True) if os.path.isfile(f) and os.path.getsize(f)<8e6})
out=csv.writer(open('hits.csv','w',newline='')); out.writerow('collection file sfs status published context'.split())
n=h=0
for f in fs:
    n+=1; t=re.sub(r'\s+',' ',open(f,errors='replace').read()); seen=set()
    for m in rx.finditer(t):
        y=m['a'] or m['b'] or m['c'] or m['d']; s=f"{y}:{int(m['n'] or m['n2'])}"
        c=t[max(0,m.start()-170):m.end()+90]
        if s in seen or not law.search(t[max(0,m.start()-120):m.end()+60]): continue
        seen.add(s); st=idx.get('sfs-'+s.replace(':','-'),{}).get('status','not in index')
        b=os.path.basename(f); q=any(x==s and re.search(r'(?<!\d)'+r'\D{1,3}0*'.join(re.findall(r'\d+',g)[-2:])+r'(?!\d)',b) for g,x in pub)
        out.writerow([f.replace(W,'').split('/txt/')[0].split('/')[-1],f.replace(W,''),s,st,'yes' if q else '',c]); h+=1
print(n,'files',h,'citations')
