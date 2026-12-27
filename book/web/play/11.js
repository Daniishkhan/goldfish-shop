// Chapter 11: a question that has to be thought about, with a limit on each call. The sums are the chapter's: 80 tokens a
// second, 200 tokens of answer after the thinking, and a try that's cut off has cost the whole limit.
function limitRun({ needs, limit, tries }) {
  const whole = needs + 200, fits = whole <= limit, paid = fits ? whole : limit * tries;
  return { whole, fits, paid, started: !fits && limit > needs, seconds: paid / 80, without: whole / 80 };
}
// One day of 40,000 questions in two lanes. "hard" is the share that needs thinking, and the other two are the shares that
// the router puts in the wrong lane. A day in dollars, and the share of answers that are right.
function lanesDay({ hard, lost, slowed }) {
  const cost = (a, b, thinks) => (6000 * a + (thinks + 200) * b) / 1e6, day = 40000, h = day * hard, e = day - h;
  const small = cost(.2, 1, 0), easy = cost(2, 10, 100), slow = cost(2, 10, 1500), sort = day * 70 / 1e6;
  const right = e * 860 / 900 + h * (lost * .6 + (1 - lost) * .8);
  return {
    dollars: e * (slowed * easy + (1 - slowed) * small) + h * (lost * small + (1 - lost) * slow) + sort, right: right / day,
    one: e * easy + h * slow, oneRight: (e * 860 / 900 + h * .8) / day, wrong: h * lost * .2,
    sorted: 1 - (h * lost + e * slowed) / day, lazy: 1 - hard,
  };
}

Object.assign(PLAY, {
  // Chapter 11: what a limit on each call does to one question
  limit(el) {
    const bars = ['With the limit', 'Without it'], secs = n => `${Math.ceil(n - .5)}s`;
    panel(el, `<h3>How long, and is there an answer?</h3><p>Teal is a wait that ends in an answer. Orange is a wait that doesn’t.</p><div class="bars">${bars.map((name, i) => `<span>${name}</span><i data-b="${i}"></i><output data-o="b${i}"></output>`).join('')}</div><div class="row">${range('needs', 'Thinking it needs', 0, 10000, 4000, 200)}${range('limit', 'A call may take', 5, 130, 20, 5)}${range('tries', 'Tries', 1, 5, 3)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = limitRun({ needs: v.needs, limit: v.limit * 80, tries: v.tries }), most = Math.max(r.seconds, r.without);
      [r.seconds, r.without].forEach((n, i) => { const bar = $(`[data-b="${i}"]`, el), good = i || r.fits; bar.style.width = 100 * n / most + '%'; bar.classList.toggle('hot', !good); out('b' + i, secs(n)); });
      out('needs', v.needs.toLocaleString('en') + ' tokens'); out('limit', secs(v.limit)); out('tries', v.tries);
      const paid = r.paid.toLocaleString('en');
      say(r.fits ? `The answer is whole after ${secs(r.seconds)}. The limit is never reached.`
        : `After ${secs(r.seconds)} and ${paid} tokens there’s ${r.started ? 'half an answer' : 'not one word of the answer'}. Without the limit, a whole one takes ${secs(r.without)} and ${r.whole.toLocaleString('en')} tokens.`);
    });
  },
  // Chapter 11: the router's two mistakes, and a router that sends everything to the fast lane
  lanes(el) {
    const bars = ['Router is right', '“Always fast” is', 'Answers right'], pc = n => `${(100 * n).toFixed(1).replace(/\.0$/, '')}%`, cash = n => '$' + Math.round(n).toLocaleString('en');
    panel(el, `<h3>How good is the router?</h3><p>The first bar is what a colleague would report. The second is a “router” that sends everything to the fast lane. The third is what the customers get.</p><div class="bars wide">${bars.map((name, i) => `<span>${name}</span><i data-b="${i}"></i><output data-o="b${i}"></output>`).join('')}</div><div class="row">${range('hard', 'Hard questions', 1, 50, 10)}${range('lost', 'Hard ones sent to the fast lane', 0, 100, 5, 5)}${range('slowed', 'Easy ones sent to the slow lane', 0, 100, 5, 5)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = lanesDay({ hard: v.hard / 100, lost: v.lost / 100, slowed: v.slowed / 100 });
      [r.sorted, r.lazy, r.right].forEach((n, i) => { $(`[data-b="${i}"]`, el).style.setProperty('--w', 100 * n + '%'); out('b' + i, pc(n)); });
      out('hard', v.hard + '%'); out('lost', v.lost + '%'); out('slowed', v.slowed + '%');
      const lost = Math.round(r.wrong), gap = Math.round(r.one - r.dollars);
      say(`A day costs ${cash(r.dollars)}. One model at medium costs ${cash(r.one)}${gap < 0 ? ', so the router costs more than it saves' : ''}. ${lost ? `Because of the hard questions in the fast lane, ${lost.toLocaleString('en')} more ${lost == 1 ? 'customer is' : 'customers are'} told something wrong each day.` : 'No hard question gets lost.'}`);
    });
  },
});
