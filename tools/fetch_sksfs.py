#!/usr/bin/env python3
"""Fetch Skogsstyrelsen's current regulations."""
from pathlib import Path
import runpy, re, csv
from datetime import date
shared = runpy.run_path(str(Path(__file__).with_name('fetch_afs.py')))
Fetch, links = shared['Fetch'], shared['links']
COLL = 'SKSFS'
LIST = 'https://www.skogsstyrelsen.se/lag-och-tillsyn/forfattningar/'
def main():
    import html
    f=Fetch(COLL); rows=[]
    listing=f.get(LIST,'list.html').decode()
    for block in listing.split('<div class="block-regulation">')[1:]:
        h=re.search(r'<h2>(.*?)</h2>',block,re.S).group(1)
        num=re.search(r'(\d{4})\s*:?\s*(\d+)',h); reg='SKSFS '+num.group(1)+':'+num.group(2)
        if reg in ('SKSFS 1998:2','SKSFS 2013:1','SKSFS 2005:3'): continue
        u,title=next(links(block,LIST)); base=(reg,u,'Grundföreskrift'); later=[]
        for tr in re.findall(r'<tr>(.*?)</tr>',block,re.S):
            cells=[' '.join(html.unescape(re.sub(r'<[^>]+>',' ',td)).split()) for td in re.findall(r'<td[^>]*>(.*?)</td>',tr,re.S)]
            if len(cells)!=4 or cells[2]>date.today().isoformat(): continue
            v,l=next(links(tr,LIST)); n=re.search(r'\d{4}:\d+',cells[0]); a='SKSFS '+n.group(); typ=cells[3]
            if typ=='Omtryck': base=(a,v,typ); later=[]
            else: later.append((a,v,typ))
        fn=reg.replace(' ','-').replace(':','-'); an=base[0].replace(' ','-').replace(':','-')
        text=f.pdf(base[1],an+'-printed.pdf'); note='printed '+base[0]+' ('+base[2]+')'; kind='base-only'
        for a,v,typ in later:
            suf='-annex' if typ.startswith('Bilaga') else '-correction' if typ.startswith('Rättelse') else ''
            text+='\n=== AMENDMENT '+a+' '+typ+' ===\n'+f.pdf(v,a.replace(' ','-').replace(':','-')+suf+'-printed.pdf')
            note+='; '+a+' ('+typ+')'; kind='base+amendments'
        (f.txt/(fn+'.txt')).write_text(text)
        rows.append([reg,title,'txt/'+fn+'.txt',kind,note,base[1],date.today().isoformat()]); f.save(rows)
        print(reg,note,len(text),flush=True)
if __name__ == '__main__': main()
