// Chapter 18: 300 reports in one conversation, four steps each. The same sum as long_run in tools/chapter_sums/18.py.
function longRun({ reports = 300, log = 15000, files = false, clear = false, trigger = 150000, start = 8000 }) {
  const words = 300, sizes = [], add = list => list.reduce((a, b) => a + b, 0);
  let history = [], base = start, cached = 0, summaries = 0, first = null, cost = 0;
  const pay = (size, written) => (cached * 0.1 + (size - cached) * 1.25) * 2e-6 + written * 10e-6;
  for (let step = 1; step <= reports * 4; step++) {
    if (clear && history.slice(0, -3).filter(r => r > 30).length >= 20) {
      const still = history.findIndex(r => r > 30);
      cached = Math.min(cached, base + add(history.slice(0, still)) + words * still);
      history = [...history.slice(0, -3).map(r => Math.min(r, 30)), ...history.slice(-3)];
    }
    let size = base + add(history) + words * history.length;
    if (size > trigger) {
      cost += pay(size, 1500);
      summaries++; first ??= step; history = history.slice(-3); base = start + 1500; cached = start;
      size = base + add(history) + words * history.length;
    }
    cost += pay(size, words); cached = size; sizes.push(size);
    const result = step % 4 == 1 ? log : 1000;
    history.push(files && result > 2000 ? 200 : result);
  }
  return { summaries, first, cost, sizes };
}

Object.assign(PLAY, {
  summaries(el) {
    const left = 56, wide = 644, top = 16, high = 170, k = n => `${Math.round(n / 1000)}k`;
    panel(el, `<h3>How many times is the rule put at risk?</h3><p>The line is the size of each request in the 1,200 steps. Every drop to the bottom is a summary.</p><svg class="chart" viewBox="0 0 720 222" role="img"></svg><div class="row">${range('trigger', 'Summarise when a request goes over', 50, 190, 150, 10)}${range('log', 'One log is', 1, 40, 15)}${range('keep', 'A summary keeps the rule', 50, 100, 80, 1)}</div><div class="row">${tickbox('files', 'Logs go to files')}${tickbox('clear', 'Old results are cleared')}${tickbox('pins', 'Rules are pinned')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = longRun({ log: v.log * 1000, trigger: v.trigger * 1000, files: v.files, clear: v.clear }), n = r.summaries;
      const most = 200000, x = i => left + wide * i / 1199, y = s => top + high * (1 - Math.min(s, most) / most);
      const line = r.sizes.map((s, i) => `${i ? 'L' : 'M'}${x(i).toFixed(1)} ${y(s).toFixed(1)}`).join('');
      $('svg', el).innerHTML = `${[0, 100000, 200000].map(t => `<path class="axis" d="M${left} ${y(t)}H${left + wide}"/><text x="${left - 8}" y="${y(t) + 5}" text-anchor="end">${k(t)}</text>`).join('')}<path class="curve" style="stroke-width:2" d="${line}"/><path class="hold" stroke-dasharray="6 6" d="M${left} ${y(v.trigger * 1000)}H${left + wide}"/>${[1, 400, 800, 1200].map(t => `<text x="${x(t - 1)}" y="212" text-anchor="${t == 1 ? 'start' : t == 1200 ? 'end' : 'middle'}">${t == 1 ? 'step 1' : t.toLocaleString('en')}</text>`).join('')}`;
      const alive = v.pins ? 100 : 100 * (v.keep / 100) ** n, pc = alive >= 99.95 ? '100%' : alive >= 10 ? `${Math.round(alive)}%` : alive >= 0.005 ? `${alive >= 1 ? Math.round(alive) : alive.toFixed(2)}%` : 'less than 0.01%';
      out('trigger', `${v.trigger},000 tokens`); out('log', `${v.log},000 tokens`); out('keep', `${v.keep}% of the time`); $('[data-k="keep"]', el).disabled = v.pins;
      const often = n > 600 ? ' That’s nearly every step, because what’s never cut is over the limit by itself.' : '';
      const text = `${n ? `${n.toLocaleString('en')} ${n == 1 ? 'summary' : 'summaries'}, the first at step ${r.first}.` : 'No summaries at all.'}${often} The job costs $${Math.round(r.cost)}. ${v.pins ? 'The rule is pinned, so it’s there to the end.' : `The chance that the rule is still there at the end: ${pc}.`}`;
      $('svg', el).setAttribute('aria-label', `The size of each request, over 1,200 steps. ${text}`);
      say(text);
    });
  },
});
