#!/usr/bin/env python3
"""Find archived official SKVFS/RSFS prints and secondary issue sources.

Run with .venv/bin/python tools/fetch_skvfs_archive.py [--offline].
Never requests any skatteverket.se URL; originals are only archive query data.
"""
import argparse
import base64
import csv
import hashlib
import gzip
import io
import json
import re
import time
import urllib.error
import urllib.parse as urlparse
import urllib.request
from collections import Counter, defaultdict
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'work/skvfs_archive/raw'
OUT = ROOT / 'incoming/SKVFS-archive'
UA = 'Mozilla/5.0 (compatible; research-crawler/0.1)'
HOSTS = {'web.archive.org', 'archive.org', 'lagen.nu'}
MAX_REQUESTS = 1500
FIELDS = ['timestamp', 'url', 'status', 'bytes', 'cache_file', 'error']
ISSUE_RE = re.compile(r'\b(SKVFS|RSFS)[\s_\-]*(\d{4})[\s_:.\-]*0*(\d+)(?!\d)', re.I)


def issue_ids(s):
    return {f'{series.upper()} {year}:{int(num)}'
            for series, year, num in ISSUE_RE.findall(urlparse.unquote_plus(s))}


def read_csv(path):
    with path.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def write_csv(path, fields, rows):
    with path.open('w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


class Robots:
    """Longest matching rule, with wildcard/end anchor and crawl-delay."""
    def __init__(self, content):
        groups = []
        agents, rules, delay = [], [], 0
        for line in content.splitlines():
            key, _, value = line.split('#', 1)[0].partition(':')
            key, value = key.strip().lower(), value.strip()
            if key == 'user-agent':
                if rules or delay:
                    groups.append((agents, rules, delay))
                    agents, rules, delay = [], [], 0
                agents.append(value.lower())
            elif agents and key in ('allow', 'disallow') and value:
                rules.append((key == 'allow', value))
            elif agents and key == 'crawl-delay':
                try:
                    delay = float(value)
                except ValueError:
                    pass
        groups.append((agents, rules, delay))
        # Our product token is research-crawler, not the compatibility UA prefix.
        matches = [(max((len(a) if a != '*' else 0 for a in agents
                         if a == '*' or a in 'research-crawler'), default=-1), r, d)
                   for agents, r, d in groups]
        best = max((m[0] for m in matches), default=-1)
        self.rules = [rule for n, rs, d in matches if n == best and n >= 0 for rule in rs]
        self.delay = max([1.1] + [d for n, rs, d in matches if n == best and n >= 0])

    def permits(self, url):
        path = urlparse.urlsplit(url).path or '/'
        query = urlparse.urlsplit(url).query
        if query:
            path += '?' + query
        matches = []
        for allow, pattern in self.rules:
            end = pattern.endswith('$')
            if end:
                pattern = pattern[:-1]
            rx = re.escape(pattern).replace(r'\*', '.*') + ('$' if end else '')
            if re.match(rx, path):
                matches.append((len(pattern.replace('*', '')), allow))
        return max(matches, default=(0, True))[1]


class Fetch:
    def __init__(self, offline):
        self.offline = offline
        self.last = {}
        self.robots = {}
        self.notes = set()
        self.blocked = set()
        self.entries = []
        self.opener = urllib.request.build_opener(NoRedirect)
        RAW.mkdir(parents=True, exist_ok=True)
        OUT.mkdir(parents=True, exist_ok=True)
        for path in sorted(RAW.glob('*.json')):
            row = json.loads(path.read_text())
            self.entries.append(row)
            if row['status'] in (403, 429):
                self.blocked.add(urlparse.urlsplit(row['url']).hostname)
        self.save_log()

    def save_log(self):
        write_csv(OUT / 'requests.csv', FIELDS,
                  [{k: row.get(k, '') for k in FIELDS}
                   for row in sorted(self.entries, key=lambda r: r['timestamp'])])

    def request(self, url):
        u = urlparse.urlsplit(url)
        host = u.hostname
        if u.scheme != 'https' or host not in HOSTS or u.netloc != host:
            self.notes.add(f'Refused non-allowlisted URL: {url}')
            return None, b''
        key = hashlib.sha256(url.encode()).hexdigest()
        meta = RAW / (key + '.json')
        body = RAW / (key + '.body')
        if meta.exists():
            return json.loads(meta.read_text()), body.read_bytes()
        if host in self.blocked or self.offline or len(self.entries) >= MAX_REQUESTS:
            return None, b''
        delay = self.robots[host].delay if host in self.robots else 1.1
        time.sleep(max(0, delay - (time.monotonic() - self.last.get(host, 0))))
        timestamp = datetime.now(timezone.utc).isoformat()
        error, location, data = '', '', b''
        try:
            with self.opener.open(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=45) as res:
                status, location, data = res.status, res.headers.get('Location', ''), res.read()
        except urllib.error.HTTPError as exc:
            status, location, data = exc.code, exc.headers.get('Location', ''), exc.read()
        except (OSError, urllib.error.URLError) as exc:
            status, error = 'error', str(exc)
        self.last[host] = time.monotonic()
        row = dict(timestamp=timestamp, url=url, status=status, bytes=len(data),
                   cache_file=str(body.relative_to(ROOT)), error=error, location=location)
        body.write_bytes(data)
        meta.write_text(json.dumps(row, ensure_ascii=False))
        self.entries.append(row)
        self.save_log()
        print(status, url, flush=True)
        if status in (403, 429):
            self.blocked.add(host)
        return row, data

    def get(self, url, depth=0):
        host = urlparse.urlsplit(url).hostname
        if host not in HOSTS or depth > 5:
            self.notes.add(f'Refused redirect/URL: {url}')
            return b'', url
        if host not in self.robots:
            robot_url = f'https://{host}/robots.txt'
            row, body = self.request(robot_url)
            if not row or row['status'] not in (200, 404, 410):
                self.notes.add(f'{host}: robots.txt unavailable ({row["status"] if row else "not cached"}); no further requests')
                return b'', url
            self.robots[host] = Robots(body.decode(errors='replace') if row['status'] == 200 else '')
        if not self.robots[host].permits(url):
            self.notes.add(f'{host}: robots.txt disallows {url}')
            return b'', url
        row, body = self.request(url)
        if not row:
            return b'', url
        if row['status'] == 200:
            return body, url
        if row['status'] in (301, 302, 303, 307, 308) and row['location']:
            return self.get(urlparse.urljoin(url, row['location']), depth + 1)
        self.notes.add(f'{host}: {row["status"]} for {url}')
        return b'', url


def cdx(fetch, url, filters, collapse='urlkey'):
    q = urlparse.urlencode([('url', url), ('output', 'json'),
                            *[('filter', f) for f in filters], ('collapse', collapse),
                            ('fl', 'timestamp,original,mimetype,statuscode,digest')])
    data, _ = fetch.get('https://web.archive.org/cdx/search/cdx?' + q)
    if not data:
        return []
    try:
        rows = json.loads(data)
        return [dict(zip(rows[0], row)) for row in rows[1:]]
    except (ValueError, TypeError, IndexError) as exc:
        fetch.notes.add(f'Invalid CDX response for {url}: {exc}')
        return []


def agency_url(url):
    host = urlparse.urlsplit(url).hostname or ''
    return host == 'skatteverket.se' or host.endswith('.skatteverket.se')


def filename(url):
    return urlparse.unquote_plus(urlparse.urlsplit(url).path.rsplit('/', 1)[-1])


def print_candidate(url, reg):
    name = filename(url)
    matches = ISSUE_RE.search(name)
    if not matches or issue_ids(matches.group()) != {reg}:
        return False
    if matches.start() != 0:
        return False
    # A Skatteverket omtryck may be the official numbered print itself.
    if re.fullmatch(r'[\s_.-]*omtryck\.pdf', name[matches.end():], re.I):
        return True
    # Additional files are never substitutes for a numbered printed issue.
    return not re.search(r'(?i)bilaga|rättelse|rattelse|omtryck|grundavdrag|personbilar\.pdf|lastbilar\.pdf|månadslön|tabeller', name[matches.end():])


def candidate_order(row):
    name = filename(row['original'])
    m = ISSUE_RE.search(name)
    exact = bool(m and re.fullmatch(r'[\s_.-]*\.pdf', name[m.end():], re.I))
    return (exact, urlparse.urlsplit(row['original']).hostname == 'www4.skatteverket.se', row['timestamp'])


def snapshot(timestamp, original):
    return f'https://web.archive.org/web/{timestamp}id_/{original}'


def unpack_snapshot(url):
    m = re.match(r'https://web\.archive\.org/web/(\d{14})(?:[a-z_]+)?/(https?://.+)', url)
    return m.groups() if m else (None, None)


def verify_pdf(fetch, reg, candidate):
    url = snapshot(candidate['timestamp'], candidate['original'])
    data, actual = fetch.get(url)
    ts, original = unpack_snapshot(actual)
    if not data or not ts or not agency_url(original):
        return None
    if not data.startswith(b'%PDF-'):
        fetch.notes.add(f'{reg}: archive response is not PDF: {actual}')
        return None
    digest = candidate.get('digest', '')
    if digest and digest != '-' and ts == candidate['timestamp']:
        actual_digest = base64.b32encode(hashlib.sha1(data).digest()).decode()
        if actual_digest != digest:
            fetch.notes.add(f'{reg}: CDX digest mismatch: {actual}')
            return None
    try:
        from pypdf import PdfReader
        reader = PdfReader(io.BytesIO(data))
        first = reader.pages[0].extract_text() or ''
        header = re.search(r'(?im)^\s*(SKVFS|RSFS)\s+(\d{4})\s*:\s*(\d+)\s*$', first)
        found = issue_ids(header.group()) if header else set()
        if found != {reg} or not re.search(r'(?i)författningssamling|utkom från trycket|ISSN', first):
            fetch.notes.add(f'{reg}: printed header not verified ({sorted(found)}): {actual}')
            return None
        content = '\n\n'.join(p.extract_text(extraction_mode='layout') or '' for p in reader.pages)
    except Exception as exc:
        fetch.notes.add(f'{reg}: PDF extraction failed ({exc}): {actual}')
        return None
    if 'omtryck' in filename(original).lower():
        fetch.notes.add(f'{reg}: verified agency print labelled omtryck (reprint): {actual}')
    fn = reg.replace(' ', '-').replace(':', '-')
    (OUT / 'txt' / (fn + '.txt')).write_text(content, encoding='utf-8')
    pdfdir = RAW.parent / 'pdf'
    pdfdir.mkdir(exist_ok=True)
    (pdfdir / (fn + '.pdf')).write_bytes(data)
    return {'issue': reg, 'snapshot_url': actual, 'timestamp': ts,
            'sha256': hashlib.sha256(data).hexdigest(), 'original_url': original,
            'text_layer': 'yes'}


class Links(HTMLParser):
    def __init__(self, data):
        super().__init__(convert_charrefs=True)
        if data.startswith(b'\x1f\x8b'):
            data = gzip.decompress(data)
        self.links = []
        self.current = None
        self.feed(data.decode('utf-8', errors='replace'))

    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            self.current = [dict(attrs).get('href', ''), '']

    def handle_data(self, data):
        if self.current:
            self.current[1] += data

    def handle_endtag(self, tag):
        if tag == 'a' and self.current:
            self.links.append(tuple(self.current))
            self.current = None


def detail_candidates(fetch, reg, detail):
    if not detail or ('web.archive.org' in fetch.blocked and not fetch.offline):
        return []
    detail_prefix = detail.split('?')[0] + '*'
    rows = cdx(fetch, detail_prefix, ['statuscode:200', 'mimetype:text/html'])
    rows.sort(key=lambda row: row['timestamp'], reverse=True)
    results = []
    for row in rows[:2]:
        if not agency_url(row['original']):
            continue
        data, _ = fetch.get(snapshot(row['timestamp'], row['original']))
        if not data:
            continue
        if b'Request Rejected' in data[:2000]:
            fetch.notes.add(f'{reg}: archived detail page contains the original WAF rejection, not a print link: {row["original"]}')
            continue
        for href, label in Links(data).links:
            absolute = urlparse.urljoin(row['original'], href)
            _, archived_original = unpack_snapshot(absolute)
            absolute = archived_original or absolute
            # Issue link labels sometimes identify a long title-only PDF filename.
            exact_label = ' '.join(label.split()).casefold() == reg.casefold()
            named_reprint = (issue_ids(filename(absolute)) == {reg}
                             and 'omtryck' in filename(absolute).lower())
            if (agency_url(absolute) and not filename(absolute).lower().endswith(('.xml', '.zip'))
                    and (print_candidate(absolute, reg) or exact_label or named_reprint)):
                for candidate in cdx(fetch, absolute, ['statuscode:200']):
                    if agency_url(candidate['original']):
                        results.append(candidate)
        if results:
            break
    return results


def secondary_sources(fetch, remaining):
    # The current catalogue lists series and years separately. Check only relevant years.
    results, listed = {}, {}
    landing, url = fetch.get('https://lagen.nu/dataset/myndfs')
    for href, label in Links(landing).links:
        if href == '/foreskrift/':
            catalogue, cat_url = fetch.get(urlparse.urljoin(url, href))
            break
    else:
        catalogue, cat_url = landing, url
    for href, label in Links(catalogue).links:
        series_match = re.fullmatch(r'/foreskrift/(skvfs|rsfs)/', href)
        if not series_match:
            continue
        series = series_match.group(1).upper()
        years = {reg.split()[1].split(':')[0] for reg in remaining if reg.startswith(series + ' ')}
        if not years:
            continue
        series_page, series_url = fetch.get(urlparse.urljoin(cat_url, href))
        for year_href, year_label in Links(series_page).links:
            ym = re.fullmatch(r'/foreskrift/(?:skvfs|rsfs)/(\d{4})/', year_href)
            if not ym or ym.group(1) not in years:
                continue
            year_page, year_url = fetch.get(urlparse.urljoin(series_url, year_href))
            for issue_href, issue_label in Links(year_page).links:
                match = re.fullmatch(r'/(skvfs|rsfs)/(\d{4}):(\d+)/?', issue_href, re.I)
                if match:
                    series_name, year, num = match.groups()
                    reg = f'{series_name.upper()} {year}:{int(num)}'
                    if reg in remaining:
                        listed[reg] = urlparse.urljoin(year_url, issue_href)
    # Try each residual canonical issue path even if not indexed, since an amendment
    # might have a stand-alone page but not a year catalogue entry. Require its own title.
    for reg in sorted(remaining):
        series, number = reg.lower().split()
        target = listed.get(reg, f'https://lagen.nu/{series}/{number}')
        data, actual = fetch.get(target)
        if not data:
            continue
        title = re.search(r'<title>(.*?)</title>', data.decode('utf-8', errors='replace'), re.S | re.I)
        if (title and title.group(1).upper().startswith(reg.upper() + ' ')
                and urlparse.urlsplit(actual).path.rstrip('/') == f'/{series}/{number}'
                and re.search(rb'<meta\s+name="description"\s+content="[^""]+', data, re.I)):
            results[reg] = actual
        else:
            fetch.notes.add(f'{reg}: secondary page did not identify this exact issue: {actual}')
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--offline', action='store_true', help='reconstruct outputs using cached responses only')
    args = parser.parse_args()
    fetch = Fetch(args.offline)
    (OUT / 'txt').mkdir(exist_ok=True)
    register = read_csv(ROOT / 'docs/collections/skvfs-register-2026.csv')
    status = {r['reg']: r for r in read_csv(ROOT / 'incoming/SKVFS/fetch-status.csv')}
    missing = {r['reg'] for r in register if status[r['reg']]['number_in_text'] != 'yes'}
    found = {}
    candidates = defaultdict(list)
    rows = cdx(fetch, 'www4.skatteverket.se/download/*',
               ['statuscode:200', 'mimetype:application/pdf', 'original:.*(?i:skvfs|rsfs).*'])
    for row in rows:
        if agency_url(row['original']):
            for reg in issue_ids(filename(row['original'])) & missing:
                if print_candidate(row['original'], reg):
                    candidates[reg].append(row)
    print(f'CDX returned {len(rows)} rows; print candidates for {len(candidates)} of {len(missing)} missing issues', flush=True)
    register_order = [r['reg'] for r in register if r['reg'] in missing]
    for reg in register_order:
        if 'web.archive.org' in fetch.blocked and not fetch.offline:
            break
        seen = set()
        for candidate in sorted(candidates.get(reg, []), key=candidate_order, reverse=True):
            digest = candidate['digest']
            if digest in seen and digest != '-':
                continue
            seen.add(digest)
            if result := verify_pdf(fetch, reg, candidate):
                found[reg] = result
                break
    # Details are only necessary for still missing items.
    for reg in register_order:
        if 'web.archive.org' in fetch.blocked and not fetch.offline:
            break
        if reg in found:
            continue
        for candidate in sorted(detail_candidates(fetch, reg, status[reg]['detail_url']), key=candidate_order, reverse=True):
            if result := verify_pdf(fetch, reg, candidate):
                found[reg] = result
                break
    secondary = secondary_sources(fetch, missing - found.keys())
    coverage = []
    pdfs = []
    for r in register:
        issue = r['reg']
        base = r['base_reg'] or issue
        if issue not in missing:
            src = status[issue]
            state, url = 'obtained-before', src['pdf_url'] or src['detail_url']
        elif issue in found:
            state, url = 'wayback-official', found[issue]['snapshot_url']
            pdfs.append({'reg': base, **found[issue]})
        elif issue in secondary:
            state, url = 'secondary-only', secondary[issue]
        else:
            state, url = 'none', ''
        coverage.append({'reg': issue, 'kind': r['kind'], 'base_reg': r['base_reg'],
                         'status': state, 'source_url': url})
    write_csv(OUT / 'pdfs.csv', ['reg', 'issue', 'snapshot_url', 'timestamp', 'sha256', 'original_url', 'text_layer'], pdfs)
    write_csv(OUT / 'coverage.csv', ['reg', 'kind', 'base_reg', 'status', 'source_url'], coverage)
    counts = Counter(r['status'] for r in coverage)
    groups = defaultdict(list)
    for r in coverage:
        groups[r['base_reg'] or r['reg']].append(r['status'])
    complete = sum(all(s in {'wayback-official', 'obtained-before'} for s in group) for group in groups.values())
    previous = sum(all(s == 'obtained-before' for s in group) for group in groups.values())
    summary = (f'Wayback official PDFs for {counts["wayback-official"]} of {len(missing)} missing items '
               f'({complete} bases complete with all listed amendments, {complete-previous} newly complete); '
               f'secondary-only for {counts["secondary-only"]}; none for {counts["none"]}.')
    for host in fetch.blocked:
        fetch.notes.add(f'{host}: stopped further network requests after HTTP 403/429')
    blocks = '\n'.join(f'- {note}' for note in sorted(fetch.notes)) or '- None.'
    report = f'''# SKVFS/RSFS archive coverage — January 2026 register

{summary}

- Register: {len(register)} issues; {len(groups)} base regulations; {counts['obtained-before']} issues obtained before this run ({previous} complete bases).
- The [CDX API](https://web.archive.org/cdx/search/cdx) returned {len(rows)} PDF URL records for the agency download prefix (status 200, PDF MIME, series-name filter, URL-key collapse). {len(candidates)} missing issues had candidate print filenames. Only archived responses with a PDF signature, matching CDX digest (when provided), matching printed first-page issue header and agency-print markers were accepted.
- For remaining mapped issues, archived detail-page links were checked where available. No direct request was made to any `skatteverket.se` host, including robots.txt.
- The [lagen.nu agency regulations catalogue](https://lagen.nu/foreskrift/skvfs/) and residual canonical issue pages were checked; matching page titles identify candidate-finding sources only, never counted as printed PDFs. No secondary source counts toward complete bases.
- Official prints were extracted with pypdf layout extraction, one file per issue (pypdf warned that optional fontTools was absent for some symbol fonts; inspect the PDF for questionable characters). Image-only PDFs cannot pass the printed-number text verification requirement; attachments, separate annexes, correction sheets and consolidations are not substitutes for the identified issue. Completeness refers to the register's numbered issues, not independent annexes.
- {len(fetch.entries)} network requests in cache, logged in `incoming/SKVFS-archive/requests.csv`; robots.txt checked before each host's content, at least 1.1 seconds between requests to a host. Cached responses are under `work/skvfs_archive/raw/`. `--offline` makes no network requests and reconstructs the tables/text from that cache.

## Blocks and exceptions

{blocks}
'''
    (OUT / 'NOTES.md').write_text(report, encoding='utf-8')
    (ROOT / 'docs/collections/skvfs-archive-coverage.md').write_text(report, encoding='utf-8')
    print(summary, flush=True)


if __name__ == '__main__':
    main()
