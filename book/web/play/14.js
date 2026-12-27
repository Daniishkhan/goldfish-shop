// Chapter 14: what each round of tries adds, if some jobs can't be done and the check misses some of the wrong ones.
// Whole jobs, rounded in every round, the way the chapter's program does it.
function tickRun({ tries, hard, right, miss }) {
  const even = x => { const f = Math.floor(x), d = x - f; return Math.abs(d - 0.5) < 1e-9 ? f + f % 2 : Math.round(x); }; // Python's round
  let can = 1000 - hard * 10, cannot = hard * 10; const rounds = [];
  for (let n = 0; n < tries; n++) {
    const good = even(can * right / 100), slip = even((can - good) * miss / 100), hopeless = even(cannot * miss / 100);
    can -= good + slip; cannot -= hopeless; rounds.push([good, slip + hopeless]);
  }
  const sum = i => rounds.reduce((a, r) => a + r[i], 0);
  return { rounds, right: sum(0), wrong: sum(1), red: can + cannot };
}

Object.assign(PLAY, {
  // Chapter 14: more tries, and what the extra ticks are worth
  ticks(el) {
    const bars = [['right', 'Right, with a tick'], ['wrong', 'Wrong, with a tick'], ['red', 'Still red']], n = x => x.toLocaleString('en-GB');
    panel(el, `<h3>What does one more try add?</h3><p>1,000 jobs. The report counts every tick, right or wrong.</p><div class="bars">${bars.map(([k, name]) => `<span>${name}</span><i data-b="${k}"${k == 'wrong' ? ' class="hot"' : ''}></i><output data-o="${k}"></output>`).join('')}</div><div class="row">${range('tries', 'Tries for each job', 1, 10, 3)}${range('miss', 'Wrong jobs that the check misses', 0, 50, 20)}</div><div class="row">${range('hard', 'Jobs that the model can’t do', 0, 60, 25, 5)}${range('can', 'It gets the others right', 50, 100, 90, 5)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = tickRun({ tries: v.tries, hard: v.hard, right: v.can, miss: v.miss }), [good, bad] = r.rounds.at(-1), green = r.right + r.wrong;
      bars.forEach(([k]) => { $(`[data-b="${k}"]`, el).style.width = r[k] / 10 + '%'; out(k, n(r[k])); });
      out('tries', String(v.tries)); out('miss', v.miss + '%'); out('hard', v.hard + '%'); out('can', v.can + '%');
      say(`The report says that ${n(green)} of 1,000 have moved.${r.wrong ? ` ${n(r.wrong)} of those are wrong.` : ' All of them are right.'} ${v.tries == 1 ? 'That’s with one try and no loop.' : `The last round added ${n(good)} right and ${n(bad)} wrong.`}`);
    });
  },
});
