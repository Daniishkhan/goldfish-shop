// Chapter 35: how often a case changes between the reading and the click. Changes come at random, one every "every" minutes
// on average. The sum is the one in tools/chapter_sums/35.py.
function staleYes({ open, every, day }) {
  const changed = 1 - Math.exp(-open / every);
  return { changed, unread: day * changed, reads: 1 / (1 - changed) };
}

Object.assign(PLAY, {
  // Chapter 35: a yes that doesn't say to what, and one that does
  stale(el) {
    const steps = [5, 10, 20, 30, 60, 120, 240, 480, 1440], word = m => m < 60 ? `${m} minutes` : m == 60 ? 'hour' : m == 1440 ? 'day' : `${m / 60} hours`;
    const bars = ['Still the same', 'Changed'], pc = n => { const p = 100 * n; return p > 0 && p < .1 ? 'under 0.1%' : p < 100 && p > 99.9 ? 'over 99.9%' : `${p.toFixed(1).replace(/\.0$/, '')}%`; };
    panel(el, `<h3>What was the yes for?</h3><p>Whether the case is still the one on the page when the person presses Approve.</p><div class="bars">${bars.map((name, i) => `<span>${name}</span><i data-b="${i}"${i ? ' class="hot"' : ''}></i><output data-o="b${i}"></output>`).join('')}</div><div class="row">${range('open', 'The page is open for', 1, 120, 12)}${range('every', 'A case changes once every', 0, steps.length - 1, 6)}${range('day', 'Approvals a day', 100, 5000, 2000, 100)}</div><div class="row">${tickbox('says', 'The yes says what the person saw')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = staleYes({ open: v.open, every: steps[v.every], day: v.day }), n = Math.round(r.unread).toLocaleString('en');
      [1 - r.changed, r.changed].forEach((s, i) => { $(`[data-b="${i}"]`, el).style.width = 100 * s + '%'; out('b' + i, pc(s)); });
      out('open', `${v.open} min`); out('every', word(steps[v.every])); out('day', v.day.toLocaleString('en'));
      const reads = r.reads < 9.95 ? r.reads.toFixed(1).replace(/\.0$/, '') : Math.round(r.reads).toLocaleString('en');
      say(!v.says ? `${n} approvals a day are for something that no person has read, and every one looks fine in the log.`
        : r.reads < 1.5 ? `${n} answers a day are refused, and those people read the case again. None goes through unread.`
        : `None goes through unread. But a case has to be read ${reads} times on average before a yes counts. ${r.reads >= 3 ? 'Freeze it while it’s being read.' : ''}`);
    });
  },
});
