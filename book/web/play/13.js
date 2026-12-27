// Chapter 13: 400 jobs in a night, 5 cents a step. GOOD says how many of the 380 good jobs take how many steps,
// the same as in exercise 1 and in tools/chapter_sums/13.py. The other 20 can't be solved, and use all that they get.
const GOOD_STEPS = { 5: 57, 8: 98, 11: 97, 14: 51, 18: 42, 24: 25, 33: 8, 45: 2 };
function limitNight(limit) {
  let cut = 0, good = 0;
  for (const [steps, jobs] of Object.entries(GOOD_STEPS)) { const cost = steps * 5; if (cost > limit) cut += jobs; good += jobs * Math.min(cost, limit); }
  return { cut, good, hopeless: 20 * limit };
}
// The same night with a queue and helpers. All in cents. A good job finishes at its first try, and needs 60 cents.
function nightBill({ limit, tries, helpers, shared }) {
  const job = shared ? limit : limit * tries * (1 + helpers);
  return { runs: tries * (1 + helpers), job, hopeless: 20 * job, good: 380 * 60 };
}

Object.assign(PLAY, {
  // Chapter 13: one limit has to be high enough for the good jobs, and every hopeless one uses all of it
  run_limit(el) {
    const usd = c => `$${(c / 100).toFixed(c < 1000 ? 2 : 0)}`;
    panel(el, `<h3>Where do you put the limit?</h3><p>380 of tonight’s jobs can be solved, in 12 steps on average. The other 20 can’t.</p><div class="bars"><span>Good jobs cut off</span><i class="hot" data-b="cut"></i><output data-o="cut"></output><span>Paid for the good jobs</span><i data-b="good"></i><output data-o="good"></output><span>Paid for the hopeless ones</span><i class="hot" data-b="hopeless"></i><output data-o="hopeless"></output></div><div class="row">${range('limit', 'The most that a run may cost', 25, 600, 200, 5)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = limitNight(v.limit), bar = (k, share) => $(`[data-b="${k}"]`, el).style.width = `${Math.min(100, share)}%`;
      bar('cut', 100 * r.cut / 380); bar('good', r.good / 250); bar('hopeless', r.hopeless / 250);
      out('limit', usd(v.limit)); out('cut', `${r.cut} of 380`); out('good', usd(r.good)); out('hopeless', usd(r.hopeless));
      const steps = `${v.limit / 5} steps`;
      say(r.cut > 30 ? `${steps}. ${r.cut} jobs that could have been solved are cut off, and you’ve paid for each of them.` : r.cut ? `${steps}. ${r.cut} good jobs are cut off, and the 20 hopeless ones cost ${usd(r.hopeless)}.` : `${steps}. Every good job gets to its end. Going higher only makes the hopeless ones dearer: they cost ${usd(r.hopeless)} now.`);
    });
  },
  // Chapter 13: the limit is for a run. What does a job cost?
  night_bill(el) {
    const usd = c => c % 100 && c < 10000 ? `$${(c / 100).toFixed(2)}` : `$${Math.round(c / 100).toLocaleString('en-GB')}`;
    panel(el, `<h3>What a limit on the run does to the bill</h3><p>380 good jobs, and 20 that can’t be solved.</p><div class="bars"><span>The 380 good jobs</span><i data-b="good"></i><output data-o="good"></output><span>The 20 hopeless ones</span><i class="hot" data-b="hopeless"></i><output data-o="hopeless"></output></div><div class="row">${range('limit', 'The limit', 100, 500, 200, 50)}${range('tries', 'Tries from the queue', 1, 5, 3)}${range('helpers', 'Helpers in each run', 0, 8, 4)}</div><div class="row">${tickbox('shared', 'One budget for the whole job')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = nightBill(v), all = r.good + r.hopeless, top = Math.max(r.good, r.hopeless);
      for (const k of ['good', 'hopeless']) { $(`[data-b="${k}"]`, el).style.width = `${100 * r[k] / top}%`; out(k, usd(r[k])); }
      out('limit', usd(v.limit)); out('tries', String(v.tries)); out('helpers', String(v.helpers));
      say(`${v.shared ? `However many runs it starts, a job costs ${usd(r.job)} at most.` : r.runs == 1 ? `One run for each job, so a job costs ${usd(r.job)} at most.` : `${r.runs} runs at ${usd(v.limit)}: a hopeless job can cost ${usd(r.job)}, and no run went over its limit.`} The hopeless 5% are ${Math.round(100 * r.hopeless / all)}% of the bill.`);
    });
  },
});
