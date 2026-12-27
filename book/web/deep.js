/* What a deep chapter does in the page: mark lines of code, pick an option, and show where you are */

// Read this code: click the lines you'd comment on, and then compare them with the review
for (const box of $$('.review')) {
  const lines = $$('.ln', box), code = $('pre', box), says = $('.marked', box), notes = $('.findings', box), found = $$('.findings li', box), key = 'marks.' + box.dataset.review;
  const marks = new Set(store.get(key, []).filter(n => n <= lines.length)); let at = 0;
  Object.entries({ role: 'listbox', 'aria-multiselectable': 'true', 'aria-label': 'The code. Go up and down with the arrow keys, and mark a line with the space bar.' }).forEach(([k, v]) => code.setAttribute(k, v));
  lines.forEach((l, i) => { l.setAttribute('role', 'option'); l.id = `ln-${box.dataset.review.replace('.', '-')}-${i + 1}`; });
  const near = f => [...marks].some(n => n >= +f.dataset.from && n <= +f.dataset.to);
  const draw = () => {
    lines.forEach((l, i) => { l.setAttribute('aria-selected', marks.has(i + 1)); l.classList.toggle('at', i == at); });
    code.setAttribute('aria-activedescendant', lines[at].id);
    const must = found.filter(f => f.classList.contains('must')), got = must.filter(near).length, many = marks.size;
    for (const f of found) f.classList.toggle('got', near(f));
    if (!notes.open) says.textContent = many ? `You’ve marked ${many} ${many == 1 ? 'line' : 'lines'}.` : 'Click a line to mark it. Click it again to take the mark away.';
    else { const other = [...marks].filter(n => !found.some(f => n >= +f.dataset.from && n <= +f.dataset.to)).sort((a, b) => a - b); says.textContent = `You found ${got} of the ${must.length} that have to be fixed.${other.length ? ` You also marked ${other.length == 1 ? 'line' : 'lines'} ${other.join(', ')}, which I didn’t.` : ''}`; }
  };
  const toggle = i => { at = i; marks.has(i + 1) ? marks.delete(i + 1) : marks.add(i + 1); store.set(key, marks.size ? [...marks] : null); draw(); };
  code.addEventListener('click', e => { const l = e.target.closest('.ln'); if (l && getSelection().isCollapsed) toggle(lines.indexOf(l)); });
  code.addEventListener('keydown', e => {
    const to = { ArrowDown: at + 1, ArrowUp: at - 1, Home: 0, End: lines.length - 1 }[e.key];
    if (e.key == ' ' || e.key == 'Enter') toggle(at); else if (to == null) return; else { at = Math.max(0, Math.min(lines.length - 1, to)); draw(); lines[at].scrollIntoView({ block: 'nearest' }); }
    e.preventDefault();
  });
  notes.addEventListener('toggle', draw); box.classList.add('live'); draw();
}

// Which would you pick? Choose first, and then see what I'd pick
for (const box of $$('.pick')) {
  const options = box.dataset.options.split('|');
  for (const item of $$('li', box)) {
    const row = document.createElement('div'), why = $('.why', item), mine = +item.dataset.mine;
    row.className = 'options'; row.setAttribute('role', 'group'); row.setAttribute('aria-label', 'Your pick');
    options.forEach((o, i) => {
      const b = document.createElement('button'); b.type = 'button'; b.innerHTML = o; b.setAttribute('aria-pressed', 'false');
      b.onclick = () => { for (const x of row.children) { x.setAttribute('aria-pressed', x == b); x.classList.toggle('mine', x == row.children[mine]); } $('.mine', why).textContent = i == mine ? `I’d pick the same: ${options[mine]}` : `I’d pick something else: ${options[mine]}`; why.open = true; };
      row.append(b);
    });
    why.before(row);
  }
  box.classList.add('live');
}

// The outline beside a long chapter says which part you're in
const route = $$('.route a'), parts = route.map(a => document.getElementById(a.hash.slice(1)));
if (route.length) {
  const spot = () => { let k = -1; parts.forEach((h, i) => { if (h.getBoundingClientRect().top < innerHeight * .3) k = i; }); route.forEach((a, i) => i == k ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current')); };
  addEventListener('scroll', () => requestAnimationFrame(spot), { passive: true }); addEventListener('resize', spot); spot();
}
