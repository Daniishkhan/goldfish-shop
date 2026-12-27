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
  const chrome = spawn(CHROME, ['--headless=new', '--remote-debugging-port=0', `--user-data-dir=${profile}`, '--no-first-run', '--no-default-browser-check', '--disable-extensions', '--disable-background-networking', '--disable-component-update', ...extra, 'about:blank'], { stdio: ['ignore', 'ignore', 'pipe'] });
  // However this program ends, Chrome ends with it
  const gone = new Promise(r => chrome.once('exit', r)), stop = () => process.exit(1); process.once('exit', () => chrome.kill()); for (const s of ['SIGINT', 'SIGTERM']) process.once(s, stop);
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
  // Chrome sometimes wakes Google's updater, which keeps hold of the pipe. So close our end, or we'd wait for it
  const close = async () => { send('Browser.close').catch(() => {}); await gone; ws.close(); chrome.stderr.destroy(); for (const s of ['SIGINT', 'SIGTERM']) process.off(s, stop); fs.rmSync(profile, { recursive: true, force: true, maxRetries: 5, retryDelay: 200 }); };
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

// The parts that aren't programs: every slider from end to end, every line that the review talks about, every option
const PLAYED = `(() => {
  const results = [], add = (name, ok, printed = '') => results.push({ name, ok, end: 'ok', printed });
  for (const el of $$('.play')) {
    const odd = () => /NaN|undefined|Infinity/.test(el.textContent + ($('svg', el)?.outerHTML || '')), seen = [];
    const go = () => { el.dispatchEvent(new Event('input', { bubbles: true })); if (odd()) seen.push($$('[data-k]', el).map(i => i.dataset.k + '=' + (i.type == 'checkbox' ? i.checked : i.value)).join(' ')); };
    const all = $$('[data-k]', el), start = all.map(i => i.type == 'checkbox' ? i.checked : i.value);
    for (const flip of [false, true]) { for (const i of all) if (i.type == 'checkbox') i.checked = flip; for (const i of all) if (i.type == 'range') for (const v of [i.min, i.max, i.defaultValue]) { i.value = v; go(); } go(); }
    all.forEach((i, k) => i.type == 'checkbox' ? i.checked = start[k] : i.value = start[k]); go();
    add('the ' + el.dataset.play + ' to play with', !seen.length, seen.join('; '));
  }
  for (const el of $$('.review')) {
    const must = $$('.findings li.must', el), click = n => $('.ln[data-l="' + n + '"]', el).click();
    for (const f of must) click(f.dataset.from); $('.findings', el).open = true; $('.findings', el).dispatchEvent(new Event('toggle'));
    add('the review', $('.marked', el).textContent.startsWith('You found ' + must.length + ' of the ' + must.length) && $$('.got.must', el).length == must.length, $('.marked', el).textContent);
    for (const f of must) click(f.dataset.from); $('.findings', el).open = false;
    add('the review, with the marks taken away', !$$('[aria-selected=true]', el).length && store.get('marks.' + el.dataset.review, null) == null);
  }
  for (const [k, item] of $$('.pick li').entries()) { const all = $$('.options button', item); all[+item.dataset.mine].click(); const a = $('.mine', $('.why', item)).textContent; all[(+item.dataset.mine + 1) % all.length].click(); const b = $('.mine', $('.why', item)).textContent; add('pick ' + (k + 1), /the same/.test(a) && /something else/.test(b) && $('.why', item).open, a + ' / ' + b); }
  return results;
})()`;

const LANES = Math.max(3, Math.floor(os.availableParallelism() / 2)); // pages at a time. More than this isn't any faster
export async function browser(dir, written) {
  const pages = written.filter(c => Object.keys(c.programs).length).sort((a, b) => Object.keys(b.programs).length - Object.keys(a.programs).length); if (!pages.length) { console.log('ok   no programs in the pages yet, so there’s nothing to press'); return true; }
  const chrome = await openChrome(), queue = [...pages], took = []; let good = 0, bad = 0;
  const one = async () => {
    const tab = await chrome.tab(); let c;
    while (c = queue.shift()) {
      const from = Date.now(); await tab.open(pathToFileURL(path.join(dir, urlOf(c))).href);
      for (const r of [...await tab.run(PLAYED), ...await tab.run(PRESS)]) if (r.ok) good++; else { bad++; console.error(`  chapter ${c.n}, ${r.name}: it ended with "${r.end}" and printed\n${r.printed.split('\n').map(l => '      ' + l).join('\n')}`); }
      for (const e of tab.errors.splice(0)) { bad++; console.error(`  chapter ${c.n}, in the console: ${e}`); }
      took.push([Math.round((Date.now() - from) / 1000), c.n]);
    }
  };
  try { await Promise.all(Array.from({ length: Math.min(LANES, pages.length) }, one)); } finally { await chrome.close(); }
  console.log(`${bad ? 'not yet' : 'ok  '} ${good} programs and other parts tried in Chrome, from the folder, the way a reader would${bad ? `, and ${bad} went wrong` : ''}`);
  if (took.length > 3) console.log(`     the slowest: ${took.sort((a, b) => b[0] - a[0]).slice(0, 5).map(([s, n]) => `chapter ${n}, ${s}s`).join('; ')}`);
  return !bad;
}
