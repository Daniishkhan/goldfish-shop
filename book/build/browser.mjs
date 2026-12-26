// Opens the finished pages in Chrome, without a window and straight from the folder, and presses every Run button.
// It uses the Chrome that's already on this computer, with an empty profile of its own.
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { spawn } from 'node:child_process';
import { pathToFileURL } from 'node:url';
import { urlOf } from './pages.mjs';

const CHROME = process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';

export async function openChrome(extra = []) {
  if (!fs.existsSync(CHROME)) throw Error(`There's no Chrome at ${CHROME}. Set CHROME to where it is.`);
  const profile = fs.mkdtempSync(path.join(os.tmpdir(), 'goldfish-chrome-'));
  const chrome = spawn(CHROME, ['--headless=new', '--remote-debugging-port=0', `--user-data-dir=${profile}`, '--no-first-run', '--no-default-browser-check', '--disable-extensions', ...extra, 'about:blank'], { stdio: ['ignore', 'ignore', 'pipe'] });
  const address = await new Promise((yes, no) => { let s = ''; chrome.stderr.on('data', d => { s += d; const m = s.match(/ws:\/\/\S+/); if (m) yes(m[0]); }); chrome.on('exit', () => no(Error('Chrome stopped:\n' + s))); setTimeout(() => no(Error('Chrome didn’t start in 30 seconds')), 30000).unref(); });
  const ws = new WebSocket(address); await new Promise((yes, no) => { ws.onopen = yes; ws.onerror = no; });
  let id = 0; const waiting = new Map(), hears = new Set();
  ws.onmessage = ({ data }) => { const m = JSON.parse(data), w = waiting.get(m.id); if (w) { waiting.delete(m.id); m.error ? w.no(Error(m.error.message)) : w.yes(m.result); } else for (const h of hears) h(m); };
  const send = (method, params = {}, sessionId) => new Promise((yes, no) => { waiting.set(++id, { yes, no }); ws.send(JSON.stringify({ id, method, params, sessionId })); });
  async function tab() {
    const { targetId } = await send('Target.createTarget', { url: 'about:blank' }), { sessionId } = await send('Target.attachToTarget', { targetId, flatten: true });
    const errors = [], call = (m, p) => send(m, p, sessionId); let loaded = () => {};
    hears.add(m => { if (m.sessionId != sessionId) return; if (m.method == 'Page.loadEventFired') loaded(); if (m.method == 'Runtime.exceptionThrown') errors.push(m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text); if (m.method == 'Log.entryAdded' && m.params.entry.level == 'error') errors.push(`${m.params.entry.text} ${m.params.entry.url || ''}`); });
    for (const d of ['Page', 'Runtime', 'Log']) await call(d + '.enable');
    const run = async js => { const r = await call('Runtime.evaluate', { expression: js, awaitPromise: true, returnByValue: true, userGesture: true }); if (r.exceptionDetails) throw Error(r.exceptionDetails.exception?.description || r.exceptionDetails.text); return r.result.value; };
    return { call, run, errors, open: async url => { const done = new Promise(r => loaded = r); await call('Page.navigate', { url }); await done; }, close: () => send('Target.closeTarget', { targetId }) };
  }
  const close = async () => { const gone = new Promise(r => chrome.on('exit', r)); await send('Browser.close').catch(() => {}); await gone; ws.close(); fs.rmSync(profile, { recursive: true, force: true, maxRetries: 5, retryDelay: 200 }); };
  return { tab, close };
}

// This part runs inside the page
const PRESS = `(async () => {
  const results = [], press = box => new Promise(done => { const w = new MutationObserver(() => { if (box.dataset.state != 'running') { w.disconnect(); done(); } }); $('.run', box).click(); w.observe(box, { attributes: true, attributeFilter: ['data-state'] }); });
  const type = (box, text) => { const t = $('.ed textarea', box); t.value = text; t.dispatchEvent(new Event('input')); };
  for (const box of $$('.code[data-x]')) {
    const ex = box.closest('.ex'), says = $('.out pre', box)?.textContent, name = ex ? 'exercise ' + ex.dataset.e : 'program ' + box.dataset.x.slice(1);
    await press(box); let printed = JSON.parse(box.dataset.printed), end = box.dataset.state;
    if (!ex) { results.push({ name, ok: printed.trimEnd() == says.trimEnd() && end == (DATA.programs[box.dataset.x].fails ? 'error' : 'ok'), end, printed }); continue; }
    results.push({ name: name + ', unsolved', ok: box.dataset.pass == 'false' && end == 'exit' && /^not yet/m.test(printed), end, printed });
    const all = $('.ed textarea', box).value, top = $('[data-answer=' + box.dataset.x + '] pre', ex).textContent;
    type(box, top + '\\n\\n\\n' + all.slice(all.indexOf(DATA.line))); await press(box); printed = JSON.parse(box.dataset.printed);
    results.push({ name: name + ', answer', ok: box.dataset.pass == 'true' && $('.did input', ex).checked, end: box.dataset.state, printed });
  }
  return results;
})()`;

export async function browser(dir, written) {
  const pages = written.filter(c => Object.keys(c.programs).length); if (!pages.length) { console.log('ok   no programs in the pages yet, so there’s nothing to press'); return true; }
  const chrome = await openChrome(), queue = [...pages]; let good = 0, bad = 0;
  const one = async () => {
    const tab = await chrome.tab(); let c;
    while (c = queue.shift()) {
      await tab.open(pathToFileURL(path.join(dir, urlOf(c))).href);
      for (const r of await tab.run(PRESS)) if (r.ok) good++; else { bad++; console.error(`  chapter ${c.n}, ${r.name}: it ended with "${r.end}" and printed\n${r.printed.split('\n').map(l => '      ' + l).join('\n')}`); }
      for (const e of tab.errors.splice(0)) { bad++; console.error(`  chapter ${c.n}, in the console: ${e}`); }
    }
  };
  try { await Promise.all(Array.from({ length: Math.min(3, pages.length) }, one)); } finally { await chrome.close(); }
  console.log(`${bad ? 'not yet' : 'ok  '} ${good} programs run in Chrome, from the folder, the way a reader would${bad ? `, and ${bad} went wrong` : ''}`);
  return !bad;
}
