'use strict';
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)], root = document.documentElement;
const DATA = JSON.parse($('#data').textContent), N = +document.body.dataset.n || 0, here = N ? $('.chapter') : null;
const store = {
  get(k, d) { try { return JSON.parse(localStorage.getItem(DATA.store + '.' + k)) ?? d; } catch { return d; } },
  set(k, v) { try { localStorage.setItem(DATA.store + '.' + k, JSON.stringify(v)); } catch {} },
};
let read, places, did;

/* ---------- What you've read and done ---------- */
function load() { read = new Set(store.get('read', [])); places = store.get('places', {}); did = new Set(store.get('did', [])); marks(); }
function marks() {
  for (const a of $$('.band a,#toc li a')) {
    const n = +a.dataset.n, all = DATA.many?.[n] || 3, k = Array.from({ length: all }, (_, i) => i + 1).filter(i => did.has(n + '.' + i)).length;
    a.parentElement.classList.toggle('done', read.has(n));
    $$('.bits i', a).forEach((b, i) => b.classList.toggle('on', i < k));
    a.setAttribute('aria-description', `${read.has(n) ? 'Read. ' : ''}${k} of ${all} exercises done`);
  }
  for (const x of $$('.ex')) { const on = did.has(x.dataset.e); $('.did input', x).checked = on; $('.after', x).hidden = !on; x.classList.toggle('done', on); }
  for (const l of $$('.exlist li')) { const on = did.has(l.dataset.e); l.classList.toggle('done', on); $('a', l).setAttribute('aria-description', on ? 'Done' : 'Not done yet'); }
  const t = $('#tally'); if (t) t.textContent = did.size ? `You’ve done ${did.size} of ${DATA.of[1]}.` : '';
  const last = store.get('last', 0), a = last && $(`#toc a[data-n="${last}"]`);
  if (a && (places[last] > .03 || read.size) && read.size < DATA.of[0]) {
    for (const s of $$('.start')) { s.href = a.href; s.textContent = 'Carry on with chapter ' + last; }
    const w = $('.since'); if (w) w.textContent = `You’ve read ${read.size} of ${DATA.of[0]} ${DATA.of[0] == 1 ? 'chapter' : 'chapters'}, and done ${did.size} of ${DATA.of[1]} exercises.`;
  }
}
function finish(id, on) { did = new Set(store.get('did', [])); on ? did.add(id) : did.delete(id); store.set('did', [...did]); marks(); }
document.addEventListener('change', e => { const x = e.target.closest('.did')?.closest('.ex'); if (x) finish(x.dataset.e, e.target.checked); });
load(); addEventListener('pageshow', e => { if (e.persisted) { load(); look(); } }); addEventListener('storage', load);

/* ---------- Display ---------- */
function look() {
  const s = store.get('size', 'm'), t = store.get('theme', 'auto');
  root.dataset.size = s; t == 'auto' ? root.removeAttribute('data-theme') : root.dataset.theme = t;
  for (const i of $$('#look input')) i.checked = i.value == (i.name == 'size' ? s : t);
}
$('#look').addEventListener('change', e => { store.set(e.target.name, e.target.value); look(); }); look();

/* ---------- Your place in a chapter ---------- */
let tick = 0, saved = 0;
const save = () => { if (!N) return; const all = store.get('places', {}); all[N] = places[N]; store.set('places', all); };
function progress() {
  tick = 0; if (!here) return;
  const h = here.offsetHeight, y = scrollY - here.offsetTop, r = Math.max(0, Math.min(1, y / Math.max(1, h - innerHeight)));
  root.style.setProperty('--read', r.toFixed(4));
  places[N] = +Math.min(1, Math.max(0, y / Math.max(1, h - innerHeight * .6))).toFixed(4);
  if (r > .96 && !read.has(N)) { read = new Set(store.get('read', [])).add(N); store.set('read', [...read]); marks(); }
  clearTimeout(saved); saved = setTimeout(save, 250);
}
if (here) {
  store.set('last', N);
  const at = places[N] || 0, how = performance.getEntriesByType('navigation')[0]?.type;
  if (!location.hash && how == 'navigate' && at > .03 && at < .97) { root.classList.add('jump'); scrollTo(0, at * (here.offsetHeight - innerHeight * .6)); requestAnimationFrame(() => root.classList.remove('jump')); }
  addEventListener('scroll', () => { tick ||= requestAnimationFrame(progress); }, { passive: true }); addEventListener('resize', progress); addEventListener('pagehide', save); progress();
}
addEventListener('keydown', e => {
  if (e.metaKey || e.ctrlKey || e.altKey || e.shiftKey || e.target.closest?.('input,textarea,dialog,pre,[popover],[tabindex="0"]')) return;
  if (e.key == '/') { e.preventDefault(); openSearch(); }
  const go = { ArrowRight: '.next', ArrowLeft: '.prev' }[e.key], a = go && $('.turn a' + go); if (a) location.href = a.href;
});

/* ---------- Contents and search ---------- */
$('#open-toc').onclick = () => { $('#toc').showModal(); $('#toc [aria-current]')?.scrollIntoView({ block: 'center', behavior: 'instant' }); };
$$('dialog').forEach(d => {
  $('.close', d).onclick = () => d.close();
  d.addEventListener('click', e => {
    if (e.target.closest('a')) return d.close();
    if (e.target == d) { const r = d.getBoundingClientRect(); if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) d.close(); }
  });
});
const flat = s => s.toLowerCase().replace(/[‘’]/g, "'").replace(/[“”]/g, '"');
let index;
function openSearch() {
  $('#search').showModal(); $('#q').select(); if (index) return;
  // A script and not a fetch, because a page opened from a folder isn't allowed to fetch
  const s = document.createElement('script'); s.src = DATA.root + 'assets/search.js';
  s.onload = () => { index = SEARCH.map(([url, label, text]) => ({ url: DATA.root + url, label, text, low: flat(text) })); find(); };
  s.onerror = () => { s.remove(); $('#scount').textContent = 'The search list didn’t load. Close this and try again.'; };
  document.head.append(s);
}
$('#open-search').onclick = openSearch;
function find() {
  const w = flat($('#q').value.trim()), list = $('#hits'); list.replaceChildren();
  if (w.length < 2) { $('#scount').textContent = w ? 'Type at least two letters.' : ''; return; }
  if (!index) { $('#scount').textContent = 'Looking…'; return; }
  const found = index.filter(p => p.low.includes(w));
  $('#scount').textContent = !found.length ? 'Nothing found. Try a shorter word.' : found.length > 40 ? `Found in ${found.length} places. Here are the first 40.` : `Found in ${found.length} ${found.length == 1 ? 'place' : 'places'}.`;
  for (const p of found.slice(0, 40)) {
    const i = p.low.indexOf(w), from = Math.max(0, i - 60), [li, a, b, m] = ['li', 'a', 'b', 'mark'].map(t => document.createElement(t));
    a.href = p.url; b.textContent = p.label; m.textContent = p.text.slice(i, i + w.length);
    a.append(b, (from ? '…' : '') + p.text.slice(from, i), m, p.text.slice(i + w.length, i + w.length + 90) + '…'); li.append(a); list.append(li);
  }
}
$('#q').addEventListener('input', find);
$('#gfilter')?.addEventListener('input', e => { const w = flat(e.target.value.trim()); let n = 0; for (const g of $$('.g')) { const ok = flat(g.textContent).includes(w); g.hidden = !ok; n += ok; } $('#gnone').hidden = n > 0; });

/* ---------- Words and copying ---------- */
document.addEventListener('click', e => {
  const t = e.target.closest('.term'), c = e.target.closest('.copy');
  if (t) {
    const [name, def, href, ch] = DATA.terms[t.dataset.t], card = $('#card'), b = document.createElement('b'), a = document.createElement('a');
    b.textContent = name; card.replaceChildren(b, def + ' '); if (href) { a.href = DATA.root + href; a.textContent = 'Chapter ' + ch; card.append(a); }
    card.showPopover();
    const r = t.getBoundingClientRect(), w = card.offsetWidth, h = card.offsetHeight;
    card.style.left = Math.max(16, Math.min(innerWidth - w - 16, r.left + r.width / 2 - w / 2)) + 'px'; card.style.top = (r.top - h - 10 > 64 ? r.top - h - 10 : r.bottom + 10) + 'px';
  }
  if (c) {
    const box = c.closest('.code'), was = $('.ed textarea', box)?.value ?? $('pre', box).textContent, p = DATA.programs?.[box.dataset.x];
    // What you copy runs by itself, so the parts that the page hides are put back
    navigator.clipboard.writeText(p ? whole(p, was) : was).then(() => c.textContent = 'Copied', () => c.textContent = 'Select and copy'); setTimeout(() => c.textContent = 'Copy', 1800);
  }
});
addEventListener('scroll', () => { const c = $('#card'); if (c.matches(':popover-open')) c.hidePopover(); }, { passive: true });
