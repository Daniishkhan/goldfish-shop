// Chapter 32: a payment and an entry in the books, in one step or in two. The books are closed for `closed` hours, the
// payment API forgets a key after `keeps`, and the engine stops after `limit` hours (null: never). The waits are Temporal's.
// Gives the seconds at which money went out, when the entry was made (null: never), and how often it tried.
function weekendRun({ closed, keeps, limit, split }) {
  const H = 3600, wait = n => Math.min(100, 2 ** Math.min(n - 1, 9)), paid = [0];
  if (split) return { paid, booked: closed * H, tries: 1 };
  let now = 0, n = 1, seen = 0;
  for (;;) {
    if (now - seen >= keeps * H) { paid.push(now); seen = now; }
    if (now >= closed * H) return { paid, booked: now, tries: n };
    const next = now + wait(n);
    if (limit != null && next >= limit * H) return { paid, booked: null, tries: n };
    now = next; n++;
  }
}

// Chapter 32: `callers` fail together, and the API is down for `down` seconds. Then it serves `rate` a second and turns the rest away.
// The dice are a small generator of our own, so that Python can throw the same ones.
function waveRun({ callers, down, rate, jitter, seed = 1 }) {
  let x = seed; const dice = () => (x = x * 16807 % 2147483647) / 2147483647;
  const due = new Map([[0, Array(callers).fill(1)]]), waves = []; let calls = 0;
  for (let now = 0; due.size; now++) {
    const here = due.get(now); if (!here) continue;
    due.delete(now); calls += here.length; waves.push([now, here.length]);
    for (const n of here.slice(now >= down ? rate : 0)) {
      const wait = Math.min(100, 2 ** Math.min(n - 1, 9)) * (jitter ? 0.5 + dice() / 2 : 1), again = now + Math.max(1, Math.floor(wait + 0.5));
      due.has(again) ? due.get(again).push(n + 1) : due.set(again, [n + 1]);
    }
  }
  return { calls, waves, last: waves.at(-1)[0], biggest: Math.max(0, ...waves.filter(w => w[0] >= down).map(w => w[1])) };
}

Object.assign(PLAY, {
  // Chapter 32: how often is one customer paid?
  weekend(el) {
    const left = 20, wide = 680, day = h => ['Fri', 'Sat', 'Sun', 'Mon', 'Tue', 'Wed', 'Thu'][Math.floor((h + 18) / 24)], money = n => '$' + n.toLocaleString('en-US');
    panel(el, `<h3>How often is one customer paid?</h3><p>It starts on Friday at 6 pm. An orange mark is a payment of $240, and the line after it is how long the API remembers the key.</p><svg class="chart" viewBox="0 0 720 190" role="img"></svg><div class="row">${range('closed', 'The books are closed for', 0, 120, 63)}${range('keeps', 'The API remembers a key for', 6, 120, 24, 6)}</div><div class="row">${tickbox('stops', 'The engine stops trying')}${range('limit', 'It stops after', 2, 120, 20, 2)}${tickbox('split', 'The books are a step of their own')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = weekendRun({ closed: v.closed, keeps: v.keeps, limit: v.stops ? v.limit : null, split: v.split }), n = r.paid.length;
      const end = Math.max(72, v.closed + 6), x = h => left + wide * Math.min(h, end) / end, step = end > 100 ? 24 : 12;
      const marks = r.paid.map((s, i) => { const h = s / 3600, y = 112; return `<path class="hold" d="M${x(h)} ${y}H${x(Math.min(h + v.keeps, end))}${h + v.keeps <= end ? 'm0 -5v10' : ''}"/><rect x="${x(h) - (i ? 4 : 0)}" y="${y - 22}" width="8" height="44" rx="3" class="dotty"/>`; }).join('');
      const ticks = Array.from({ length: Math.floor(end / step) + 1 }, (_, i) => i * step).filter(h => x(h) < 680);
      $('svg', el).innerHTML = `<text x="${left}" y="22">${v.closed ? 'the books are closed' : 'the books are open'}</text>${v.closed ? `<rect x="${left}" y="32" width="${x(v.closed) - left}" height="22" rx="4" class="col"/>` : ''}<text x="${left}" y="80">paid, and remembered</text>${marks}<path class="axis" d="M${left} 152H${left + wide}"/>${ticks.map(h => `<path class="axis" d="M${x(h)} 152v6"/>${h % 24 ? '' : `<text x="${h ? x(h) : left}" y="178" text-anchor="${h ? 'middle' : 'start'}">${day(h)} 6 pm</text>`}`).join('')}`;
      $('svg', el).setAttribute('aria-label', `The books are closed for ${v.closed} hours. The customer is paid ${n == 1 ? 'once' : n + ' times'}, after ${r.paid.map(s => Math.round(s / 3600)).join(', ')} hours. ${r.booked == null ? 'The payment never gets into the books.' : `The payment is in the books after ${Math.round(r.booked / 3600)} hours.`}`);
      out('closed', v.closed + 'h'); out('keeps', v.keeps + 'h'); out('limit', v.limit + 'h'); $('[data-k="limit"]', el).disabled = !v.stops || v.split; $('[data-k="stops"]', el).disabled = v.split;
      const all = n > 1 ? `Paid ${n} times. For 1,500 customers that’s ${money(n * 360000)}, and ${money((n - 1) * 360000)} of it is too much.` : 'Paid once.';
      say(v.split ? `${all} The books are tried again on their own${v.closed ? `, for ${v.closed} hours` : ''}, and the payment isn’t touched.`
        : r.booked == null ? `${all} The engine stopped before the books opened, so a person has to finish it.${n > 1 ? ' But it stopped too late: the key had been forgotten.' : ''}`
        : `${all}${n == 1 && v.closed ? ' The books opened before the key was forgotten.' : ''}`);
    });
  },
  // Chapter 32: an outage ends, and everybody comes back
  waves(el) {
    const left = 20, wide = 680, high = 150, clock = s => s < 120 ? `${s}s` : `${(s / 60).toFixed(s < 600 ? 1 : 0).replace(/\.0$/, '')} min`;
    panel(el, `<h3>Everybody comes back at once</h3><p>Each bar is how many calls arrive in the same second. The API can serve 100 of them, and that’s the dashed line.</p><svg class="chart" viewBox="0 0 720 220" role="img"></svg><div class="row">${range('callers', 'Payments that failed', 100, 3000, 1500, 100)}${range('down', 'The API is down for', 10, 600, 60, 10)}</div><div class="row">${tickbox('jitter', 'Each wait has some jitter')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = waveRun({ callers: v.callers, down: v.down, rate: 100, jitter: v.jitter }), end = Math.max(r.last, 60) * 1.02, y = n => 180 - high * n / v.callers, x = t => left + wide * t / end;
      const slots = new Map(); for (const [t, n] of r.waves) { const k = Math.floor((x(t) - left) / 5); slots.set(k, Math.max(slots.get(k) || 0, n)); }
      const step = [10, 30, 60, 120, 300, 600].find(s => end / s <= 7) || 1200;
      $('svg', el).innerHTML = `${[...slots].map(([k, n]) => `<rect x="${left + k * 5}" y="${y(n)}" width="4" height="${Math.max(1, 180 - y(n))}" class="${n > 100 ? 'dotty' : 'col'}"/>`).join('')}<path class="divide" d="M${left} ${y(100)}H${left + wide}"/><path class="axis" d="M${left} 180H${left + wide}"/><text x="${left}" y="20">${v.callers.toLocaleString('en-US')} at once</text>${Array.from({ length: Math.floor(end / step) + 1 }, (_, i) => i * step).map(t => `<path class="axis" d="M${x(t)} 180v6"/><text x="${x(t)}" y="206" text-anchor="${x(t) > 670 ? 'end' : t ? 'middle' : 'start'}">${step < 60 ? t + 's' : t / 60 + ' min'}</text>`).join('')}`;
      $('svg', el).setAttribute('aria-label', `The API is down for ${clock(v.down)}. After that, at most ${r.biggest} calls arrive in one second, and the last payment gets through after ${clock(r.last)}.`);
      out('callers', v.callers.toLocaleString('en-US')); out('down', clock(v.down));
      say(`${r.calls.toLocaleString('en-US')} calls. Once the API is back, up to ${r.biggest.toLocaleString('en-US')} arrive in the same second, and the last payment gets through ${clock(r.last - v.down)} after the end of the outage.`);
    });
  },
});
