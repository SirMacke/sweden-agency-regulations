"""Build blind second-reader slices (second_<SLICE>.csv): no verdicts, no reasons. Run once per batch of proposals."""
import csv, glob, os, re
W='/home/t3/foreskrifter/'; H=os.path.dirname(os.path.abspath(__file__))+'/'
R=lambda p:list(csv.DictReader(open(p,newline='')))
loc={}
for f in glob.glob(W+'work/**/pdfs.csv',recursive=True)+glob.glob(W+'work/**/docs.csv',recursive=True)+glob.glob(W+'incoming/**/*.csv',recursive=True):
    try: rows=R(f)
    except Exception: continue
    for r in rows:
        s=r.get('sha256') or r.get('sha')
        p=r.get('file') or r.get('path') or r.get('filename') or r.get('name') or ''
        if s and p:
            for q in (p,os.path.join(os.path.dirname(f),p),W+p,os.path.join(os.path.dirname(f),'raw',p),os.path.join(os.path.dirname(f),'pdf',p)):
                if os.path.isfile(q): loc.setdefault(s,os.path.abspath(q)); break
F='slice_id kind holder regulation provision cited_sfs section quote page document_url sha256 local_file'.split()
def put(name,rows):
    with open(H+f'second_{name}.csv','w',newline='') as h:
        w=csv.DictWriter(h,F); w.writeheader(); w.writerows(rows)
    print(name,len(rows),'local file known:',sum(bool(r['local_file']) for r in rows))
pub={r['id']:r for f in glob.glob(H+'assign_[AB]*.csv') for r in R(f)}
P=[pub[r['id']] for r in R(H+'proposals.csv')]
def fromA(r): return dict(slice_id=r['id'],kind='published',holder=r['collection'],regulation=r['regulation'],provision=r['provision'],cited_sfs=r['cited_sfs'],section='',quote='',page='',document_url=r['printed_url'],sha256='',local_file='')
def fromB(r): return dict(slice_id=r['id'],kind='published',holder=r['municipality'],regulation=r['reg'],provision='',cited_sfs=r['cited_sfs'],section=r['missing_section'],quote=r['quote'],page=r['page'],document_url=r['url'],sha256=r['sha256'],local_file=loc.get(r['sha256'],''))
put('PA',[fromA(r) for r in P if 'collection' in r]); put('PK',[fromB(r) for r in P if 'municipality' in r])
def H_(n,skip=()): return [dict(slice_id=f'{n}:'+r['id'],kind='new',holder=r['municipality'],regulation=r['reg'],provision='',cited_sfs=r['cited_sfs'],section=r['section'],quote=r['quote'],page=r['page'],document_url=r['document_url'],sha256=r['sha256'],local_file=loc.get(r['sha256'],'')) for r in R(H+n+'.csv') if r['verdict'] in('confirm','typo') and r['id'] not in skip]
def C_(n): return [dict(slice_id=f'{n}:'+r['id'],kind='new',holder=r['collection'],regulation=r['reg'],provision=r['prov'],cited_sfs=r['cited_sfs'],section=(r['kap']+':' if r['kap'] else '')+r['par'],quote=r['quote'],page=r['page'],document_url=r['printed_url'],sha256=r['sha256'],local_file=loc.get(r['sha256'],'')) for r in R(H+n+'-candidates.csv') if r['status'] in('confirmed','typo')]
put('M1',H_('H1',{'M6-65','M6-155','M5-75'})+H_('H4'))
put('M2',H_('H2',{'M8-32','M8-33'}))
s1=[dict(r) for r in C_('S1') if r['regulation']=='SKOLFS 2024:317']
put('C1',C_('G2')+C_('G6')+s1); put('C2',C_('G3'))
put('M3',H_('H3'))
g4=C_('G4')
put('C3',[r for r in g4 if r['holder'] in('LST05','LST09')]); put('C4',[r for r in g4 if r['holder'] not in('LST05','LST09')])
g5=C_('G5')
for r in g5: r['quote']='[standard wording, may differ from the page; write the exact words in reason] '+r['quote']
put('C5',[r for r in g5 if r['holder']=='LST20']); put('C6',[r for r in g5 if r['holder']!='LST20'])
