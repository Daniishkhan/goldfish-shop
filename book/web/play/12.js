// Chapter 12: what one claim costs, in dollars. The prices are the chapter's: $2 and $10 a million, 0.1 to read from the
// cache, 1.25 to write to it for five minutes and 2 for an hour, and half of everything in a batch.
function claimBill({ steps = 50, start = 10000, writes = 300, adds = 700, cache = true, gap = 0, kept = 5, batch = false }) {
  const b = { fresh: 0, again: 0, output: 0 }, half = batch ? 0.5 : 1, write = !cache ? 2 : kept == 60 ? 4 : 2.5;
  for (let step = 0; step < steps; step++) {
    const sent = start + (writes + adds) * step, before = step ? sent - writes - adds : 0;
    b.fresh += (sent - before) * write * half / 1e6;
    b.again += before * (cache && gap < kept ? 0.2 : write) * half / 1e6;
    b.output += writes * 10 * half / 1e6;
  }
  return { ...b, total: b.fresh + b.again + b.output };
}

const usd12 = x => '$' + x.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 }), whole12 = x => '$' + Math.round(x).toLocaleString('en-US'), n12 = x => x.toLocaleString('en-US');
const bars12 = names => `<div class="bars">${names.map((name, i) => `<span>${name}</span><i data-b="${i}"></i><output data-o="b${i}"></output>`).join('')}</div>`;

Object.assign(PLAY, {
  // Chapter 12: which part of the bill grows
  history(el) {
    panel(el, `<h3>What does one claim cost?</h3><p>Orange is what you pay for text that was sent before.</p>${bars12(['Sent for the first time', 'Sent again', 'Written by the model'])}<div class="row">${range('steps', 'Steps', 1, 200, 50)}${range('adds', 'A tool gives back', 0, 5000, 700, 100)}${range('writes', 'The model writes', 50, 2000, 300, 50)}</div><div class="row">${tickbox('cache', 'The history is read from the cache', true)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const b = claimBill(v), parts = [b.fresh, b.again, b.output], top = Math.max(...parts);
      parts.forEach((p, i) => { const bar = $(`[data-b="${i}"]`, el); bar.style.width = 100 * p / top + '%'; bar.classList.toggle('hot', i == 1); out('b' + i, usd12(p)); });
      out('steps', v.steps); out('adds', n12(v.adds) + ' tokens'); out('writes', n12(v.writes) + ' tokens');
      const other = claimBill({ ...v, cache: !v.cache }).total;
      say(`${usd12(b.total)} a claim. ${Math.round(100 * b.again / b.total)}% of that is for text that was sent before. ${v.cache ? 'Without' : 'With'} the cache it would be ${usd12(other)}.`);
    });
  },
  // Chapter 12: two discounts, and the time between two steps
  night(el) {
    panel(el, `<h3>1,000 claims in a night</h3><p>50 steps for each claim. Orange means that the cache is gone before the next step.</p>${bars12(['This night', 'Ordinary calls, kept for 5 minutes', 'No discount at all'])}<div class="row">${range('gap', 'Between two steps', 1, 90, 10)}</div><div class="row">${tickbox('batch', 'By batch, at half price', true)}${tickbox('cache', 'With a cache', true)}${tickbox('hour', 'Keep it for an hour, at a higher price')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const kept = v.hour ? 60 : 5, tonight = 1000 * claimBill({ cache: v.cache, gap: v.gap, kept, batch: v.batch }).total, best = 1000 * claimBill({}).total, none = 1000 * claimBill({ cache: false }).total, gone = v.cache && v.gap >= kept;
      [tonight, best, none].forEach((p, i) => { const bar = $(`[data-b="${i}"]`, el); bar.style.width = 100 * p / Math.max(tonight, none) + '%'; out('b' + i, whole12(p)); });
      $('[data-b="0"]', el).classList.toggle('hot', gone); $('[data-k="hour"]', el).disabled = !v.cache;
      out('gap', v.gap + (v.gap == 1 ? ' minute' : ' minutes'));
      const hours = Math.round(49 * v.gap / 60);
      say(`${!v.cache ? `Every step pays for the whole history${v.batch ? ', at half price' : ''}.` : gone ? 'Every step writes the whole history again, and none of it is ever read.' : 'Every step finds the history in the cache.'} That’s ${whole12(tonight)} a night, and the last step starts after ${hours < 1 ? 'less than an hour' : hours == 1 ? 'about an hour' : `about ${hours} hours`}.`);
    });
  },
});
