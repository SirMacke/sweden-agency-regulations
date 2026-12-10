// Slow, resumable SKVFS fetch through a dedicated Chrome (see README.md, "SKVFS slow loop").
// Usage: node tools/browser_fetch/skvfs_slow.mjs [--limit N] [--batch 25] [--no-push] [--gap-ms 31000] [--max-minutes M] [--clear-stop]
//
// Rules (Max, 10 Dec 2026): at least 30 s between any two requests to skatteverket.se, strictly one at a
// time; the first request of a run is one normal load of the all-years listing; stop for good at the first
// rejection (403/429, F5 "Request Rejected", challenge page) and never retry or wait it out. No sign-ins,
// no proxies, no challenge solving. After the probe load, CDP request interception fails every request
// the script did not issue itself, so page scripts cannot add requests between the paced ones.
//
// Each detail page is read with one same-origin fetch() in the listing tab; a printed PDF whose link text
// or filename names exactly that issue is fetched with one more request. State (done items, hashes, last
// request time, stop reason) lives in %LOCALAPPDATA%\agency-fetch\skvfs-state.json, raw files under
// %LOCALAPPDATA%\agency-fetch\skvfs\. Every --batch items, skvfs_build.py rewrites incoming/SKVFS/ and the
// script commits and pushes it to browser-fetch/2026-12-10-skvfs. Rerun the same command to resume.
import { spawn, spawnSync } from 'node:child_process';
import { mkdirSync, readFileSync, writeFileSync, existsSync, renameSync } from 'node:fs';
import { join, resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { createServer } from 'node:net';
import { once } from 'node:events';
import { createHash } from 'node:crypto';

const BRANCH = 'browser-fetch/2026-12-10-skvfs';
const LISTING = 'https://www4.skatteverket.se/rattsligvagledning/115.html?year=Alla';
const ORIGIN = 'https://www4.skatteverket.se';
const repo = resolve(dirname(fileURLToPath(import.meta.url)), '..', '..');
const root = join(process.env.LOCALAPPDATA, 'agency-fetch');
const stage = join(root, 'skvfs');
const stateFile = join(root, 'skvfs-state.json');
const profile = join(process.env.LOCALAPPDATA, 'agency-fetch-chrome');
const chrome = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';

const argv = process.argv.slice(2);
const opt = (name, dflt) => { const i = argv.indexOf(name); return i >= 0 ? argv[i + 1] : dflt; };
const LIMIT = Number(opt('--limit', '100000'));
const MAX_MIN = Number(opt('--max-minutes', '100000')); // no new item starts after this many minutes
const BATCH = Number(opt('--batch', '25'));
const GAP = Math.max(30000, Number(opt('--gap-ms', '31000')));
const PUSH = !argv.includes('--no-push');

const sleep = ms => new Promise(r => setTimeout(r, ms));
const now = () => new Date().toISOString();
const log = (...a) => console.log(now(), ...a);
mkdirSync(join(stage, 'html'), { recursive: true });
mkdirSync(join(stage, 'pdf'), { recursive: true });

let state = existsSync(stateFile) ? JSON.parse(readFileSync(stateFile, 'utf8'))
  : { version: 1, items: {}, requests: [], lastRequestEnd: 0, stop: null, runs: [] };
const save = () => { writeFileSync(stateFile + '.tmp', JSON.stringify(state, null, 1)); renameSync(stateFile + '.tmp', stateFile); };

if (argv.includes('--clear-stop') && state.stop) {
  // Only on Max's explicit decision; the cleared stop is kept in the state file.
  (state.clearedStops ||= []).push({ ...state.stop, cleared: new Date().toISOString() });
  state.stop = null; save();
}
if (state.stop?.kind === 'rejected') {
  log(`State records a rejection at ${state.stop.time} (${state.stop.reason}). Not starting; Max decides whether to clear it.`);
  process.exit(2);
}

// ---------- queue: register items with a mapped detail URL, newest first, minus done ----------
function csvRows(text) {
  const rows = []; let row = [], f = '', q = false;
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (q) { if (c === '"') { if (text[i + 1] === '"') { f += '"'; i++; } else q = false; } else f += c; }
    else if (c === '"') q = true;
    else if (c === ',') { row.push(f); f = ''; }
    else if (c === '\n') { row.push(f.replace(/\r$/, '')); rows.push(row); row = []; f = ''; }
    else f += c;
  }
  if (f || row.length) { row.push(f); rows.push(row); }
  const [h, ...rest] = rows;
  return rest.filter(r => r.length > 1).map(r => Object.fromEntries(h.map((k, i) => [k, r[i] ?? ''])));
}
const register = csvRows(readFileSync(join(repo, 'docs/collections/skvfs-register-2026.csv'), 'utf8'));
const detailUrl = Object.fromEntries(csvRows(readFileSync(join(repo, 'incoming/SKVFS/printed-status.csv'), 'utf8'))
  .map(r => [r.reg, r.detail_url]));
const prevStatus = Object.fromEntries(csvRows(readFileSync(join(repo, 'incoming/SKVFS/fetch-status.csv'), 'utf8'))
  .map(r => [r.reg, r.source]));
const key = reg => { const m = reg.match(/^(\w+) (\d{4}):(\d+)$/); return Number(m[2]) * 10000 + Number(m[3]); };
const queue = register
  .filter(r => detailUrl[r.reg] && !state.items[r.reg] && (prevStatus[r.reg] || 'not fetched') === 'not fetched')
  .sort((a, b) => key(b.reg) - key(a.reg));
log(`queue ${queue.length} items (register ${register.length}); state has ${Object.keys(state.items).length}`);

// ---------- dedicated Chrome over CDP ----------
const probeSrv = createServer(); probeSrv.listen(0, '127.0.0.1'); await once(probeSrv, 'listening');
const port = probeSrv.address().port; await new Promise(r => probeSrv.close(r));
let child, ws, sessionId, nextId = 1;
const pending = new Map();
let allowUrl = null; // the single request currently permitted once interception is on
let intercepting = false;
const blockedLog = [];
let probeRequests = 0;
let stopping = false;

function send(method, params = {}, sid, timeoutMs = 60000) {
  return new Promise((res, rej) => {
    const id = nextId++;
    const timer = setTimeout(() => { pending.delete(id); rej(new Error(`CDP timeout: ${method}`)); }, timeoutMs);
    pending.set(id, { res, rej, timer });
    ws.send(JSON.stringify({ id, method, params, ...(sid ? { sessionId: sid } : {}) }));
  });
}

async function startChrome() {
  child = spawn(chrome, [`--user-data-dir=${profile}`, `--remote-debugging-port=${port}`,
    '--remote-debugging-address=127.0.0.1', '--no-first-run', '--no-default-browser-check', 'about:blank'],
  { windowsHide: true, stdio: 'ignore' });
  state.chromePid = child.pid; save();
  log(`dedicated Chrome pid ${child.pid}, port ${port}`);
  let version;
  for (let i = 0; i < 60 && !version; i++) {
    if (child.exitCode !== null) throw new Error('Dedicated Chrome exited (profile in use by another instance?)');
    try { version = await (await fetch(`http://127.0.0.1:${port}/json/version`)).json(); } catch { await sleep(500); }
  }
  if (!version) throw new Error('DevTools endpoint not available');
  ws = new WebSocket(version.webSocketDebuggerUrl);
  await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });
  ws.onmessage = ev => {
    const m = JSON.parse(ev.data);
    if (m.id && pending.has(m.id)) {
      const { res, rej, timer } = pending.get(m.id); pending.delete(m.id); clearTimeout(timer);
      m.error ? rej(new Error(m.error.message)) : res(m.result);
    }
    if (m.method === 'Network.requestWillBeSent' && !intercepting && /skatteverket\.se/.test(new URL(m.params.request.url).host))
      probeRequests++;
    if (m.method === 'Fetch.requestPaused') {
      const { requestId, request } = m.params;
      if (allowUrl && request.url === allowUrl) {
        allowUrl = null; // one-shot
        send('Fetch.continueRequest', { requestId }, m.sessionId).catch(() => {});
      } else {
        blockedLog.push({ time: now(), url: request.url.slice(0, 200) });
        send('Fetch.failRequest', { requestId, errorReason: 'BlockedByClient' }, m.sessionId).catch(() => {});
      }
    }
  };
  const { targetId } = await send('Target.createTarget', { url: 'about:blank' });
  ({ sessionId } = await send('Target.attachToTarget', { targetId, flatten: true }));
  await send('Page.enable', {}, sessionId);
  await send('Network.enable', {}, sessionId);
  await send('Browser.setDownloadBehavior', { behavior: 'allowAndName', downloadPath: join(stage, 'downloads'), eventsEnabled: true });
}

async function closeChrome() {
  try { if (ws?.readyState === WebSocket.OPEN) { await Promise.race([send('Browser.close'), sleep(2000)]); ws.close(); } } catch { /* closing */ }
  if (child && child.exitCode === null) {
    await Promise.race([once(child, 'exit'), sleep(3000)]);
    if (child.exitCode === null) spawnSync('taskkill', ['/PID', String(child.pid), '/T', '/F']);
  }
  log('dedicated Chrome closed');
}

const evaluate = async (expression, timeoutMs = 200000) => {
  const r = await send('Runtime.evaluate', { expression, returnByValue: true, awaitPromise: true }, sessionId, timeoutMs);
  if (r.exceptionDetails) throw new Error('page evaluation failed: ' + (r.exceptionDetails.exception?.description || r.exceptionDetails.text));
  return r.result.value;
};

// ---------- pacing and rejection ----------
class Rejection extends Error {}
const REJECT = /request rejected|requested url was rejected|access denied|support id|captcha|verify (that )?you are human|checking your browser|är du en robot|security check/i;

async function gate(url) {
  // also count from the last start, in case a killed run never recorded its end
  const wait = Math.max(state.lastRequestEnd || 0, state.lastRequestStart || 0) + GAP - Date.now();
  if (wait > 0) await sleep(wait);
  if (stopping) throw new Error('stopping');
  state.lastRequestStart = Date.now();
  state.requests.push({ time: now(), url });
  save();
}
const ended = () => { state.lastRequestEnd = Date.now(); save(); };

async function probe() {
  await gate(LISTING);
  let page = { title: '', text: '', n: 0, tspd: false };
  try {
    await send('Page.navigate', { url: LISTING }, sessionId);
    // A normal load: F5 may first serve its automatic script check (TSPD) and then load the listing by
    // itself. Only wait for the listing to render (no interaction); nothing is intercepted until then.
    for (let i = 0; i < 45 && page.n < 100; i++) {
      await sleep(2000);
      try {
        page = await evaluate(`({url:location.href,title:document.title,text:document.body?.innerText||'',
          n:document.querySelectorAll('a[href*="rattsligvagledning/"]').length,
          tspd:[...document.scripts].some(s=>/TSPD/.test(s.src+s.textContent.slice(0,2000)))})`, 10000);
      } catch { /* document replaced during load */ }
    }
    await sleep(3000); // let the listing's own subresources finish
    await send('Fetch.enable', { patterns: [{ urlPattern: '*' }] }, sessionId);
    intercepting = true;
  } finally { ended(); }
  writeFileSync(join(stage, `probe-${Date.now()}.txt`), [now(), page.title, `TSPD script: ${page.tspd}`, '', page.text].join('\n'));
  log(`probe: "${page.title}", ${page.n} detail links, ${page.text.length} chars, ${probeRequests} requests in the normal load`);
  if (REJECT.test(page.title + '\n' + page.text.slice(0, 3000)) || page.n < 100)
    throw new Rejection(`probe: listing did not render within 90 s (title "${page.title}", ${page.text.length} chars, F5 TSPD script ${page.tspd ? 'present' : 'absent'})`);
  writeFileSync(join(stage, 'listing-latest.txt'), page.text);
}

async function pageFetch(url, asPdf) {
  if (new URL(url).origin !== ORIGIN) throw new Error('not same-origin: ' + url);
  await gate(url);
  const blockedBefore = blockedLog.length;
  allowUrl = url;
  let r;
  try {
    r = await evaluate(`(async () => {
      const u = ${JSON.stringify(url)};
      const ctl = new AbortController(); const t = setTimeout(() => ctl.abort(), 150000);
      try {
        const r = await fetch(u, { credentials: 'same-origin', redirect: 'manual', signal: ctl.signal });
        const ct = r.headers.get('content-type') || '';
        const buf = new Uint8Array(await r.arrayBuffer());
        const out = { status: r.status, type: r.type, ct, bytes: buf.length };
        const isPdf = buf.length > 4 && String.fromCharCode(...buf.subarray(0, 5)) === '%PDF-';
        if (${asPdf} && isPdf) {
          let s = ''; for (let i = 0; i < buf.length; i += 0x8000) s += String.fromCharCode.apply(null, buf.subarray(i, i + 0x8000));
          out.b64 = btoa(s); out.pdf = true; return out;
        }
        const text = new TextDecoder('utf-8').decode(buf);
        const d = new DOMParser().parseFromString(text, 'text/html');
        out.title = d.title; out.text = (d.body?.innerText || d.body?.textContent || '').slice(0, 4000);
        const main = d.querySelector('main');
        out.main = main ? main.outerHTML : '';
        out.hasBody = !!d.querySelector('div.body');
        out.links = [...(main || d).querySelectorAll('a[href]')].map(a => ({ text: (a.textContent || '').trim().replace(/\\s+/g, ' '), href: new URL(a.getAttribute('href'), u).href }));
        return out;
      } catch (e) { return { error: String(e) }; } finally { clearTimeout(t); }
    })()`);
  } finally { allowUrl = null; ended(); }
  const blockedNow = blockedLog.slice(blockedBefore);
  if (blockedNow.length) log(`interception blocked ${blockedNow.length} other request(s) during this fetch: ${blockedNow.map(b => b.url).join(' ')}`);
  if (r.error) { // network error: stop. Unless our own interception blocked something, treat it as a rejection.
    if (blockedNow.length) throw new Error(`fetch failed after local blocking for ${url}: ${r.error}`);
    throw new Rejection(`network failure for ${url}: ${r.error}`);
  }
  if (r.status === 403 || r.status === 429 || r.status >= 500)
    throw new Rejection(`HTTP ${r.status} for ${url}`);
  if (!r.pdf && REJECT.test((r.title || '') + '\n' + (r.text || '').slice(0, 3000)))
    throw new Rejection(`challenge/rejection page for ${url}: ${(r.title || '')} ${(r.text || '').slice(0, 160).replace(/\s+/g, ' ')}`);
  return r;
}

const fname = reg => reg.replace(' ', '-').replace(':', '-');
function exactPdfLinks(reg, links) {
  const norm = s => { const m = s.trim().match(/^(RSFS|SKVFS)\s*(\d{4})\s*[:_ -]\s*(\d+)(?:\.pdf)?$/i); return m ? `${m[1].toUpperCase()} ${m[2]}:${Number(m[3])}` : ''; };
  const pdfs = links.filter(a => { try { return new URL(a.href).pathname.toLowerCase().endsWith('.pdf'); } catch { return false; } });
  const exact = pdfs.filter(a => norm(a.text) === reg || norm(decodeURIComponent(new URL(a.href).pathname.split('/').pop())) === reg);
  return { pdfs, hrefs: [...new Set(exact.map(a => a.href))] };
}

async function fetchItem(row) {
  const reg = row.reg, url = detailUrl[reg];
  const item = { reg, detail_url: url, fetched: now() };
  const p = await pageFetch(url, false);
  item.http = p.status;
  if (p.type === 'opaqueredirect' || p.status === 0) { item.status = 'redirect'; return item; }
  if (p.status !== 200) { item.status = `http-${p.status}`; return item; }
  if (!p.main) throw new Rejection(`unexpected page without <main> for ${url}: ${p.title}`);
  writeFileSync(join(stage, 'html', fname(reg) + '.html'), p.main);
  item.html = `html/${fname(reg)}.html`;
  item.html_sha256 = createHash('sha256').update(p.main).digest('hex');
  const mainLinks = p.links;
  const { pdfs, hrefs } = exactPdfLinks(reg, mainLinks);
  item.attachments = mainLinks.filter(a => /\/download\//.test(a.href)).map(a => ({ text: a.text.slice(0, 120), href: a.href }));
  if (hrefs.length > 1) { item.status = p.hasBody ? 'web' : 'no-text'; item.note = 'ambiguous exact printed PDF links'; return item; }
  if (!hrefs.length) { item.status = p.hasBody ? 'web' : 'no-text'; if (pdfs.length) item.note = 'PDF links, none naming this issue'; return item; }
  const pdfUrl = hrefs[0];
  if (new URL(pdfUrl).origin !== ORIGIN) { item.status = p.hasBody ? 'web' : 'no-text'; item.note = 'printed PDF on another host, not fetched: ' + pdfUrl; return item; }
  const f = await pageFetch(pdfUrl, true);
  if (!f.pdf) {
    if (f.status === 404) { item.status = p.hasBody ? 'web' : 'no-text'; item.note = 'printed PDF link 404'; return item; }
    throw new Rejection(`printed PDF link returned non-PDF (HTTP ${f.status}, ${f.ct}) for ${pdfUrl}`);
  }
  const buf = Buffer.from(f.b64, 'base64');
  const name = fname(reg) + '.pdf';
  writeFileSync(join(stage, 'pdf', name), buf);
  item.pdf = { name: `pdf/${name}`, url: pdfUrl, sha256: createHash('sha256').update(buf).digest('hex'), bytes: buf.length };
  item.status = 'pdf';
  return item;
}

// ---------- build, commit, push ----------
function git(...a) {
  const r = spawnSync('git', ['-C', repo, ...a], { encoding: 'utf8' });
  if (r.status !== 0) throw new Error(`git ${a.join(' ')}: ${(r.stderr || r.stdout).trim()}`);
  return r.stdout.trim();
}
function buildCommit(label) {
  const b = spawnSync('python', ['-I', join(repo, 'tools/browser_fetch/skvfs_build.py'), '--repo', repo, '--stage', stage, '--state', stateFile],
    { encoding: 'utf8', env: { ...process.env, PYTHONIOENCODING: 'utf-8' } });
  if (b.status !== 0) { log('build failed:', b.stderr.trim()); return false; }
  log('build:', b.stdout.trim().split('\n').slice(-1)[0]);
  try {
    if (git('rev-parse', '--abbrev-ref', 'HEAD') !== BRANCH) throw new Error('worktree is not on ' + BRANCH);
    git('add', '--', 'incoming/SKVFS');
    const diff = spawnSync('git', ['-C', repo, 'diff', '--cached', '--quiet']);
    if (diff.status === 0) { log('nothing to commit'); return true; }
    const n = Object.values(state.items).filter(i => i.status === 'pdf' || i.status === 'web').length;
    const msgFile = join(root, 'skvfs-commit-msg.txt');
    writeFileSync(msgFile, `SKVFS slow fetch: ${n} more register items (${label})\n\nDedicated Chrome, one request at a time, at least 30 s apart (tools/browser_fetch/skvfs_slow.mjs).\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n`);
    git('commit', '-q', '-F', msgFile);
    if (PUSH) {
      try { git('pull', '-q', '--rebase', 'origin', BRANCH); }
      catch (e) { spawnSync('git', ['-C', repo, 'rebase', '--abort']); throw e; }
      git('push', '-q', 'origin', `HEAD:${BRANCH}`);
    }
    log(`committed${PUSH ? ' and pushed' : ''}: ${git('rev-parse', '--short', 'HEAD')}`);
    return true;
  } catch (e) { log('git step failed:', e.message); return false; }
}

// ---------- main ----------
const run = { start: now(), fetched: 0 };
state.runs.push(run); state.stop = null; save();
let sinceCommit = 0;
const onSignal = sig => { stopping = true; log(`received ${sig}; finishing current request`); };
process.on('SIGINT', onSignal); process.on('SIGTERM', onSignal);
try {
  await startChrome();
  await probe();
  const t0 = Date.now();
  for (const row of queue) {
    if (run.fetched >= LIMIT || stopping) break;
    if (Date.now() - t0 > MAX_MIN * 60000) break;
    const item = await fetchItem(row);
    state.items[row.reg] = item; run.fetched++; sinceCommit++; save();
    log(`${row.reg}: ${item.status}${item.pdf ? ' ' + item.pdf.bytes + ' B' : ''}${item.note ? ' (' + item.note + ')' : ''}`);
    if (sinceCommit >= BATCH) { buildCommit(`batch`); sinceCommit = 0; }
  }
  const allDone = queue.every(r => state.items[r.reg]);
  state.stop = { kind: stopping ? 'interrupted' : allDone ? 'done' : 'limit', time: now(), reason: '' };
} catch (e) {
  if (e instanceof Rejection) state.stop = { kind: 'rejected', time: now(), reason: e.message };
  else state.stop = { kind: stopping ? 'interrupted' : 'error', time: now(), reason: e.message };
  log(`STOP ${state.stop.kind}: ${e.message}`);
} finally {
  run.end = now(); run.stop = state.stop; run.blocked = blockedLog.length; save();
  await closeChrome();
  if (blockedLog.length) writeFileSync(join(stage, `blocked-${Date.now()}.json`), JSON.stringify(blockedLog, null, 1));
  if (sinceCommit > 0 || run.fetched > 0) buildCommit(state.stop?.kind || 'end');
  const left = register.filter(r => detailUrl[r.reg] && !state.items[r.reg] && (prevStatus[r.reg] || 'not fetched') === 'not fetched').length;
  log(`run end: fetched ${run.fetched} this run; ${left} mapped items left; stop ${state.stop?.kind} ${state.stop?.reason || ''}`);
  process.exit(state.stop?.kind === 'rejected' ? 2 : 0);
}
