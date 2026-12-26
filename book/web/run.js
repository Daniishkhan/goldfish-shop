/* ---------- Changing and running the programs in the page ---------- */
const prelude = p => [p.check ? DATA.modules.check : '', p.hidden].filter(Boolean).join('\n');
function whole(p, code) {
  const extra = prelude(p); if (!extra) return code;
  return p.check && code.includes(DATA.line) ? code.replace(DATA.line, () => DATA.line + '\n' + extra.trimEnd() + '\n\n') : extra.trimEnd() + '\n\n\n' + code;
}

function edit(box) {
  const old = $('pre', box), was = old.textContent, ex = box.closest('.ex'), key = ex && 'code.' + ex.dataset.e;
  const make = t => document.createElement(t), wrap = make('div'), pre = make('pre'), code = make('code'), ta = make('textarea'), again = make('button');
  wrap.className = 'ed'; pre.setAttribute('aria-hidden', 'true'); pre.append(code); wrap.append(pre, ta);
  Object.assign(ta, { spellcheck: false, autocomplete: 'off', value: ex && store.get(key, null) || was, wrap: 'off' });
  ta.setAttribute('autocapitalize', 'off'); ta.setAttribute('autocorrect', 'off');
  ta.setAttribute('aria-label', (ex ? 'Your program for exercise ' + ex.dataset.e : 'The program') + '. Press Escape and then Tab to leave.');
  again.type = 'button'; again.className = 'again'; again.textContent = 'Start again';
  const paint = () => { code.innerHTML = highlight(ta.value) + '\n'; again.hidden = ta.value == was; };
  ta.addEventListener('input', () => { paint(); if (ex) store.set(key, ta.value == was ? null : ta.value); });
  again.onclick = () => { ta.value = was; paint(); if (ex) store.set(key, null); ta.focus(); };
  const put = t => { document.execCommand('insertText', false, t) || (ta.setRangeText(t, ta.selectionStart, ta.selectionEnd, 'end'), ta.dispatchEvent(new Event('input'))); };
  let leave = false;
  ta.addEventListener('keydown', e => {
    if (e.key == 'Escape') { leave = true; return; }
    if ((e.metaKey || e.ctrlKey) && e.key == 'Enter') { e.preventDefault(); run(box); return; }
    if (e.key == 'Tab' && !leave && !e.shiftKey) { e.preventDefault(); put('    '); }
    else if (e.key == 'Enter') { e.preventDefault(); const line = ta.value.slice(0, ta.selectionStart).split('\n').pop(); put('\n' + line.match(/^ */)[0] + (/[:{(\[]\s*(#.*)?$/.test(line) ? '    ' : '')); }
    if (e.key != 'Tab' && e.key != 'Shift') leave = false;
  });
  old.replaceWith(wrap); $('.codebtns', box).prepend(again); paint();
}

const SAYS = {
  stopped: 'Stopped.', slow: `It ran for ${LIMIT} seconds and hadn’t finished, so I stopped it.`,
  old: 'This program has to wait for things, and your browser can’t do that inside Python yet. Run it on your own machine, or in a newer browser.',
  failed: 'Python didn’t load. It comes from the internet, from cdn.jsdelivr.net. Check your connection, and press Run again.',
};
async function run(box) {
  const btn = $('.run', box), ex = box.closest('.ex'), p = DATA.programs[box.dataset.x];
  if (box.dataset.state == 'running') return stopPython('stopped');
  let out = $('.live', box);
  if (!out) {
    out = document.createElement('div'); out.className = 'out live'; out.innerHTML = '<span role="status"></span><pre tabindex="0" aria-label="What it printed"><code></code></pre>';
    const said = $('.out', box); said ? said.replaceWith(out) : box.append(out);
  }
  const head = $('span', out), body = $('code', out), area = $('.ed textarea', box);
  const show = lines => body.replaceChildren(...lines.join('\n').split('\n').slice(0, 200).flatMap(l => {
    const s = document.createElement('span'); s.textContent = l; s.className = /^not yet/.test(l) ? 'wrong' : /^ok\b/.test(l) ? 'right' : ''; return [s, '\n'];
  }));
  box.dataset.state = 'running'; btn.textContent = 'Stop'; out.classList.remove('pass'); body.textContent = '';
  const r = await runPython({ prelude: prelude(p), code: area ? area.value : $('pre', box).textContent, modules: Object.fromEntries(p.uses.map(u => [u, DATA.modules[u]])) }, {
    waiting: warm => head.textContent = warm ? 'Running…' : 'Fetching Python. The first time, that’s about 6 MB…',
    started: () => head.textContent = 'Running…', line: show,
  });
  const text = r.lines.join('\n'), pass = !!ex && r.end == 'ok' && /^ok\b/m.test(text) && !/^not yet/m.test(text);
  const lines = [...r.lines]; if (r.more) lines.push('… and more. Only the first 400 lines are here.');
  if (r.end == 'error') lines.push(...(r.where ? [r.where] : []), r.why);
  show(lines);
  if (r.end == 'error') { const s = $$('span', body).at(-1); if (s) s.className = 'wrong'; }
  head.textContent = SAYS[r.end] || (pass ? 'That’s it. All of it works.' : r.end == 'error' ? (p.fails ? 'It stopped, as it should' : 'It started, and then it stopped') : ex ? 'Not there yet' : 'It printed, just now');
  out.classList.toggle('pass', pass); btn.textContent = 'Run'; box.dataset.state = r.end; box.dataset.pass = pass;
  box.dataset.printed = JSON.stringify([...r.lines, ...(r.end == 'error' ? [r.why] : [])].join('\n'));
  if (pass && !did.has(ex.dataset.e)) finish(ex.dataset.e, true);
  if (!area) edit(box);
}
for (const box of $$('.code[data-x]')) {
  const b = document.createElement('button'); b.type = 'button'; b.className = 'run'; b.textContent = 'Run'; b.onclick = () => run(box);
  $('.codebtns', box).append(b); if (box.closest('.ex')) edit(box);
}
