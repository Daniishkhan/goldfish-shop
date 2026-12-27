// Chapter 37: how many open jobs the fix has reached. The rules are the ones in tools/chapter_sums/37.py: on the day of the
// deploy the open jobs are spread evenly over their weeks, and a job starts a new history `every` weeks (0 is never).
function fixReach({ lasts, every, started = 300, share = 0.03 }) {
  const open = lasts * started, last = every ? every * Math.floor((lasts - 1) / every) : 0;
  const weeks = Array.from({ length: Math.min(lasts, 26) + 1 }, (_, w) => {
    let old = 0; // jobs in their week `age` that are still open w weeks later, and haven't started a new history since
    for (let age = 0; age + w < lasts; age++) if (!every || Math.floor((age + w) / every) == Math.floor(age / every)) old += started;
    return { old, open };
  });
  return { open, weeks, harmed: open * share * (lasts - last) / lasts };
}

// How big the largest history gets, in MB, and how many there are. Each call is given `start` KB and all that was added since.
function historySize({ calls, grows, start, every }) {
  const n = every ? Math.min(every, calls) : calls;
  return { mb: (start * n + grows * n * (n + 1) / 2) / 1000, runs: Math.ceil(calls / n) };
}

Object.assign(PLAY, {
  reach_37(el) {
    const left = 80, wide = 620, top = 20, high = 190;
    panel(el, `<h3>How many running jobs have the fix?</h3><p>Each column is a week after the deploy. Orange jobs still do it the old way. 300 jobs start each week.</p><svg class="chart" viewBox="0 0 720 262" role="img"></svg><div class="row">${range('lasts', 'A job lasts', 1, 26, 8)}${tickbox('renews', 'Jobs start a new history')}${range('every', 'Every', 1, 12, 4)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = fixReach({ lasts: v.lasts, every: v.renews ? v.every : 0 }), n = r.weeks.length, step = wide / n, w = Math.max(6, step - 6), weeks = k => `${k} week${k == 1 ? '' : 's'}`;
      const cols = r.weeks.map((k, i) => { const bad = high * k.old / r.open, x = left + i * step + 3; return `<rect x="${x}" y="${top}" width="${w}" height="${high - bad}" class="col"/><rect x="${x}" y="${top + high - bad}" width="${w}" height="${bad}" class="dotty"/>`; }).join('');
      const every = Math.ceil(n / 9), ticks = r.weeks.map((_, i) => i % every ? '' : `<text x="${left + i * step + 3 + w / 2}" y="${top + high + 24}" text-anchor="middle">${i}</text>`).join('');
      $('svg', el).innerHTML = `${cols}<text x="70" y="${top + 12}" text-anchor="end">${r.open.toLocaleString('en')}</text><text x="70" y="${top + high}" text-anchor="end">0</text>${ticks}<text x="${left}" y="256">weeks after the deploy</text>`;
      const half = r.weeks.findIndex(k => k.old <= r.open / 2);
      $('svg', el).setAttribute('aria-label', `${r.open} open jobs on the day of the deploy, all on the old way. Half of the open jobs have the fix after ${weeks(half)}.`);
      out('lasts', weeks(v.lasts)); out('every', weeks(v.every)); $('[data-k="every"]', el).disabled = !v.renews;
      const people = Math.round(r.harmed + 1e-9);
      say(`${r.open.toLocaleString('en')} jobs are open on the day of the deploy. If 3 in 100 of those members cancel, ${people == 0 ? 'every one of them is asked in time' : `about ${people} ${people == 1 ? 'is' : 'are'} never asked`}.`);
    });
  },
  book_37(el) {
    panel(el, `<h3>How big does one history get?</h3><p>Each call is given the whole conversation, and the history keeps what it was given.</p><div class="bars"><span>The largest history</span><i data-b="0"></i><output data-o="b0"></output><span>The warning</span><i data-b="1"></i><output data-o="b1"></output><span>The end</span><i data-b="2"></i><output data-o="b2"></output></div><div class="row">${range('calls', 'Model calls in the job', 50, 1000, 300, 50)}${range('grows', 'Each one adds', 1, 20, 2)}</div><div class="row">${tickbox('renews', 'Start a new history')}${range('every', 'Every', 10, 200, 50, 10)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = historySize({ calls: v.calls, grows: v.grows, start: v.renews ? 40 : 0, every: v.renews ? v.every : 0 }), most = Math.max(60, r.mb), mb = n => `${n >= 100 ? Math.round(n).toLocaleString('en') : n.toFixed(1).replace(/\.0$/, '')} MB`;
      [r.mb, 10, 50].forEach((n, i) => { const bar = $(`[data-b="${i}"]`, el); bar.style.width = 100 * n / most + '%'; out('b' + i, mb(n)); });
      $('[data-b="0"]', el).classList.toggle('hot', r.mb >= 10);
      out('calls', v.calls); out('grows', `${v.grows} KB`); out('every', `${v.every} calls`); $('[data-k="every"]', el).disabled = !v.renews;
      say(r.mb >= 50 ? `One history would need ${mb(r.mb)}, so Temporal ends the job before call ${v.calls}.`
        : `${r.mb >= 10 ? 'It gets through, with a warning' : 'It gets through'}: ${mb(r.mb)} at most${r.runs > 1 ? `, in ${r.runs} histories. That’s ${r.runs - 1} summar${r.runs == 2 ? 'y' : 'ies'}, of 40 KB each` : ''}.`);
    });
  },
});
