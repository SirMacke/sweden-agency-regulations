"""Look for later county regulations that repeal a published or newly settled one, in the saved texts. Finds only clauses that print the number."""
import csv,re,glob,os,sys
W='/home/t3/foreskrifter/'; D='/home/t3/foreskrifter-dec25/data/recheck/'
S={r['slice_id']:r['settled'] for r in csv.DictReader(open(D+'settled.csv'))}; regs={}
def add(i,g,h):
    m=re.search(r'(\d{4})\s*:\s*(\d+)\s*$',g.strip())
    if m and h.startswith('LST'): regs.setdefault((h,g,int(m[1]),int(m[2])),[]).append(i)
for r in csv.DictReader(open(W+'results/findings.csv')):
    if S.get(r['id'])!='remove': add(r['id'],r['regulation'],r['collection'])
for f in glob.glob(D+'second_C*.csv'):
    if re.search(r'second_C\d\.csv$',f):
        for r in csv.DictReader(open(f)):
            if S.get(r['slice_id'],'')[:4]=='publ': add(r['slice_id'],r['regulation'],r['holder'])
T={}
for b in('work/LST*/txt','incoming/LST*/txt','work/county-recovery/txt','work/dec25/G*/txt','work/dec25/second_*/txt','work/county-archive-screen/**/txt'):
    for f in glob.glob(W+b+'/**/*.txt',recursive=True):
        n=re.search(r'(\d\d)\W?FS\D{0,3}(\d{4})\D{1,2}0*(\d+)',os.path.basename(f),re.I)
        T.setdefault(f,(n[1],int(n[2]),int(n[3])) if n else None)
print(len(regs),'regs',len(T),'texts')
rx=re.compile(r'(upphör|upphäv|ersätt|upphört)',re.I); by={}
for f,n in T.items():
    t=re.sub(r'\s+',' ',open(f,errors='replace').read()); 
    for m in re.finditer(r'((?:19|20)\d\d)\s?:\s?0*(\d{1,3})(?!\d)',t):
        c=t[max(0,m.start()-160):m.end()+110]
        if rx.search(c): by.setdefault((int(m[1]),int(m[2])),[]).append((f,n,c))
seen=set()
for (h,g,y,k),ids in sorted(regs.items()):
    for f,n,c in by.get((y,k),[]):
        cc=h[3:]
        if n and (n[0]!=cc or (n[1],n[2])==(y,k) or n[1]<y): continue
        if not n and f'/LST{cc}/' not in f: continue
        if re.search(rf'SFS {y}\s?:\s?{k}\b',c) and not re.search(rf'\d\d\s?FS\s?{y}\s?:\s?0*{k}\b',c): continue
        key=(g,n or os.path.basename(f))
        if key in seen: continue
        seen.add(key); print('##',g,ids[:4],'<-',os.path.basename(f),'|',c[-230:])
