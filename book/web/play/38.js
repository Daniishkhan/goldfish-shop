// Chapter 38: how big the event history gets, in KB. The same sum as history_run in tools/chapter_sums/38.py.
function historyRun({ steps, inOne = 1, kb = 20, pointer = false }) {
  const points = [[0, 0]]; let size = 0, talk = kb;
  for (let start = 0; start < steps; start += inOne) {
    const done = Math.min(inOne, steps - start);
    size += pointer ? 0.2 : talk + kb * done;
    talk += kb * done; points.push([start + done, size]);
    if (size > 50 * 1024) return { size, points, stopped: start + done };
  }
  return { size, points, stopped: null };
}
// Tries that nobody stops: a new one starts at each time limit, and goes on from the last saved step
function triesRun(takes, limit) {
  const starts = []; for (let at = 0; at < takes; at += limit) starts.push(at);
  return { starts, paid: starts.reduce((n, at) => n + (takes - at) * 2, 0) };
}

Object.assign(PLAY, {
  history(el) {
    const left = 56, wide = 644, top = 16, high = 190;
    panel(el, `<h3>How big does the history get?</h3><p>The line is the size of the event history, step by step. The dashed ones are Temporal’s: a warning at 10 MB, and the end at 50.</p><svg class="chart" viewBox="0 0 720 242" role="img"></svg><div class="row">${range('steps', 'The claim takes', 10, 150, 100, 5)}${range('kb', 'Each step adds', 2, 60, 20, 2)}${range('inOne', 'Steps in one activity', 1, 50, 1)}</div><div class="row">${tickbox('pointer', 'Each step is saved in a table, and the history gets a pointer')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = historyRun(v), most = 60, mb = r.size / 1024, x = n => left + wide * n / 150, y = m => top + high * (1 - Math.min(m, most) / most);
      const line = r.points.map(([n, s], i) => `${i ? 'L' : 'M'}${x(n).toFixed(1)} ${y(s / 1024).toFixed(1)}`).join('');
      $('svg', el).innerHTML = `${[0, 10, 50].map(m => `<path class="${m ? 'hold' : 'axis'}"${m ? ' stroke-dasharray="6 6"' : ''} d="M${left} ${y(m)}H${left + wide}"/><text x="${left - 8}" y="${y(m) + 5}" text-anchor="end">${m} MB</text>`).join('')}<path class="curve" d="${line}"/>${[1, 50, 100, 150].map(n => `<text x="${x(n)}" y="230" text-anchor="${n == 1 ? 'start' : n == 150 ? 'end' : 'middle'}">${n == 1 ? 'step 1' : n}</text>`).join('')}`;
      out('steps', `${v.steps} steps`); out('kb', `${v.kb} KB`); out('inOne', `${v.inOne}`);
      const lost = v.pointer ? 0 : Math.min(v.inOne, v.steps) - 1, size = mb < 0.1 ? 'less than 0.1 MB' : `${mb.toFixed(1)} MB`;
      const crash = lost ? `A crash loses up to ${lost} finished ${lost == 1 ? 'step' : 'steps'}.` : 'A crash loses no finished step.';
      const text = `${r.stopped ? `At step ${r.stopped} the history passes 50 MB, and the job is stopped.` : `All ${v.steps} steps get done, and the history is ${size}${mb > 10 ? ', which is past the warning' : ''}.`} ${crash}`;
      $('svg', el).setAttribute('aria-label', `The size of the event history over the steps of one claim. ${text}`);
      say(text);
    });
  },
  tries(el) {
    panel(el, `<h3>How many tries are at work on one claim?</h3><p>Each bar is a try, and the axis is time. A new one starts when the limit runs out, and here the old ones are never stopped.</p><svg class="chart" viewBox="0 0 720 236" role="img"></svg><div class="row">${range('takes', 'A hard claim takes', 10, 120, 50, 5)}${range('limit', 'Time limit on one try', 15, 120, 30, 5)}${range('hard', 'Hard claims in a day', 1, 50, 10)}</div><div class="row">${tickbox('value', 'The bank is given the amount that was approved')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = triesRun(v.takes, v.limit), n = r.starts.length, left = 70, wide = 630, x = m => left + wide * m / 120, tall = 25;
      $('svg', el).innerHTML = `${[0, 30, 60, 90, 120].map(m => `<path class="axis" d="M${x(m)} 8V208"/><text x="${x(m)}" y="228" text-anchor="${m == 120 ? 'end' : m ? 'middle' : 'start'}">${m} min</text>`).join('')}${r.starts.map((at, i) => `<path class="${i ? 'hold' : 'curve'}" style="stroke-width:${tall - 13}" d="M${x(at)} ${20 + i * tall}H${x(v.takes)}"/><text x="${left - 10}" y="${25 + i * tall}" text-anchor="end">try ${i + 1}</text>`).join('')}`;
      out('takes', `${v.takes} minutes`); out('limit', `${v.limit} minutes`); out('hard', v.hard);
      const wrong = n > 1 && !v.value ? Math.round(v.hard / 2 * 22) : 0, extra = r.paid - v.takes * 2;
      const text = n == 1 ? 'One try, and it’s done before the limit. Nothing is paid for twice.' : `${n} tries end at the same time, and ${extra} steps are paid for again. ${wrong ? `If a late try changes the amount half the time, that’s ${wrong} payments a month that weren’t approved.` : 'The bank still pays what the manager saw.'}`;
      $('svg', el).setAttribute('aria-label', `The tries at one claim, over time. ${text}`);
      say(text);
    });
  },
});
