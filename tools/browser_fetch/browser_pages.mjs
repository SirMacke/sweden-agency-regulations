// Inspect public agency pages in an isolated Chrome instance. No sign-ins,
// challenge solving, stealth options, or attachment to another browser.
// Usage: node browser_pages.mjs jobs.json result.json staging-directory
// Each job has url; optionally downloadLinks (exact hrefs and local names).
import { spawn } from 'node:child_process';
import { mkdirSync, readFileSync, writeFileSync, existsSync, copyFileSync } from 'node:fs';
import { join, resolve, basename } from 'node:path';
import { createServer } from 'node:net';
import { once } from 'node:events';

const [jobsPath, resultPath, stagingRaw] = process.argv.slice(2);
if (!jobsPath || !resultPath || !stagingRaw) throw new Error('jobs.json result.json staging-directory required');
const jobs = JSON.parse(readFileSync(jobsPath, 'utf8').replace(/^\uFEFF/, ''));
const staging = resolve(stagingRaw);
mkdirSync(staging, { recursive: true });
const profile = join(process.env.LOCALAPPDATA, 'agency-fetch-chrome');
const chrome = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const sleep = ms => new Promise(resolve => setTimeout(resolve, ms));
const probe = createServer();
probe.listen(0, '127.0.0.1');
await once(probe, 'listening');
const port = probe.address().port;
await new Promise(resolve => probe.close(resolve));
const child = spawn(chrome, [`--user-data-dir=${profile}`, `--remote-debugging-port=${port}`,
  '--remote-debugging-address=127.0.0.1', '--no-first-run', '--no-default-browser-check', 'about:blank'],
  { windowsHide: true, stdio: 'ignore' });
let ws, send, sessionId;
const results = [];
const last = new Map();
const downloads = new Map();
const challenge = /request rejected|access denied|verify (that )?you are human|captcha|checking your browser|bot (check|detection|protection)|attention required|security check|är du en robot/i;
const blocked = new Set();

async function pace(url) {
  const host = new URL(url).host;
  await sleep(Math.max(0, 1500 - (Date.now() - (last.get(host) || 0))));
  last.set(host, Date.now());
}

try {
  let version;
  for (let i = 0; i < 60; i++) {
    if (child.exitCode !== null) throw new Error('Dedicated Chrome exited; not attaching to an existing profile');
    try { version = await (await fetch(`http://127.0.0.1:${port}/json/version`)).json(); break; }
    catch { await sleep(500); }
  }
  if (!version) throw new Error('Dedicated Chrome DevTools endpoint not available');
  ws = new WebSocket(version.webSocketDebuggerUrl);
  await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });
  let next = 1;
  const pending = new Map();
  ws.onmessage = event => {
    const m = JSON.parse(event.data);
    if (m.id && pending.has(m.id)) {
      const { res, rej, timer } = pending.get(m.id);
      pending.delete(m.id); clearTimeout(timer);
      m.error ? rej(new Error(m.error.message)) : res(m.result);
    }
    if (m.method === 'Browser.downloadWillBegin') downloads.set(m.params.guid, { ...m.params, state: 'inProgress' });
    if (m.method === 'Browser.downloadProgress' && downloads.has(m.params.guid))
      Object.assign(downloads.get(m.params.guid), m.params);
  };
  send = (method, params = {}, sid) => new Promise((res, rej) => {
    const id = next++;
    const timer = setTimeout(() => { pending.delete(id); rej(new Error(`Timeout: ${method}`)); }, 30000);
    pending.set(id, { res, rej, timer });
    ws.send(JSON.stringify({ id, method, params, ...(sid ? { sessionId: sid } : {}) }));
  });
  const { targetId } = await send('Target.createTarget', { url: 'about:blank' });
  ({ sessionId } = await send('Target.attachToTarget', { targetId, flatten: true }));
  await send('Page.enable', {}, sessionId);
  await send('Browser.setDownloadBehavior', { behavior: 'allowAndName', downloadPath: staging, eventsEnabled: true });
  const evaluate = async expression => {
    const r = await send('Runtime.evaluate', { expression, returnByValue: true, awaitPromise: true }, sessionId);
    if (r.exceptionDetails) throw new Error('Page evaluation failed');
    return r.result.value;
  };
  for (const job of jobs) {
    const host = new URL(job.url).host;
    const record = { url: job.url, downloads: [] };
    results.push(record);
    try {
      if (blocked.has(host)) throw new Error('Previous browser request on this host was blocked');
      await pace(job.url);
      const nav = await send('Page.navigate', { url: job.url }, sessionId);
      if (nav.errorText) throw new Error(nav.errorText);
      let page;
      for (let i = 0; i < 30; i++) {
        await sleep(500);
        try {
          page = await evaluate(`({url:location.href,title:document.title,ready:document.readyState,text:document.body?.innerText || '',main:document.querySelector('main')?.innerText || '',links:[...document.querySelectorAll('a[href]')].map(a=>({text:a.innerText,href:a.href,context:a.closest('li,tr')?.innerText || ''}))})`);
          if (page.ready === 'complete' && page.url !== 'about:blank' && (page.title || page.text)) break;
        } catch { /* page is navigating */ }
      }
      if (!page || !(page.title || page.text)) throw new Error('Page not loaded or empty');
      Object.assign(record, page);
      if (challenge.test(page.title + '\n' + page.text.slice(0, 4000))) {
        blocked.add(host); throw new Error('Browser page shows possible bot challenge or access denial; stopping host');
      }
      for (const link of job.downloadLinks || []) {
        if (new URL(link.href).origin !== new URL(page.url).origin)
          throw new Error('Download link is not same-origin; inspect its host separately');
        if (!page.links.some(a => a.href === link.href)) throw new Error('PDF URL not in ordinary page links');
        const name = basename(link.name);
        if (name !== link.name || !name.endsWith('.pdf')) throw new Error('Invalid filename');
        const output = join(staging, name);
        if (existsSync(output)) throw new Error(`Refusing to overwrite ${name}`);
        await pace(link.href);
        downloads.clear();
        await evaluate(`(()=>{const a=[...document.querySelectorAll('a[href]')].find(a=>a.href===${JSON.stringify(link.href)});if(!a)throw Error('missing link');a.download=${JSON.stringify(name)};a.click()})()`);
        let done;
        for (let i = 0; i < 60; i++) {
          await sleep(500);
          done = [...downloads.values()].find(d => d.state === 'completed' || d.state === 'canceled');
          if (done) break;
        }
        if (!done || done.state !== 'completed') { blocked.add(host); throw new Error('Chrome download did not complete; stopping host'); }
        const src = done.filePath || join(staging, done.guid);
        if (!readFileSync(src).subarray(0, 5).equals(Buffer.from('%PDF-'))) {
          blocked.add(host); throw new Error('Downloaded file is not a PDF; stopping host');
        }
        copyFileSync(src, output);
        record.downloads.push({ href: link.href, local: output });
      }
    } catch (error) { record.error = error.message; }
    writeFileSync(resultPath, JSON.stringify(results, null, 2));
    console.error(`${job.url}: ${record.error || `${record.links?.length || 0} links, ${record.downloads.length} downloads`}`);
  }
} finally {
  // Close only the Chrome instance launched above. The endpoint was created
  // on a free loopback port and never attaches to an existing Chrome.
  if (send && ws?.readyState === WebSocket.OPEN) {
    try { await Promise.race([send('Browser.close'), sleep(1500)]); } catch { /* closing */ }
    ws.close();
  }
  if (child.exitCode === null) {
    await Promise.race([once(child, 'exit'), sleep(2000)]);
    if (child.exitCode === null) child.kill();
  }
}
