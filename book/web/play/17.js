// Chapter 17: what the input of one run costs. Prices are the book's: $2 a million, reads at 0.1, writes at 1.25 of it.
// Each step adds 1,000 tokens. The front changes `moves` times, spread evenly over the run.
function prefixRun({ steps, front, moves }) {
  const k = Math.min(moves, steps - 1), moved = new Set([0, ...Array.from({ length: k }, (_, i) => Math.floor((i + 1) * steps / (k + 1)))]);
  let dollars = 0, sent = 0, read = 0;
  for (let n = 0; n < steps; n++) {
    const all = front + 1000 * n, from = moved.has(n) ? 0 : all - 1000;
    dollars += (from * 0.2 + (all - from) * 2.5) / 1e6; sent += all; read += from;
  }
  return { dollars, plain: sent * 2 / 1e6, rate: read / sent, moved: k };
}
// 500 runs a day like the chapter's, and some of them still have the time on line 1
function fleetDay(share) {
  const run = { steps: 40, front: 20000 }, still = prefixRun({ ...run, moves: 0 }), clock = prefixRun({ ...run, moves: 39 });
  const n = 500 * share / 100, a = (500 - n) * still.dollars, b = n * clock.dollars;
  return { rate: ((500 - n) * still.rate + n * clock.rate) / 500, share: b / (a + b), dollars: a + b, healthy: 500 * still.dollars };
}

Object.assign(PLAY, {
  prefix(el) {
    const bars = ['This run', 'With no cache at all'], usd = n => `$${n.toFixed(2)}`;
    panel(el, `<h3>What does it cost when the front changes?</h3><p>Each step adds 1,000 tokens. The prices are the chapter’s.</p><div class="bars">${bars.map((name, i) => `<span>${name}</span><i data-b="${i}"></i><output data-o="b${i}"></output>`).join('')}</div><div class="row">${range('moves', 'Times the front changes', 0, 39, 1)}${range('steps', 'Steps', 1, 100, 40)}${range('front', 'Rules and tools, in tokens', 2000, 60000, 20000, 1000)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = prefixRun(v), top = Math.max(r.dollars, r.plain);
      [r.dollars, r.plain].forEach((d, i) => { const b = $(`[data-b="${i}"]`, el); b.style.width = 100 * d / top + '%'; b.className = !i && r.dollars > r.plain ? 'hot' : ''; out('b' + i, usd(d)); });
      out('moves', v.moves); out('steps', v.steps); out('front', v.front.toLocaleString('en'));
      const why = v.steps == 1 ? 'There’s only one request, so nothing is ever read again.' : r.moved == v.steps - 1 ? 'The front changes at every step, so nothing is ever read.' : `${Math.round(100 * r.rate)}% of the input is read from the cache.`;
      say(`${why} The run costs ${usd(r.dollars)}, and ${r.dollars > r.plain ? `that’s more than the ${usd(r.plain)} it would be without a cache.` : `without a cache it would be ${usd(r.plain)}.`}`);
    });
  },
  fleet(el) {
    const bars = ['The hit rate you see', 'Share of the bill from bad runs'], pc = n => `${Math.round(100 * n)}%`;
    panel(el, `<h3>How bad does 87% look?</h3><p>500 runs a day. The bad ones have the time on line 1.</p><div class="bars">${bars.map((name, i) => `<span>${name}</span><i data-b="${i}"${i ? ' class="hot"' : ''}></i><output data-o="b${i}"></output>`).join('')}</div><div class="row">${range('bad', 'Share of runs that are bad', 0, 50, 10)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = fleetDay(v.bad);
      [r.rate, r.share].forEach((s, i) => { $(`[data-b="${i}"]`, el).style.width = 100 * s + '%'; out('b' + i, pc(s)); });
      out('bad', v.bad + '%');
      say(`The day’s input costs $${Math.round(r.dollars)}. ${v.bad ? `If every run were a good one, it would be $${Math.round(r.healthy)}.` : 'Every run is a good one.'}`);
    });
  },
});
