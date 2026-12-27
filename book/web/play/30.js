// Chapter 30: a job of n steps loses its server after `at` of them. What does the next server do again?
function replayRun({ steps, secs, at, history }) {
  const again = history ? 0 : Math.min(at, steps);
  return { again, wasted: again * secs, total: (steps + again) * secs, replay: history ? Math.min(at, steps) * 0.005 : 0 };
}
// Chapter 30: one activity is tried until the books are back, `left` seconds from now. The waits are 1, 2, 4 seconds and
// so on, up to 100, and each try takes the model six seconds.
function triesFor(left) {
  let n = 1;
  for (let t = 0, wait = 1; t < left; wait = Math.min(wait * 2, 100)) { t += wait + 6; n++; }
  return n;
}
function decideRun({ minutes, rate, agree, own }) {
  const jobs = minutes * rate; let calls = 0;
  for (let i = 0; i < jobs; i++) calls += own ? 1 : triesFor(minutes * 60 - i * 60 / rate);
  return { jobs, calls, wrong: own ? 0 : Math.round(jobs * (100 - agree) / 100) };
}

Object.assign(PLAY, {
  // Chapter 30: what a crash costs, with a history and without one
  replay(el) {
    const long = s => s < 1 ? `${Math.max(1, Math.round(s * 1000))} ms` : s < 120 ? `${Math.round(s)} seconds` : s < 7200 ? `${Math.round(s / 60)} minutes` : `${(s / 3600).toFixed(1)} hours`;
    panel(el, `<h3>The server dies. What’s done again?</h3><p>Teal is work that counts. Orange is work that’s paid for a second time.</p><div class="bars"><span>The job itself</span><i data-b="job"></i><output data-o="job"></output><span>Done again</span><i data-b="again" class="hot"></i><output data-o="again"></output></div><div class="row">${range('steps', 'Model calls in the job', 5, 300, 300, 5)}${range('secs', 'Each takes', 1, 30, 6)}${range('at', 'The server dies after', 0, 100, 100, 5)}</div><div class="row">${tickbox('history', 'Results are written down')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const done = Math.round(v.steps * v.at / 100), r = replayRun({ steps: v.steps, secs: v.secs, at: done, history: v.history }), all = v.steps * v.secs;
      $('[data-b="job"]', el).style.setProperty('--w', '100%'); $('[data-b="again"]', el).style.setProperty('--w', 100 * r.wasted / all + '%');
      out('job', long(all)); out('again', r.wasted ? long(r.wasted) : 'nothing'); out('steps', v.steps); out('secs', v.secs + 's'); out('at', `${done} calls`);
      say(!done ? 'It died before the first answer came back, so there’s nothing to lose.' : v.history ? `The next server reads ${done} answers from the table, which takes about ${long(r.replay)}, and carries on. No model is asked twice.` : `The next server starts at the top, and pays for ${done} calls a second time. That’s ${long(r.wasted)}.`);
    });
  },
  // Chapter 30: the books are down, and one activity chooses, pays and books
  decide(el) {
    const num = n => n.toLocaleString('en-US');
    panel(el, `<h3>The books are down. What do the customers get?</h3><p>Everyone is paid once. Teal: the bank, the books and the letter agree. Orange: they don’t.</p><div class="bars wide"><span>Complaints</span><i data-b="ok"></i><output data-o="ok"></output></div><div class="row">${range('minutes', 'The books are down for', 10, 180, 60, 10)}${range('rate', 'Complaints a minute', 5, 60, 20, 5)}${range('agree', 'Two readings agree', 0, 100, 60, 5)}</div><div class="row">${tickbox('own', 'The choice has a line of its own')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = decideRun(v), good = r.jobs - r.wrong;
      $('[data-b="ok"]', el).style.setProperty('--w', 100 * good / r.jobs + '%');
      out('ok', `${num(good)} of ${num(r.jobs)}`); out('minutes', v.minutes + ' min'); out('rate', v.rate); out('agree', v.agree + '%');
      say(v.own ? `${num(r.jobs)} complaints, ${num(r.calls)} model calls, and every letter is right. Only the booking was tried again.` : `${r.wrong ? `${num(r.wrong)} customers have one amount in the bank and another in the letter.` : 'Every letter is right, because the model never changes its mind.'} The model was called ${num(r.calls)} times to make ${num(r.jobs)} choices.`);
    });
  },
});
