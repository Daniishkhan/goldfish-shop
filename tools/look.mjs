// Looks at a chapter the way a reader would. It says what runs off the edge, what the keyboard can't reach
// and what a screen reader can't name, and takes pictures of the page, from top to bottom, for you to look at.
//
//   node tools/look.mjs 39                    everything
//   node tools/look.mjs 39 .pattern .play     pictures of these parts only (they're CSS selectors)
//
// Build first. The pictures go in dist-look/39/, and git ignores them.
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import { openChrome } from '../book/build/browser.mjs';

const root = path.join(import.meta.dirname, '..'), [n, ...parts] = process.argv.slice(2), site = path.join(root, 'dist/chapters');
const file = fs.existsSync(site) && fs.readdirSync(site).find(f => f.startsWith(`${n}-`));
if (!file) { console.error(`There's no chapter ${n} in dist/. Is it written, and have you built the book?`); process.exit(2); }

const MODES = {
  'desktop-light': { width: 1280, theme: 'light', size: 'm' },
  'desktop-dark': { width: 1280, theme: 'dark', size: 'm' },
  'phone-light': { width: 375, theme: 'light', size: 'm' },
  'phone-dark-largest': { width: 375, theme: 'dark', size: 'x' },
};
const STRIP = 3600; // pixels of page in one picture

// These two run inside the page
const OFF_THE_EDGE = `(() => {
  const wide = document.documentElement.clientWidth, off = [], cut = [], main = document.querySelector('main');
  const name = e => (e.tagName + '.' + (e.className.baseVal ?? e.className)).toLowerCase() + ' "' + e.textContent.trim().replace(/\\s+/g, ' ').slice(0, 40) + '"';
  const inside = e => { for (let p = e.parentElement; p && p != main; p = p.parentElement) if (getComputedStyle(p).overflowX != 'visible') return true; return false; };
  for (const e of main.querySelectorAll('*')) {
    const box = e.getBoundingClientRect(); if (box.width && (box.right > wide + 1 || box.right < 0) && !inside(e)) off.push(name(e));
    if (e.matches('pre') && e.scrollWidth > e.clientWidth + 1) cut.push(name(e));
  }
  const nameless = [...main.querySelectorAll('input, select, textarea')].filter(e => !e.labels.length && !e.ariaLabel && !e.getAttribute('aria-labelledby')).map(e => (e.closest('.play, .ex, .code')?.dataset.play || 'a program') + ', ' + (e.dataset.k || e.type));
  return { off, cut, nameless, page: document.documentElement.scrollWidth, wide, tall: document.documentElement.scrollHeight };
})()`;
const HERE = `(() => { const e = document.activeElement, s = getComputedStyle(e), part = ['review', 'pick', 'interview', 'play'].find(p => e.closest('.' + p));
  return { tag: e.tagName, part, seen: (s.outlineStyle != 'none' && parseFloat(s.outlineWidth) > 0) || s.boxShadow != 'none' }; })()`;

const out = path.join(root, 'dist-look', n); fs.rmSync(out, { recursive: true, force: true }); fs.mkdirSync(out, { recursive: true });
const chrome = await openChrome(); let bad = 0;
const say = (ok, what) => { if (!ok) bad++; console.log(`${ok ? 'ok  ' : 'look'} ${what}`); };

async function open(mode, everything) {
  const { width, theme, size } = MODES[mode], tab = await chrome.tab();
  await tab.call('Emulation.setDeviceMetricsOverride', { width, height: 860, deviceScaleFactor: 1, mobile: width < 500 });
  await tab.call('Emulation.setEmulatedMedia', { features: [{ name: 'prefers-color-scheme', value: theme }, { name: 'prefers-reduced-motion', value: 'reduce' }] });
  await tab.open(pathToFileURL(path.join(site, file)).href);
  await tab.run(`document.fonts.ready.then(() => { document.documentElement.dataset.size = '${size}'; if (${everything}) for (const d of document.querySelectorAll('main details')) d.open = true; })`);
  await new Promise(r => setTimeout(r, 400));
  return tab;
}

async function pictures(mode) {
  const tab = await open(mode, true), { width } = MODES[mode], r = await tab.run(OFF_THE_EDGE), desk = width > 500;
  const shoot = async (name, clip) => { const { data } = await tab.call('Page.captureScreenshot', { format: 'jpeg', quality: 78, captureBeyondViewport: true, clip }); fs.writeFileSync(path.join(out, `${mode}-${name}.jpg`), Buffer.from(data, 'base64')); };
  let taken = 0;
  if (parts.length) for (const [i, part] of parts.entries()) {
    const boxes = await tab.run(`[...document.querySelectorAll(${JSON.stringify(part)})].map(e => { const b = e.getBoundingClientRect(); return { x: Math.max(0, b.x - 12), y: b.y + scrollY - 12, width: Math.min(innerWidth, b.width + 24), height: b.height + 24, scale: 1 }; }).filter(b => b.height > 24)`);
    if (!boxes.length) say(false, `${mode}: nothing matches ${part}`);
    for (const [k, box] of boxes.entries()) { await shoot(`${i + 1}-${k + 1}`, box); taken++; }
  } else for (let y = 0; y < r.tall; y += STRIP) { /* Chrome repeats itself far down a tall page, so go there first */ await tab.call('Emulation.setDeviceMetricsOverride', { width, height: STRIP, deviceScaleFactor: 1, mobile: width < 500 }); await tab.run(`scrollTo({ top: ${y}, behavior: 'instant' })`); await new Promise(r => setTimeout(r, 60)); await shoot(String(++taken).padStart(2, '0'), { x: desk ? 190 : 0, y, width: desk ? 900 : width, height: Math.min(STRIP, r.tall - y), scale: desk ? .62 : .75 }); }
  say(!r.off.length && r.page <= r.wide, `${mode}: ${r.off.length ? `off the edge: ${r.off.slice(0, 6).join('; ')}` : 'nothing runs off the edge'}. ${taken} pictures`);
  if (desk && r.cut.length) say(false, `${mode}: code that's too wide for its box: ${r.cut.join('; ')}`);
  if (mode == 'desktop-light' && r.nameless.length) say(false, `a screen reader has no name for: ${r.nameless.join('; ')}`);
  if (tab.errors.length) say(false, `${mode}, in the console: ${tab.errors.join('; ')}`);
  await tab.close();
}

// Tab to each part, work it with the keys alone, and see where you are at every step
async function keyboard() {
  const tab = await open('desktop-light', false), CODES = { Tab: 9, Enter: 13, ' ': 32, ArrowDown: 40, ArrowRight: 39, ArrowLeft: 37 }, wrong = [];
  const press = async (key, times = 1) => { for (let i = 0; i < times; i++) { const p = { key, code: key == ' ' ? 'Space' : key, windowsVirtualKeyCode: CODES[key], ...(key == ' ' ? { text: ' ' } : key == 'Enter' ? { text: '\r' } : {}) }; for (const type of ['keyDown', 'keyUp']) await tab.call('Input.dispatchKeyEvent', { type, ...p }); await new Promise(r => setTimeout(r, 40)); } };
  const want = (ok, what) => { if (!ok) wrong.push(what); };
  const arrive = async (part, tag) => {
    if (!await tab.run(`(() => { const e = document.querySelector('.${part}'); if (!e) return false; const a = document.createElement('a'); a.href = '#'; e.before(a); a.focus(); return true; })()`)) return false;
    await press('Tab'); let at = await tab.run(HERE); if (part == 'review' && at.tag == 'BUTTON') { await press('Tab'); at = await tab.run(HERE); } // the Copy button
    while (part == 'pick' && await tab.run(`document.activeElement.classList.contains('term')`)) { await press('Tab'); at = await tab.run(HERE); } // a word from the glossary
    want(at.part == part && at.tag == tag, `Tab doesn't get to the ${part}`); want(at.seen, `you can't see where you are in the ${part}`); return true;
  };
  const marked = () => tab.run(`[...document.querySelectorAll('.review .ln[aria-selected=true]')].map(l => +l.dataset.l).join()`);
  if (await arrive('review', 'PRE')) { await press('ArrowDown', 3); await press(' '); want(await marked() == '4', 'three down and the space bar should mark line 4 of the review'); await press(' '); want(await marked() == '', 'the space bar should take the mark away again'); await press('Tab'); await press('Enter'); want(await tab.run(`document.querySelector('.review .findings').open`), 'Enter should open the findings'); }
  if (await arrive('pick', 'BUTTON')) { await press('Enter'); want(await tab.run(`document.querySelector('.pick li .why').open`), 'Enter should pick an option'); }
  if (await arrive('interview', 'SUMMARY')) { await press(' '); want(await tab.run(`document.querySelector('.interview details').open`), 'the space bar should open a follow-up'); }
  if (await arrive('play', 'INPUT')) { const text = () => tab.run(`document.querySelector('.play').textContent`), before = await text(); await press('ArrowRight', 6); let after = await text(); if (after == before) { await press('ArrowLeft', 6); after = await text(); } want(after != before, 'the arrow keys should move a slider'); }
  say(!wrong.length, `keyboard: ${wrong.length ? wrong.join('; ') : 'the review, the options, the follow-ups and the sliders all work without a mouse'}`);
  await tab.close();
}

try { await Promise.all([...Object.keys(MODES).map(pictures), keyboard()]); } finally { await chrome.close(); }
console.log(`     the pictures are in ${path.relative(process.cwd(), out)}/`);
process.exitCode = bad ? 1 : 0;
