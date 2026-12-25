"""Like check_county_repeals.py, but matches the decision DATE of the old regulation in a later repeal or replacement clause."""
import csv,re,glob,os,sys
W='/home/t3/foreskrifter/'; D='/home/t3/foreskrifter-dec25/data/recheck/'; CTL=len(sys.argv)>1
S={r['slice_id']:r['settled'] for r in csv.DictReader(open(D+'settled.csv'))}; regs={}
def add(i,g,h):
    m=re.search(r'(\d{4})\s*:\s*(\d+)\s*$',g.strip())
    if m and h.startswith('LST'): regs.setdefault((h,g,int(m[1]),int(m[2])),[]).append(i)
if CTL:
    for r in csv.DictReader(open(D+'second_L1.csv')): add(r['slice_id'],r['regulation'],r['holder'])
else:
    for r in csv.DictReader(open(W+'results/findings.csv')):
        if S.get(r['id'])!='remove': add(r['id'],r['regulation'],r['collection'])
    for f in glob.glob(D+'second_C?.csv'):
        for r in csv.DictReader(open(f)):
            if S.get(r['slice_id'],'')[:4]=='publ': add(r['slice_id'],r['regulation'],r['holder'])
T={}
for b in('work/LST*/txt','incoming/LST*/txt','work/county-recovery/txt','work/dec25/G*/txt','work/dec25/second_*/txt','work/_batch*','work/dec25/A3','work/dec25/A4','work/county-archive-screen'):
    for f in glob.glob(W+b+'/**/*.txt',recursive=True):
        a=os.path.basename(f); n=re.search(r'(\d\d)\W?FS\D{0,3}(\d{4})\D{1,2}0*(\d+)',a,re.I) or re.search(r'^(\d\d)-(\d{4})-(\d+)',a); T[f]=(n[1],int(n[2]),int(n[3])) if n else None
MON='januari|februari|mars|april|maj|juni|juli|augusti|september|oktober|november|december'
dt=re.compile(r'(\d{1,2})\s+('+MON+r')\s+((?:19|20)\d\d)',re.I); rx=re.compile(r'upphör|upphäv|ersätt|upphört',re.I)
own={}; by={}
want={(h[3:],y,k):(h,g) for h,g,y,k in regs}; txt={}
for f,n in T.items():
    t=re.sub(r'\s+',' ',open(f,errors='replace').read())
    if n and n in want:
        for m in dt.finditer(t[:3500]+' '+t[-1500:]):
            if n[1]-1<=int(m[3])<=n[1]: own.setdefault(want[n],set()).add((int(m[1]),m[2].lower(),int(m[3])))
    for m in dt.finditer(t):
        c=t[max(0,m.start()-260):m.end()+160]
        if rx.search(c): by.setdefault((int(m[1]),m[2].lower(),int(m[3])),[]).append((f,n,c))
print(len(regs),'regs, dates for',len(own),';',len(T),'texts'); seen=set()
for (h,g,y,k),ids in sorted(regs.items()):
    for d in own.get((h,g),()):
        for f,n,c in by.get(d,[]):
            if n and (n[0]!=h[3:] or n[1]<=y): continue
            if not n and f'/LST{h[3:]}/' not in f: continue
            key=(g,n or os.path.basename(f))
            if key in seen: continue
            seen.add(key); print('##',g,ids[:4],d,'<-',os.path.basename(f),'|',c[90:])
