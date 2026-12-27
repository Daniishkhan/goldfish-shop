// Chapter 6: the service in the chapter, on the event loop that the reader built. The rules are the ones in its Python:
// a request takes `secs`, a share of them fails and pauses, and a pause that blocks pushes the clock forward for all of them.
// A health check is due every ten seconds. Every wait is one of two lengths, so four sorted lists do the work of a heap.
function loopRun({ atOnce, secs, fails, nap, block, end = 120, dice }) {
  const rate = atOnce / secs, people = Math.floor(rate * end), late = [], line = { fresh: 0, call: [], pause: [] };
  let now = 0, due = 10, turn = 10, seq = people, call = 0, pause = 0, killed = null, misses = 0;
  while (due <= end && killed == null) {
    const next = [line.fresh < people ? { at: line.fresh / rate, n: line.fresh } : null, line.call[call], line.pause[pause]];
    let k = -1; next.forEach((x, i) => { if (x && (k < 0 || x.at < next[k].at || (x.at == next[k].at && x.n < next[k].n))) k = i; });
    if (k < 0 || turn <= next[k].at) { now = Math.max(now, turn); late.push(now - due); misses = now - due > 1 ? misses + 1 : 0; if (misses == 3) killed = now; due += 10; turn = Math.max(due, now); continue; }
    now = Math.max(now, next[k].at); const n = seq++; // whoever has waited longest goes first
    if (k == 0) { line.fresh++; line.call.push({ at: now + secs, n }); }
    else if (k == 2) { pause++; line.call.push({ at: now + secs, n }); }
    else { call++; if (dice() < fails / 100) { if (block) { now += nap; line.call.push({ at: now + secs, n }); } else line.pause.push({ at: now + nap, n }); } }
  }
  return { late, killed };
}
// The same dice each time, so that only the sliders change the picture
const diceFrom = seed => () => { seed = (seed + 0x6D2B79F5) | 0; let t = Math.imul(seed ^ (seed >>> 15), 1 | seed); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
// How long `calls` take with `limit` at once, and how many a minute that asks for
const slotSums = ({ calls, secs, limit, allowed }) => ({ alone: calls * secs, took: Math.ceil(calls / limit) * secs, perMinute: Math.min(limit, calls) * 60 / secs, fits: Math.max(1, Math.floor(allowed * secs / 60)) });

Object.assign(PLAY, {
  // Chapter 6: choose how many calls run at once
  slots(el) {
    const time = s => s < 600 ? `${s}s` : `${Math.round(s / 60)} min`;
    panel(el, `<h3>How many at once?</h3><p>How long all the calls take together.</p><div class="bars"><span>One by one</span><i data-b="alone"></i><output data-o="alone"></output><span>With your limit</span><i data-b="took"></i><output data-o="took"></output></div><div class="row">${range('calls', 'Calls to make', 10, 500, 100, 10)}${range('secs', 'Each takes', 1, 30, 2)}</div><div class="row">${range('limit', 'At once', 1, 100, 10)}${range('allowed', 'You may make, a minute', 60, 1200, 300, 60)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = slotSums(v), over = v.limit > r.fits && v.calls > r.fits;
      for (const k of ['alone', 'took']) { const b = $(`[data-b="${k}"]`, el); b.style.width = `${Math.max(.5, 100 * r[k] / r.alone)}%`; out(k, time(r[k])); }
      $('[data-b="took"]', el).classList.toggle('hot', over);
      out('calls', v.calls); out('secs', `${v.secs}s`); out('limit', v.limit); out('allowed', v.allowed);
      say(over ? `Too many. ${v.limit} at once is ${Math.round(r.perMinute)} calls a minute, and you may make ${v.allowed}. The provider starts to refuse you, so ${time(r.took)} is a wish. ${r.fits} at once would fit.`
        : v.limit < r.fits && v.limit < v.calls ? `${time(r.took)}. That fits, and there’s room: you could go up to ${r.fits} at once.`
        : `${time(r.took)}. That’s ${Math.round(r.alone / r.took)} times as fast as one by one, and the provider allows it.`);
    });
  },
  // Chapter 6: how late is the health check, when a retry blocks the loop?
  freeze(el) {
    const left = 44, wide = 660, base = 190, high = 150, near = n => `${Math.round(n * 10) / 10}`;
    panel(el, `<h3>How late is the health check?</h3><p>One bar for each check, over two minutes. The line is Kubernetes’ limit of one second.</p><svg class="chart" viewBox="0 0 720 236" role="img"></svg><div class="row">${range('atOnce', 'Requests at a time', 10, 400, 200, 10)}${range('secs', 'Each takes', 2, 30, 10)}</div><div class="row">${range('fails', 'Calls that fail', 0, 20, 5)}${range('nap', 'Pause before a retry', 0.1, 3, 1, 0.1)}</div><div class="row">${tickbox('wait', 'The pause is awaited')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = loopRun({ ...v, block: !v.wait, dice: diceFrom(3) }), share = v.wait ? 0 : v.atOnce / v.secs * v.fails / 100 * v.nap;
      const worst = Math.max(...r.late), top = [2, 5, 10, 20, 50, 100, 200, 1000].find(t => worst <= t) || Math.ceil(worst), y = s => base - high * s / top, slot = wide / 12;
      $('svg', el).innerHTML = `<path class="axis" d="M${left} ${base}H${left + wide}"/><text x="${left - 6}" y="${base + 5}" text-anchor="end">0</text><text x="${left - 6}" y="${base - high + 5}" text-anchor="end">${top}s</text>${r.late.map((s, i) => `<rect x="${left + i * slot + 8}" y="${y(s)}" width="${slot - 16}" height="${Math.max(2, base - y(s))}" rx="3" class="${s > 1 ? 'dotty' : 'col'}"/>`).join('')}<path class="mark" d="M${left} ${y(1)}H${left + wide}"/>${[1, 3, 6, 9, 12].map(n => `<text x="${left + (n - .5) * slot}" y="${base + 28}" text-anchor="middle">${n * 10}s</text>`).join('')}`;
      $('svg', el).setAttribute('aria-label', `Health checks, late by ${r.late.map(s => near(s) + ' seconds').join(', ')}.${r.killed == null ? '' : ' After three in a row over one second, the service is restarted.'}`);
      out('atOnce', v.atOnce); out('secs', `${v.secs}s`); out('fails', `${v.fails}%`); out('nap', `${near(v.nap)}s`);
      say(v.wait ? 'Every check is on time. Each request that fails waits by itself, and the others run.'
        : !v.fails ? 'Nothing fails, so nothing sleeps. This is what your tests saw.'
        : `Each second brings ${share < .1 ? 'less than 0.1 seconds' : near(share) == 1 ? '1 second' : `${near(share)} seconds`} of sleep. ${r.killed == null ? `The worst check is ${near(worst)}s late, and the service lives through these two minutes.` : `Three checks in a row are missed, and at ${Math.round(r.killed)}s the service is restarted, with all ${v.atOnce} requests in it.`}`);
    });
  },
});
