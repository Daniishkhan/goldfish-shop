// Chapter 42: how often a question is overtaken. Somebody else has to get a number and commit while it's being saved.
function overtakenShare({ slow, gap, locked }) {
  return locked ? 0 : 1 - Math.exp(-slow / 1000 / gap);
}

// Chapter 42: what a page gets when it comes back, and how many two-hour runs lose their viewer
function comeBack({ away, keep, rate }) {
  const missed = Math.round(away * rate);
  return { missed, whole: missed <= keep };
}
const losesViewer = (hours, every) => 1 - (1 - 1 / every) ** (hours * 60);

Object.assign(PLAY, {
  // Chapter 42: 100 runs that each ask one question, and the ones whose question is lost
  overtaken(el) {
    const shown = 200, runs = 400, pc = n => `${(100 * n).toFixed(1).replace(/\.0$/, '')}%`;
    panel(el, `<h3>Who gets overtaken?</h3><p>Each square is two of the week’s 400 runs, and each run asks one question. In the orange ones, the page never sees it.</p><div class="dots" role="img">${'<i></i>'.repeat(shown)}</div><div class="row">${range('slow', 'Saving a question takes longer by', 0, 500, 50, 10)}${range('gap', 'Others save an event every', 0.5, 10, 2.5, 0.5)}</div><div class="row">${tickbox('locked', 'The number is counted inside the transaction')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const share = overtakenShare(v), lost = Math.round(runs * share), orange = Math.round(shown * share), events = 7200 / v.gap * runs;
      $$('.dots i', el).forEach((dot, i) => dot.classList.toggle('lost', i < orange));
      $('.dots', el).setAttribute('aria-label', `${lost} of ${runs} questions are lost.`);
      out('slow', `${v.slow} ms`); out('gap', `${v.gap}s`);
      const ok = 100 * (1 - lost / events);
      say(v.locked ? 'Nobody can overtake, because the next number isn’t given out until this event can be seen.'
        : !lost ? 'Hardly any question is lost. That’s the pilot, and it’s why nobody noticed.'
        : `${lost} of 400 questions a week are lost (${pc(share)}). The dashboard says that ${(Math.floor(ok * 1000) / 1000).toFixed(3)}% of events were delivered.`);
    });
  },
  // Chapter 42: how long was the page away, and does the table still have what it missed?
  away(el) {
    const time = m => m < 60 ? `${m} min` : `${Math.floor(m / 60)}h${m % 60 ? ` ${m % 60}` : ''}`;
    panel(el, `<h3>The page comes back</h3><div class="bars"><span>Events that it missed</span><i data-b="missed"></i><output data-o="missed"></output><span>Events that you keep</span><i data-b="keep"></i><output data-o="kept"></output></div><div class="row">${range('away', 'It was away for', 1, 120, 4)}${range('keep', 'The table keeps the newest', 0, 3000, 2000, 100)}</div><div class="row">${range('hours', 'A run takes', 1, 12, 2)}${range('every', 'A connection drops once in', 10, 600, 100, 10)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const { missed, whole } = comeBack({ away: v.away, keep: v.keep, rate: 24 }), most = Math.max(missed, v.keep, 1);
      for (const [k, n] of [['missed', missed], ['keep', v.keep]]) $(`[data-b="${k}"]`, el).style.width = `${100 * n / most}%`;
      $('[data-b="missed"]', el).classList.toggle('hot', !whole);
      out('missed', missed.toLocaleString('en')); out('kept', v.keep.toLocaleString('en'));
      out('away', time(v.away)); out('keep', v.keep.toLocaleString('en')); out('hours', `${v.hours}h`); out('every', time(v.every));
      say(`${whole ? `It gets all ${missed.toLocaleString('en')} events, in order, as if it had never been away.` : v.keep ? `It missed ${missed.toLocaleString('en')} and you have ${v.keep.toLocaleString('en')}. So it can’t have the whole list any more.` : 'You kept nothing, so everything that it missed is gone.'} ${Math.round(100 * losesViewer(v.hours, v.every))}% of runs lose their viewer at least once.`);
    });
  },
});
