// Chapter 43: what a day of 2,000 declarations costs, for each finished one, in cents. The old model costs 15 cents a run and
// gets 95% of its tries accepted. The new one gets 95% of the simple ones, and `chance` of the mixed ones.
function workDay43({ price, mixed, chance, tries, clerk }) {
  const kind = (jobs, works, cents) => { let runs = 0, left = jobs; for (let i = 0; i < tries; i++) { runs += left; left -= left * works; } return { model: runs * cents, left }; };
  const each = parts => { const model = parts.reduce((s, p) => s + p.model, 0), left = parts.reduce((s, p) => s + p.left, 0); return { bill: model / (2000 - left), all: (model + left * clerk) / 2000, left }; };
  const hard = 2000 * mixed, easy = 2000 - hard, A = 0.95;
  return { old: each([kind(easy, A, 15), kind(hard, A, 15)]), fresh: each([kind(easy, A, price), kind(hard, chance, price)]), split: each([kind(easy, A, price), kind(hard, A, 15)]) };
}
// The time of the job at a certain place, when `slow` of 100 jobs take `long` seconds and the others 30
const place43 = ({ slow, long, p }) => p > 100 - slow ? long : 30;

Object.assign(PLAY, {
  // Chapter 43: a hundred runs in order, and what one percentile sees of them
  slow_43(el) {
    panel(el, `<h3>What does the percentile see?</h3><p>100 runs, the fastest first. Teal takes 30 seconds, and orange is slow. The percentile is the time of one of them.</p><div class="dots" role="img">${'<i></i>'.repeat(100)}</div><div class="row">${range('slow', 'Slow runs in 100', 0, 30, 10)}${range('long', 'A slow run takes', 60, 1200, 300, 30)}${range('p', 'Percentile', 50, 99, 95)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const got = place43(v), mean = (v.slow * v.long + (100 - v.slow) * 30) / 100, dots = $('.dots', el);
      [...dots.children].forEach((d, i) => { d.classList.toggle('lost', i >= 100 - v.slow); d.style.outline = i == v.p - 1 ? '3px solid var(--ink)' : ''; d.style.outlineOffset = '1px'; });
      dots.setAttribute('aria-label', `${100 - v.slow} runs take 30 seconds, and ${v.slow} take ${v.long}. The percentile is run number ${v.p}, which takes ${got}.`);
      out('slow', String(v.slow)); out('long', `${v.long}s`); out('p', `p${v.p}`);
      say(`p${v.p} is ${got} seconds, and the average is ${Math.round(mean)}. ${!v.slow ? 'No run is slow.' : got == 30 ? `The ${v.slow} slow ${v.slow == 1 ? 'run is' : 'runs are'} all above the line, so this percentile can’t see ${v.slow == 1 ? 'it' : 'them'}.` : 'This percentile sees the slow ones.'}`);
    });
  },
  // Chapter 43: when is the cheap model cheap?
  work_43(el) {
    const bars = [['old', 'Old model'], ['bill', 'New one, on the dashboard'], ['all', 'New one, with the clerks'], ['split', 'Each kind to its best model']], money = c => c >= 100 ? `$${(c / 100).toFixed(2)}` : `${c.toFixed(1)}c`;
    panel(el, `<h3>What does a finished declaration cost?</h3><p>2,000 a day. The old model costs 15 cents a run and gets 95% of its tries accepted. After the last try, a clerk does it.</p><div class="bars">${bars.map(([k, name]) => `<span>${name}</span><i data-b="${k}"></i><output data-o="b${k}"></output>`).join('')}</div><div class="row">${range('price', 'A run on the new model', 1, 15, 10)}${range('chance', 'It works on mixed ones', 5, 95, 10, 5)}${range('mixed', 'Mixed shipments', 0, 50, 10, 5)}</div><div class="row">${range('tries', 'Tries', 1, 6, 3)}${range('clerk', 'A clerk costs', 0, 15, 7.5, 0.5)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = workDay43({ price: v.price, mixed: v.mixed / 100, chance: v.chance / 100, tries: v.tries, clerk: v.clerk * 100 }), cost = { old: r.old.all, bill: r.fresh.bill, all: r.fresh.all, split: r.split.all }, most = Math.max(...Object.values(cost));
      for (const [k] of bars) { const b = $(`[data-b="${k}"]`, el); b.style.width = `${cost[k] / most * 100}%`; b.classList.toggle('hot', k == 'all'); out('b' + k, money(cost[k])); }
      out('price', `${v.price}c`); out('chance', `${v.chance}%`); out('mixed', `${v.mixed}%`); out('tries', String(v.tries)); out('clerk', `$${v.clerk.toFixed(2)}`);
      const left = Math.round(r.fresh.left), times = cost.all / cost.old;
      say(`${left ? `The new model leaves ${left} a day to the clerks.` : 'The new model leaves next to nothing to the clerks.'} With them, a declaration costs ${times > 1.05 ? `${times.toFixed(1)} times as much as on the old model` : times < 0.95 ? `${Math.round((1 - times) * 100)}% less than on the old model` : 'about the same as on the old model'}.`);
    });
  },
});
