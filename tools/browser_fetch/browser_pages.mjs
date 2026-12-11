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
let documentResponses = [];
// A footer link to "Friendly Captcha" is not itself a challenge. Stop on
// challenge instructions, interstitial titles, or explicit denial instead.
const challenge = /request rejected|access denied|verify (that )?you are human|solve (the )?captcha|enter (the )?captcha|captcha challenge|what code is in the image|checking your browser|bot (check|detection|protection)|attention required|security check|är du en robot/i;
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
    if (m.method === 'Network.responseReceived' && m.params.type === 'Document') {
      const {url,status,mimeType} = m.params.response;
      documentResponses.push({url,status,mimeType});
    }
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
  await send('Network.enable', {}, sessionId);
  await send('Browser.setDownloadBehavior', { behavior: 'allowAndName', downloadPath: staging, eventsEnabled: true });
  const evaluate = async expression => {
    const r = await send('Runtime.evaluate', { expression, returnByValue: true, awaitPromise: true }, sessionId);
    if (r.exceptionDetails) throw new Error('Page evaluation failed');
    return r.result.value;
  };
  const capture = () => evaluate(`({url:location.href,title:document.title,ready:document.readyState,text:document.body?.innerText || '',main:document.querySelector('main')?.innerText || '',links:[...document.querySelectorAll('a[href]')].map(a=>({text:a.innerText,href:a.href,parent:a.parentElement?.innerText || '',context:a.closest('li,tr')?.innerText || ''})),inputs:[...document.querySelectorAll('input[type=text],input[type=search],input[type=checkbox]')].map(e=>({id:e.id,name:e.name,type:e.type,placeholder:e.placeholder,aria:e.getAttribute('aria-label'),labels:[...(e.labels||[])].map(l=>l.innerText),checked:e.checked})),buttons:[...document.querySelectorAll('button')].map(e=>({id:e.id,text:e.innerText.trim(),aria:e.getAttribute('aria-label')}))})`);
  for (const job of jobs) {
    const host = new URL(job.url).host;
    const record = { url: job.url, downloads: [] };
    if (job.reg) record.reg = job.reg;
    results.push(record);
    documentResponses = [];
    try {
      if (blocked.has(host)) throw new Error('Previous browser request on this host was blocked');
      const publicPdf = job.publicPdf === true && /^https:\/\//.test(job.url);
      if (job.viewerDownload && !publicPdf && !/^https:\/\/jvdoc\.sharepoint\.com\/:b:\/s\/sjvfs\/[A-Za-z0-9_-]+\?download=1$/.test(job.url))
        throw new Error('Unrecognised public PDF viewer URL');
      await pace(job.url);
      downloads.clear();
      const nav = await send('Page.navigate', { url: job.url }, sessionId);
      if (job.viewerDownload && nav.isDownload) {
        const name=basename(job.viewerDownload);
        if(name!==job.viewerDownload||!name.endsWith('.pdf')||existsSync(join(staging,name)))throw new Error('Invalid or existing navigation download filename');
        let done;
        for(let i=0;i<60;i++){await sleep(500);done=[...downloads.values()].find(d=>d.state==='completed'||d.state==='canceled');if(done)break;}
        if(!done||done.state!=='completed'){blocked.add(host);throw new Error('Navigation download did not complete; stopping host');}
        const src=done.filePath||join(staging,done.guid);
        if(!readFileSync(src).subarray(0,5).equals(Buffer.from('%PDF-'))){blocked.add(host);throw new Error('Navigation download was not PDF; stopping host');}
        copyFileSync(src,join(staging,name));
        record.downloads.push({href:job.url,local:join(staging,name)});
        record.documentResponses=documentResponses;
        writeFileSync(resultPath,JSON.stringify(results,null,2));
        continue;
      }
      if (nav.errorText) throw new Error(nav.errorText);
      if (job.viewerDownload) {
        await sleep(2500);
        record.frames = await send('Page.getFrameTree', {}, sessionId);
        record.targets = await send('Target.getTargets');
        if (job.viewerDownload) {
          // The public SharePoint link visibly opens Chrome's built-in PDF
          // reader rather than starting a file download. Use the reader's
          // ordinary Download button, never its private network APIs.
          if (!publicPdf && !/^https:\/\/jvdoc\.sharepoint\.com\/:b:\/s\/sjvfs\/[A-Za-z0-9_-]+\?download=1$/.test(job.url)) throw new Error('Unrecognised public PDF URL');
          if (record.frames.frameTree.frame.mimeType !== 'application/pdf') {
            const observed = await capture().catch(()=>null);
            if (observed) Object.assign(record,observed);
            if (documentResponses.some(r=>r.status===404) && !challenge.test(observed?.title+'\n'+observed?.text)) throw new Error('Public PDF link returned 404');
            if (documentResponses.some(r=>[403,429].includes(r.status)) || challenge.test(observed?.title+'\n'+observed?.text)) {
              blocked.add(host); throw new Error('Public PDF link returned access denial or challenge; stopping host');
            }
            if (!publicPdf) blocked.add(host);
            throw new Error('Public PDF link did not open a PDF viewer');
          }
          const frame = record.targets.targetInfos.find(t=>t.type==='iframe' && t.parentId===targetId && t.url==='chrome-extension://mhjfbmdgcfjbbpaeojofohoefgiehjai/index.html');
          if (!frame) throw new Error('Chrome PDF viewer frame not found');
          const {sessionId: viewer} = await send('Target.attachToTarget', {targetId:frame.targetId,flatten:true});
          const name = basename(job.viewerDownload);
          if (name !== job.viewerDownload || !name.endsWith('.pdf')) throw new Error('Invalid PDF viewer filename');
          const output = join(staging, name);
          if (existsSync(output)) throw new Error(`Refusing to overwrite ${name}`);
          const traversal = `(()=>{const all=[];const visit=r=>{for(const e of r.querySelectorAll('*')){all.push(e);if(e.shadowRoot)visit(e.shadowRoot)}};visit(document);return all;})()`;
          const controls = await send('Runtime.evaluate', {expression:`${traversal}.filter(e=>e.id==='download'||/^(Download|Save|Ladda ned|Hämta)( PDF)?$/i.test(e.getAttribute('aria-label')||e.title||'')).map(e=>({tag:e.tagName,id:e.id,aria:e.getAttribute('aria-label'),title:e.title,visible:!!e.getClientRects().length}))`,returnByValue:true}, viewer);
          record.viewerControls = controls.result.value;
          await pace(job.url);
          downloads.clear();
          const clicked = await send('Runtime.evaluate', {expression:`(()=>{const a=${traversal}.filter(e=>e.tagName==='CR-ICON-BUTTON'&&e.id==='save'&&e.getAttribute('aria-label')==='Download'&&e.getClientRects().length);if(a.length!==1)return false;a[0].click();return true})()`,returnByValue:true}, viewer);
          if (!clicked.result.value) throw new Error('Visible PDF viewer Download button not uniquely located');
          let done;
          for (let i=0;i<60;i++) {
            await sleep(500);
            done = [...downloads.values()].find(d=>d.state==='completed'||d.state==='canceled');
            if(done)break;
          }
          if (!done || done.state!=='completed') {blocked.add(host);throw new Error('PDF viewer download did not complete; stopping host');}
          const src=done.filePath||join(staging,done.guid);
          if (!readFileSync(src).subarray(0,5).equals(Buffer.from('%PDF-'))) {blocked.add(host);throw new Error('Viewer download was not a PDF; stopping host');}
          copyFileSync(src,output);
          record.downloads.push({href:job.url,local:output});
          record.documentResponses = documentResponses;
          writeFileSync(resultPath,JSON.stringify(results,null,2));
          console.error(`${job.url}: PDF viewer download successful`);
          continue;
        }
      }
      let page;
      for (let i = 0; i < 30; i++) {
        await sleep(500);
        try {
          page = await capture();
          if (page.ready === 'complete' && page.url !== 'about:blank' && (page.title || page.text)) break;
        } catch { /* page is navigating */ }
      }
      if (!page || !(page.title || page.text)) throw new Error('Page not loaded or empty');
      Object.assign(record, page);
      if (documentResponses.some(r=>[403,429].includes(r.status)) || challenge.test(page.title + '\n' + page.text.slice(0, 4000))) {
        blocked.add(host); throw new Error('Browser page shows possible bot challenge or access denial; stopping host');
      }
      if (page.buttons.some(b=>b.text==='Godkänn nödvändiga kakor')) {
        await evaluate(`(()=>{const b=[...document.querySelectorAll('button')].find(b=>b.innerText.trim()==='Godkänn nödvändiga kakor');if(b)b.click()})()`);
        await sleep(500);
        page = await capture();
        Object.assign(record,page);
      }
      if (job.openFolders) {
        if (!['www.lansstyrelsen.se','www.tidaholm.se'].includes(new URL(page.url).hostname)) throw new Error('Unexpected folder-list host');
        record.folders = [];
        for (const name of job.openFolders) {
          await pace(job.url);
          const label = name + ', öppna mapp';
          const clicked = await evaluate(`(()=>{const buttons=[...document.querySelectorAll('button')].filter(b=>b.getAttribute('aria-label')===${JSON.stringify(label)});if(buttons.length!==1)return false;buttons[0].click();return true})()`);
          if (!clicked) throw new Error(`Folder control not found: ${name}`);
          await sleep(1700);
          page = await capture();
          record.folders.push({name,main:page.main,links:page.links});
          Object.assign(record,page);
          if (challenge.test(page.title+'\n'+page.text.slice(0,4000))) { blocked.add(host); throw new Error('Folder returned possible challenge; stopping host'); }
        }
      }
      if (job.inspectLabels) {
        if (!['www.gavle.se','docweb.evolution.lidingo.se'].includes(new URL(page.url).hostname)) throw new Error('Unexpected public document widget');
        record.labelControls=await evaluate(`(()=>{const labels=${JSON.stringify(job.inspectLabels)};return [...document.querySelectorAll('body *')].filter(e=>e.getClientRects().length&&labels.includes(e.innerText?.replace(/\\s+/g,' ').trim())&&!Array.from(e.children).some(c=>labels.includes(c.innerText?.replace(/\\s+/g,' ').trim()))).map(e=>({tag:e.tagName,outer:e.outerHTML.slice(0,1200),parent:e.parentElement?.outerHTML.slice(0,1600)}))})()`);
      }
      if (job.skovdeMarketSearch) {
        if(new URL(page.url).hostname!=='www.skovde.se')throw new Error('Unexpected registry host');
        await pace(job.url);
        const found=await evaluate(`(()=>{const a=[...document.querySelectorAll('input[placeholder="Sök dokument"]')].filter(e=>e.getClientRects().length);if(a.length!==1)return false;const e=a[0];e.focus();Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(e,'torghandel');e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}));return true})()`);
        if(!found)throw new Error('Visible document search not unique');
        await sleep(1800);page=await capture();Object.assign(record,page);
      }
      if (job.clickLabels) {
        const widgetHost=new URL(page.url).hostname;
        if (!['www.gavle.se','docweb.evolution.lidingo.se','storfors.se'].includes(widgetHost)) throw new Error('Unexpected public document widget');
        const selector=widgetHost==='www.gavle.se'?'p.document-name':widgetHost==='storfors.se'?'button':'td[aria-label="Ladda ner fil eller gå till nästa mapp"]';
        for(const file of job.clickLabels) {
          const name=basename(file.name);
          if(name!==file.name||!name.endsWith('.pdf')||existsSync(join(staging,name)))throw new Error('Invalid/existing widget file name');
          await pace(job.url); downloads.clear();
          const before=new Set((await send('Target.getTargets')).targetInfos.map(t=>t.targetId));
          const clicked=await evaluate(`(()=>{const a=[...document.querySelectorAll(${JSON.stringify(selector)})].filter(e=>e.getClientRects().length&&e.innerText.trim()===${JSON.stringify(file.label)});if(a.length!==1)return false;a[0].click();return true})()`);
          if(!clicked){(record.downloadFailures||=[]).push({name,error:'Visible document label not unique'});continue;}
          let done, opened;
          for(let i=0;i<35;i++){
            await sleep(500);done=[...downloads.values()].find(d=>d.state==='completed'||d.state==='canceled');if(done)break;
            opened=(await send('Target.getTargets')).targetInfos.find(t=>t.type==='page'&&!before.has(t.targetId)&&t.url!=='about:blank');if(opened)break;
          }
          if(opened&&!done){
            (record.openedDocuments||=[]).push({name,label:file.label,url:opened.url});
            await send('Target.closeTarget',{targetId:opened.targetId});
            break;
          }
          const after=await capture();
          if(widgetHost==='storfors.se')Object.assign(record,after);
          if(challenge.test(after.title+'\n'+after.text.slice(0,4000))||documentResponses.some(r=>[403,429].includes(r.status))){blocked.add(host);throw new Error('Document widget returned interactive challenge or access denial; stopping host');}
          if(!done||done.state!=='completed'){(record.downloadFailures||=[]).push({name,error:'Widget did not complete a file download'});break;}
          const src=done.filePath||join(staging,done.guid);
          if(!readFileSync(src).subarray(0,5).equals(Buffer.from('%PDF-'))){blocked.add(host);throw new Error('Widget file was not PDF; stopping host');}
          copyFileSync(src,join(staging,name));record.downloads.push({href:done.url,local:join(staging,name),label:file.label});
        }
      }
      if (job.search) {
        // Only the observed public SKOLFS search control, never account/login forms.
        if (!new URL(page.url).hostname.endsWith('skolverket.se') || !/^\d{4}:\d+$/.test(job.search))
          throw new Error('Unrecognised public search job');
        record.search = job.search;
        await pace(job.url);
        const search = await evaluate(`(()=>{const inputs=[...document.querySelectorAll('input[id^="digi-form-input-search-"]')];const buttons=[...document.querySelectorAll('button[id^="digi-button-"]')].filter(b=>b.innerText.trim()==='Sök');if(inputs.length!==1||buttons.length!==1)return 'not unique';const input=inputs[0];input.focus();Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(input,${JSON.stringify(job.search)});input.dispatchEvent(new Event('input',{bubbles:true}));input.dispatchEvent(new Event('change',{bubbles:true}));buttons[0].click();return 'search submitted'})()`);
        if (search !== 'search submitted') throw new Error('Observed public search controls not found');
        const before = page.main;
        for (let i = 0; i < 20; i++) {
          await sleep(500);
          page = await capture();
          if (page.main !== before && page.main.includes(job.search) && page.links.some(a=>a.text.includes(job.search))) break;
        }
        Object.assign(record, page);
        if (challenge.test(page.title+'\n'+page.text.slice(0,4000))) { blocked.add(host); throw new Error('Search returned possible challenge; stopping host'); }
        if (job.filterCurrent) {
          record.unfiltered = { main: page.main, links: page.links };
          await pace(job.url);
          const clicked = await evaluate(`(()=>{const checks=[...document.querySelectorAll('input[type=checkbox]')].filter(e=>[...(e.labels||[])].some(l=>l.innerText.trim()==='Gällande'));if(checks.length!==1)return false;if(!checks[0].checked)checks[0].click();return true})()`);
          if (!clicked) throw new Error('Gällande filter not found');
          await sleep(1800);
          page = await capture();
          Object.assign(record, page);
          if (!page.inputs.some(e=>e.checked && e.labels.includes('Gällande'))) throw new Error('Gällande filter not applied');
          if (challenge.test(page.title+'\n'+page.text.slice(0,4000))) { blocked.add(host); throw new Error('Filter returned possible challenge; stopping host'); }
        }
        if (job.nextPage) {
          record.firstPage = { main: page.main, links: page.links };
          await pace(job.url);
          const clicked = await evaluate(`(()=>{const buttons=[...document.querySelectorAll('button')].filter(b=>b.innerText.trim()==='Nästa'&&!b.disabled);if(buttons.length!==1)return false;buttons[0].click();return true})()`);
          if (!clicked) throw new Error('Next search results page control not found');
          await sleep(1800);
          page=await capture();
          Object.assign(record,page);
          if (challenge.test(page.title+'\n'+page.text.slice(0,4000))) { blocked.add(host); throw new Error('Next page returned possible challenge; stopping host'); }
        }
      }
      if (job.sjvfsPages) {
        if (new URL(page.url).hostname !== 'jordbruksverket.se' || new URL(page.url).pathname !== '/om-jordbruksverket/forfattningar')
          throw new Error('Unrecognised SJVFS public search page');
        record.pages = [{number:1, main:page.main, links:page.links}];
        for (let number = 2; number <= job.sjvfsPages; number++) {
          await pace(job.url);
          const first = page.links.find(a=>a.href.includes('jvdoc.sharepoint.com')&&a.href.includes('download=1'))?.href;
          const clicked = await evaluate(`(()=>{const links=[...document.querySelectorAll('a[href]')].filter(a=>a.innerText.trim()==='Nästa');if(!links.length)return false;links[0].click();return true})()`);
          if (!clicked) throw new Error('SJVFS pagination control unavailable');
          for (let i=0;i<30;i++) {
            await sleep(500);
            page=await capture();
            const nextFirst=page.links.find(a=>a.href.includes('jvdoc.sharepoint.com')&&a.href.includes('download=1'))?.href;
            if(nextFirst && nextFirst!==first) break;
          }
          if (challenge.test(page.title+'\n'+page.text.slice(0,4000))) { blocked.add(host); throw new Error('SJVFS pagination returned possible challenge'); }
          if (page.links.find(a=>a.href.includes('jvdoc.sharepoint.com')&&a.href.includes('download=1'))?.href===first) throw new Error('SJVFS page did not advance');
          record.pages.push({number, main:page.main, links:page.links});
        }
        Object.assign(record,page);
      }
      if (job.sjvfsQuery) {
        if (new URL(page.url).hostname!=='jordbruksverket.se' || new URL(page.url).pathname!=='/om-jordbruksverket/forfattningar' || !/^\d{4}:\d+$/.test(job.sjvfsQuery))
          throw new Error('Unrecognised SJVFS public search query');
        await pace(job.url);
        const before = page.main;
        const input = await evaluate(`(()=>{const inputs=[...document.querySelectorAll('input[type=search][id^="searchBox"]')].filter(e=>e.getClientRects().length);if(inputs.length!==1)return false;const i=inputs[0];i.focus();Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(i,${JSON.stringify(job.sjvfsQuery)});i.dispatchEvent(new Event('input',{bubbles:true}));i.dispatchEvent(new Event('change',{bubbles:true}));return true})()`);
        if(!input)throw new Error('Visible SJVFS search input not unique');
        await send('Input.dispatchKeyEvent',{type:'keyDown',key:'Enter',code:'Enter',windowsVirtualKeyCode:13},sessionId);
        await send('Input.dispatchKeyEvent',{type:'keyUp',key:'Enter',code:'Enter',windowsVirtualKeyCode:13},sessionId);
        for(let i=0;i<30;i++){await sleep(500);page=await capture();if(page.main!==before)break;}
        record.query=job.sjvfsQuery;
        record.currentQuery={main:page.main,links:page.links};
        if(challenge.test(page.title+'\n'+page.text.slice(0,4000))){blocked.add(host);throw new Error('SJVFS search challenge');}
        if(job.includePrevious){
          await pace(job.url);
          const beforeFilter=page.main;
          const clicked=await evaluate(`(()=>{const checks=[...document.querySelectorAll('input[type=checkbox]')].filter(e=>[...(e.labels||[])].some(l=>/^Aktuell\\s*\\(/.test(l.innerText.trim()))&&e.checked);if(checks.length!==1)return false;checks[0].click();return true})()`);
          if(!clicked)throw new Error('Checked Aktuell filter not found');
          for(let i=0;i<30;i++){await sleep(500);page=await capture();if(page.main!==beforeFilter)break;}
          if(challenge.test(page.title+'\n'+page.text.slice(0,4000))){blocked.add(host);throw new Error('SJVFS filter challenge');}
        }
        Object.assign(record,page);
      }
      const linksToDownload = [...(job.downloadLinks || [])];
      if (job.downloadPrinted) {
        if (new URL(page.url).hostname !== 'www4.skatteverket.se' || !/^(RSFS|SKVFS) \d{4}:\d+$/.test(job.reg))
          throw new Error('Unrecognised printed regulation job');
        const normalise = s => {
          const m = s.trim().match(/^(RSFS|SKVFS)\s+(\d{4})[:_]\s*(\d+)(?:\.pdf)?$/i);
          return m ? `${m[1].toUpperCase()} ${m[2]}:${Number(m[3])}` : '';
        };
        const candidates = page.links.filter(a => new URL(a.href).pathname.toLowerCase().endsWith('.pdf'));
        const exact = candidates.filter(a => normalise(a.text) === job.reg || normalise(decodeURIComponent(new URL(a.href).pathname.split('/').pop())) === job.reg);
        const hrefs = [...new Set(exact.map(a => a.href))];
        record.printedCandidates = candidates.map(a => ({text:a.text,href:a.href}));
        if (hrefs.length === 1) linksToDownload.push({href:hrefs[0],name:job.downloadPrinted});
        else record.printedMissing = hrefs.length ? 'ambiguous exact printed PDF links' : 'no exact printed PDF link';
      }
      for (const link of linksToDownload) {
        if (new URL(link.href).origin !== new URL(page.url).origin)
          throw new Error('Download link is not same-origin; inspect its host separately');
        // SKOLFS exposes its printed files through a public, script-backed PDF
        // control rather than an ordinary href. Allow the explicit checklist
        // URL on that origin, using Chrome's normal download action.
        const publicSkolfs = link.knownPublic === true &&
          /^https:\/\/skolfs\.skolverket\.se\/api\/document\/(GRUNDFORFATTNING|ANDRINGSFORFATTNING)\/\d{4}:\d+\/pdf$/.test(link.href);
        if (!publicSkolfs && !page.links.some(a => a.href === link.href)) throw new Error('PDF URL not in ordinary page links');
        const name = basename(link.name);
        if (name !== link.name || !name.endsWith('.pdf')) throw new Error('Invalid filename');
        const output = join(staging, name);
        if (existsSync(output)) throw new Error(`Refusing to overwrite ${name}`);
        await pace(link.href);
        downloads.clear();
        await evaluate(`(()=>{let a=[...document.querySelectorAll('a[href]')].find(a=>a.href===${JSON.stringify(link.href)});if(!a&&${publicSkolfs}){a=document.createElement('a');a.href=${JSON.stringify(link.href)};document.body.append(a)}if(!a)throw Error('missing link');a.download=${JSON.stringify(name)};a.click()})()`);
        let done;
        for (let i = 0; i < 60; i++) {
          await sleep(500);
          done = [...downloads.values()].find(d => d.state === 'completed' || d.state === 'canceled');
          if (done) break;
        }
        if (!done || done.state !== 'completed') { blocked.add(host); throw new Error('Chrome download did not complete; stopping host'); }
        const src = done.filePath || join(staging, done.guid);
        const data = readFileSync(src);
        if (data.length === 0) {
          // Chrome reported a completed zero-byte file, not a challenge page.
          // Record the broken document and do not retry that URL.
          (record.downloadFailures ||= []).push({href:link.href,error:'empty PDF download'});
          continue;
        }
        if (!data.subarray(0, 5).equals(Buffer.from('%PDF-'))) {
          blocked.add(host); throw new Error('Downloaded file is not a PDF; stopping host');
        }
        copyFileSync(src, output);
        record.downloads.push({ href: link.href, local: output });
      }
    } catch (error) { record.error = error.message; }
    record.documentResponses = documentResponses;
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
