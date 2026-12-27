// Things to play with. A chapter asks for one with "!play name", and the build checks that it's here.
const range = (k, label, min, max, val, step = 1) => `<label>${label} <output data-o="${k}"></output><input type="range" aria-label="${label}" data-k="${k}" min="${min}" max="${max}" value="${val}" step="${step}"></label>`;
const tickbox = (k, label, on) => `<label class="check"><input type="checkbox" data-k="${k}"${on ? ' checked' : ''}><span>${label}</span></label>`;

// Draws `html`, and calls draw(values, out, say) now and after every change
function panel(el, html, draw) {
  el.innerHTML = html;
  const values = () => Object.fromEntries($$('[data-k]', el).map(i => [i.dataset.k, i.type == 'checkbox' ? i.checked : +i.value]));
  const out = (k, text) => { const o = $(`[data-o="${k}"]`, el); if (o) o.textContent = text; };
  const say = text => $('.say', el).textContent = text;
  const go = () => draw(values(), out, say);
  el.addEventListener('input', go);
  go();
  return go;
}

// Chapter 39: who holds a file, and until when. The rules are the ones in the chapter's queue: a claim when the lease
// runs out, a new token each time, and three attempts. Only the first worker can crash.
function leaseRun({ job, lease, renew, dies }) {
  const all = [];
  for (let from = 0; all.length < 3;) {
    const crash = !all.length && dies != null && dies < job, end = from + (crash ? dies : job), beats = [];
    if (renew) for (let t = from + lease / 3; t < end - 1e-9; t += lease / 3) beats.push(t);
    const until = (beats.at(-1) ?? from) + lease, saved = !crash && end <= until;
    all.push({ from, end, until, beats, how: crash ? 'crashed' : saved ? 'saved' : 'refused' });
    if (saved) return { all, saved: true, at: end };
    from = until;
  }
  return { all, saved: false, at: all[2].until };
}

const PLAY = {
  // Chapter 39: set the lease, and see how often the same file is paid for
  lease(el) {
    const left = 40, wide = 660, secs = n => `${Math.round(n * 10) / 10}s`;
    panel(el, `<h3>Who has the file, and until when?</h3><p>Each bar is a model call that you pay for. The line under it is the lease.</p><svg class="chart" viewBox="0 0 720 262" role="img"></svg><div class="row">${range('job', 'Reading the file takes', 10, 120, 45, 5)}${range('lease', 'A lease lasts', 10, 300, 30, 5)}</div><div class="row">${tickbox('renew', 'Workers renew while they read')}${tickbox('dies', 'Worker A crashes')}${range('at', 'It crashes after', 5, 115, 20, 5)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = leaseRun({ job: v.job, lease: v.lease, renew: v.renew, dies: v.dies ? v.at : null }), paid = r.all.length, first = r.all[0], crashed = first.how == 'crashed';
      const last = Math.max(...r.all.map(w => Math.max(w.end, Math.min(w.until, w.end + 60)))), step = [10, 30, 60, 120, 300].find(s => last / s <= 8), end = Math.ceil(last / step) * step, x = t => left + wide * Math.min(t, end) / end;
      const big = matchMedia('(max-width:560px)').matches ? 11.6 : 7.1;
      const rows = r.all.map((w, i) => {
        const y = 28 + i * 74, text = `Worker ${'ABC'[i]}, token ${i + 1}: ${w.how == 'crashed' ? `crashes at ${secs(w.end)}` : w.how == 'saved' ? `saved at ${secs(w.end)}` : 'refused'}`, over = x(w.from) + text.length * big > 715;
        return `<text x="${over ? 700 : x(w.from)}" y="${y - 8}"${over ? ' text-anchor="end"' : ''} class="who">${text}</text><rect x="${x(w.from)}" y="${y}" width="${Math.max(2, x(w.end) - x(w.from))}" height="22" rx="4" class="${w.how == 'saved' ? 'col' : 'dotty'}"/><path class="hold" d="M${x(w.from)} ${y + 31}H${x(w.until)}${w.until <= end ? 'm0 -5v10' : ''}"/>${w.beats.map(t => `<circle cx="${x(t)}" cy="${y + 31}" r="4" class="beat"/>`).join('')}`;
      }).join('');
      const ticks = Array.from({ length: Math.round(end / step) + 1 }, (_, i) => i * step);
      $('svg', el).innerHTML = `<path class="axis" d="M${left} 232H${left + wide}"/>${ticks.map(t => `<path class="axis" d="M${x(t)} 232v6"/><text x="${t == end ? 718 : x(t)}" y="256" text-anchor="${t == end ? 'end' : 'middle'}">${t}s</text>`).join('')}${rows}`;
      $('svg', el).setAttribute('aria-label', r.all.map((w, i) => `Worker ${'ABC'[i]} starts at ${secs(w.from)}. ${w.how == 'crashed' ? `It crashes at ${secs(w.end)}` : `It finishes at ${secs(w.end)}, and its answer is ${w.how}`}. Its lease runs out at ${secs(w.until)}.`).join(' '));
      out('job', secs(v.job)); out('lease', secs(v.lease)); out('at', secs(v.at)); $('[data-k="at"]', el).disabled = !v.dies;
      const idle = crashed ? first.until - first.end : 0;
      say(!r.saved ? `Paid for ${paid} times, and there’s no answer. ${v.renew ? '' : 'Each worker is still reading when its lease runs out, so each one is refused.'} The file is marked dead.`
        : crashed ? `The answer is saved at ${secs(r.at)}. After the crash, the file waited ${secs(idle)} for the lease to run out.`
        : `One worker, one bill. The answer is saved at ${secs(r.at)}.${!v.renew && v.lease > v.job * 2 ? ` But if A had crashed at the start, the file would have waited ${secs(v.lease)}.` : ''}`);
    });
  },
  // Chapter 39: a report that counts the files that finished, beside one that counts everything that went in
  report(el) {
    const bars = ['What the report says', 'Of all the files', 'Of all the money'], pc = n => `${n.toFixed(1).replace(/\.0$/, '')}%`;
    panel(el, `<h3>98% of what?</h3><p>Teal is right. Orange is wrong, or missing.</p><div class="bars wide">${bars.map((name, i) => `<span>${name}</span><i data-b="${i}"></i><output data-o="b${i}"></output>`).join('')}</div><div class="row">${range('gone', 'Files that never finished', 0, 20, 2)}${range('right', 'Right, of the ones that did', 80, 100, 98)}${range('money', 'Money in the files that never finished', 0, 60, 30, 5)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const cash = v.gone ? v.money : 0, share = [v.right, v.right * (100 - v.gone) / 100, v.right * (100 - cash) / 100];
      share.forEach((s, i) => { $(`[data-b="${i}"]`, el).style.setProperty('--w', s + '%'); out('b' + i, pc(s)); });
      out('gone', v.gone + '%'); out('right', v.right + '%'); out('money', cash + '%'); $('[data-k="money"]', el).disabled = !v.gone;
      say(v.gone ? `The report says ${pc(share[0])}. Count every file that went in, and it’s ${pc(share[1])}. Count the money, and it’s ${pc(share[2])}.` : 'Every file finished, so all three numbers are the same.');
    });
  },
};
for (const el of $$('.play')) PLAY[el.dataset.play](el);
