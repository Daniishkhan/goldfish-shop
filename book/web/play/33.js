// Chapter 33: the bank's queue in a rush. The rules are the ones in the chapter's program: the oldest request first, a report
// takes 30 minutes, and the work stops when the promise is over. With `refuse`, a request is only begun if 45 minutes are left.
// It gives the number of reports finished, stopped and refused in each of the first 24 hours, and the minutes that were thrown away.
function rushRun({ perHour, workers, promise, refuse, hours = 24, takes = 30, room = 45 }) {
  const free = Array(workers).fill(0), all = Array.from({ length: hours }, () => ({ finished: 0, stopped: 0, refused: 0, lost: 0 }));
  for (let n = 0; n * 60 / perHour < hours * 60; n++) {
    const asked = n * 60 / perHour;
    let k = 0; for (let i = 1; i < workers; i++) if (free[i] < free[k]) k = i; // the worker who's free first
    const start = Math.max(asked, free[k]), late = start > asked + promise - (refuse ? room : 0) + 1e-9;
    const end = late ? start : Math.min(start + takes, asked + promise), how = late ? 'refused' : end - start >= takes - 1e-6 ? 'finished' : 'stopped';
    free[k] = end;
    const hour = all[Math.floor(end / 60 + 1e-9)]; if (!hour) continue;
    hour[how]++; if (how == 'stopped') hour.lost += end - start;
  }
  return all;
}

Object.assign(PLAY, {
  // Chapter 33: ask for more than the workers can do, with and without the limit on the queue
  rush(el) {
    const left = 44, wide = 660, base = 190, high = 150;
    panel(el, `<h3>A rush, hour by hour</h3><p>Teal reports are finished. Orange ones are begun, paid for and stopped.</p><svg class="chart" viewBox="0 0 720 246" role="img"></svg><div class="row">${range('perHour', 'Requests an hour', 60, 240, 144, 6)}${range('workers', 'Agents at once', 30, 120, 60, 6)}</div><div class="row">${range('promise', 'Promised within', 60, 240, 120, 15)}${tickbox('refuse', 'Never begin with less than 45 minutes left')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = rushRun(v), can = v.workers * 2, last = r.at(-1), top = Math.max(...r.map(h => h.finished + h.stopped), 60), step = wide / 24, y = n => high * n / top;
      $('svg', el).innerHTML = `<path class="axis" d="M${left} ${base}H${left + wide}"/><text x="${left - 6}" y="${base + 5}" text-anchor="end">0</text><text x="${left - 6}" y="${base - high + 5}" text-anchor="end">${top}</text>${r.map((h, i) => `${h.finished ? `<rect x="${left + i * step + 3}" y="${base - y(h.finished)}" width="${step - 6}" height="${y(h.finished)}" rx="2" class="col"/>` : ''}${h.stopped ? `<rect x="${left + i * step + 3}" y="${base - y(h.finished + h.stopped)}" width="${step - 6}" height="${y(h.stopped)}" rx="2" class="dotty"/>` : ''}`).join('')}${[1, 6, 12, 18, 24].map(n => `<text x="${left + (n - .5) * step}" y="${base + 26}" text-anchor="middle">${n}</text>`).join('')}<text x="${left + wide}" y="${base + 50}" text-anchor="end">hours since the rush began</text>`;
      const gone = r.findIndex((h, i) => i > 1 && h.stopped > h.finished), sum = k => r.reduce((a, h) => a + h[k], 0);
      $('svg', el).setAttribute('aria-label', `In 24 hours, ${sum('finished')} reports are finished, ${sum('stopped')} are stopped and ${sum('refused')} are refused. In the last hour, ${last.finished} are finished and ${last.stopped} stopped.`);
      out('perHour', v.perHour); out('workers', v.workers); out('promise', v.promise >= 120 && v.promise % 60 == 0 ? `${v.promise / 60} hours` : `${v.promise} min`);
      say(v.perHour <= can ? `${v.workers} agents can write ${can} an hour, so there’s no queue, and every report is finished.`
        : v.refuse ? `${v.workers} agents write ${can} an hour, and they go on doing that all day. ${sum('refused') ? `By the last hour, ${last.refused} an hour are told no, and it costs nothing.` : 'Within these 24 hours the queue doesn’t get long enough to refuse a request.'}`
        : gone < 0 ? `More is asked for than the ${can} an hour that can be done. So the queue grows, but in 24 hours it doesn’t get long enough to do harm. It would if the rush went on.`
        : `It goes well for ${gone} hours. In the last hour, ${last.finished ? `only ${last.finished} reports are` : 'not one report is'} finished and ${last.stopped} are stopped, after ${Math.round(last.lost / last.stopped * 10) / 10} of their 30 minutes. At $3 a report, that’s $${Math.round(last.lost / 30 * 3)} an hour for nothing.`);
    });
  },
});
