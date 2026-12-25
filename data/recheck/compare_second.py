"""Join the two blind readers per slice with the first verdict: second_result.csv (one row per item) and a summary."""
import csv,collections,os
H=os.path.dirname(os.path.abspath(__file__))+'/'
R=lambda p:list(csv.DictReader(open(H+p,newline=''))) if os.path.exists(H+p) else []
first={r['id']:r['first_verdict'] for r in R('proposals.csv')}
for n in('H1','H2','H3','H4'): first.update({f"{n}:{r['id']}":r['verdict'] for r in R(n+'.csv')})
for n in('G2','G3','G4','G5','G6','S1'): first.update({f"{n}:{r['id']}":r['status'] for r in R(n+'-candidates.csv')})
out=[]
for s in('PA','PK','M1','M2','M3','C1','C2','C3','C4','C5','C6','L1'):
    base=R(f'second_{s}.csv'); v={x:{r['slice_id']:r for r in R(f'second_{s}_{x}.csv')} for x in 'ab'}
    c=collections.Counter()
    for r in base:
        a,b=(v[x].get(r['slice_id'],{}) for x in 'ab'); va,vb=a.get('verdict','-'),b.get('verdict','-')
        st='open' if '-' in(va,vb) else 'agree' if va==vb and va!='doubt' else 'both doubt' if va==vb else 'disagree'
        c[st]+=1
        out.append(dict(slice=s,slice_id=r['slice_id'],holder=r['holder'],regulation=r['regulation'],provision=r['provision'] or r['section'],cited_sfs=r['cited_sfs'],first=first.get(r['slice_id'],''),reader_a=va,reader_b=vb,state=st,quote_ok=a.get('quote_ok','')+'/'+b.get('quote_ok',''),reason_a=a.get('reason',''),reason_b=b.get('reason','')))
    extra=[i for x in 'ab' for i in v[x] if i not in {r['slice_id'] for r in base}]
    if base: print(s,len(base),dict(c),'unknown ids:',extra[:5])
with open(H+'second_result.csv','w',newline='') as f:
    w=csv.DictWriter(f,list(out[0])); w.writeheader(); w.writerows(out)
