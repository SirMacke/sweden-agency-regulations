#!/usr/bin/env python3
"""AFS: agency list of current regulations and linked publication histories."""
import csv, re, html, time, urllib.request, urllib.error, urllib.robotparser, urllib.parse, hashlib, subprocess
from pathlib import Path
from datetime import date
from collections import Counter
ROOT = Path(__file__).resolve().parents[1]
UA = 'Mozilla/5.0 (compatible; research-crawler/0.1)'
COLL = 'AFS'
LIST = 'https://www.av.se/arbetsmiljoarbete-och-inspektioner/publikationer/foreskrifter/'

class Fetch:
    def __init__(self, coll):
        self.out = ROOT / 'work' / coll
        self.raw = self.out / 'raw'
        self.txt = self.out / 'txt'
        self.raw.mkdir(parents=True, exist_ok=True)
        self.txt.mkdir(exist_ok=True)
        self.robots = {}
        self.last = {}
    def network(self, url):
        host = urllib.parse.urlsplit(url).netloc
        time.sleep(max(0, 1.1 - (time.monotonic() - self.last.get(host, 0))))
        # Redirect destinations are checked separately before following.
        class NoRedirect(urllib.request.HTTPRedirectHandler):
            def redirect_request(self, *args, **kwargs):
                return None
        try:
            with urllib.request.build_opener(NoRedirect).open(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=35) as res:
                return res.read()
        finally:
            self.last[host] = time.monotonic()
    def get(self, url, name=None):
        u = urllib.parse.urlsplit(url)
        origin = u.scheme + '://' + u.netloc
        if origin not in self.robots:
            robotsfile = self.raw / ('robots-' + u.netloc + '.txt')
            if not robotsfile.exists():
                try:
                    robotsfile.write_bytes(self.network(origin + '/robots.txt'))
                except urllib.error.HTTPError as e:
                    if e.code not in (404, 410): raise
                    robotsfile.write_text('')
            rp = urllib.robotparser.RobotFileParser()
            rp.parse(robotsfile.read_text(errors='replace').splitlines())
            self.robots[origin] = rp
        if not self.robots[origin].can_fetch(UA, url):
            raise RuntimeError('robots.txt disallows ' + url)
        path = self.raw / (name or hashlib.sha256(url.encode()).hexdigest()[:20])
        if not path.exists():
            try:
                path.write_bytes(self.network(url))
            except urllib.error.HTTPError as e:
                if e.code not in (301, 302, 303, 307, 308): raise
                path.write_bytes(self.get(urllib.parse.urljoin(url, e.headers['Location'])))
        return path.read_bytes()
    def pdf(self, url, name):
        self.get(url, name)
        from pypdf import PdfReader
        return '\n'.join(p.extract_text() or '' for p in PdfReader(self.raw / name).pages)
    def save(self, rows):
        with (self.out/'docs.csv').open('w', newline='') as f:
            w = csv.writer(f)
            w.writerow(['reg','title','text_file','text_kind','version_note','source_url','retrieved'])
            w.writerows(rows)

def links(t, url):
    for href, label in re.findall(r'<a\b[^>]*\bhref=[\"\']([^\"\']+)[\"\'][^>]*>(.*?)</a>', t, re.S|re.I):
        yield urllib.parse.urljoin(url, html.unescape(href)), ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', label)).split())

def main():
    f = Fetch(COLL)
    listing = list(links(f.get(LIST, 'list.html').decode(), LIST))
    bases = {u: title for u,title in listing if re.search(r'/afs-20231?\d/$', u) and re.search(r'\(AFS 2023:\d+\)',title)}
    assert len(bases) == 15, len(bases)
    rows = []
    for url,title in bases.items():
        reg = re.search(r'AFS 2023:\d+', title).group()
        fn = reg.replace(' ', '-').replace(':','-')
        page = f.get(url, fn+'.html').decode()
        hist = next(u for u,l in links(page,url) if 'forfattningshistorik-' in u)
        hlinks = list(links(f.get(hist, fn+'-history.html').decode(), hist))
        pdfs = [(u,l) for u,l in hlinks if '.pdf' in u.lower()]
        print(reg, pdfs, flush=True)
        base = next(u for u,l in pdfs if 'Grundföreskrifter' in l)
        # Use the official printed base and published amendments listed on the current index.
        amendments = [(m.group(),u) for u,l in pdfs if (m := re.fullmatch(r'AFS \d{4}:\d+',l.removesuffix(', pdf')))]
        # AFS 2025:4 enters into force on 1 January 2029 (printed final clause).
        amendments = [(am,u) for am,u in amendments if am != 'AFS 2025:4']
        amendments.sort(key=lambda x: tuple(map(int,x[0].split()[1].split(':'))))
        parts = [f.pdf(base,fn+'-base.pdf')]
        for am,u in amendments:
            parts.append('=== AMENDMENT '+am+' ===\n'+f.pdf(u,am.replace(' ','-').replace(':','-')+'.pdf'))
        corrections = [(u,l) for u,l in pdfs if 'rättelsesida' in l]
        for i,(u,l) in enumerate(corrections,1):
            parts.append('=== CORRECTION '+l+' ===\n'+f.pdf(u,fn+'-correction-'+str(i)+'.pdf'))
        (f.txt/(fn+'.txt')).write_text('\n'.join(parts))
        rows.append([reg,title,'txt/'+fn+'.txt','base+amendments' if amendments or corrections else 'base-only', ('last listed amendment '+amendments[-1][0] if amendments else 'no amendments listed') + (f'; {len(corrections)} correction pages' if corrections else ''),hist,date.today().isoformat()])
        f.save(rows)
if __name__ == '__main__': main()
