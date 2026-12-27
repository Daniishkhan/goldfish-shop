// Chapter 47: how far off a difference between two prompts can be. A task's gain has two parts: how much the prompts
// really differ on it (.0664, a variance), and the model's own unsteadiness (.152 for one try). Together they give the
// chapter's two margins, 9.2 points with one try at 100 tasks and 5.6 with ten.
const gainSpread = tries => Math.sqrt(.0664 + .152 / tries);
const byTask = (tasks, tries) => 196 * gainSpread(tries) / Math.sqrt(tasks);
const byTry = (tasks, tries) => 196 * Math.sqrt((.8 * .2 + .84 * .16) / (tasks * tries));
function noticed(points, tasks, tries) {
  const z = points / 100 * Math.sqrt(tasks) / gainSpread(tries) - 1.96, t = 1 / (1 + .2316419 * Math.abs(z));
  const tail = Math.exp(-z * z / 2) / Math.sqrt(2 * Math.PI) * t * (.31938153 + t * (-.356563782 + t * (1.781477937 + t * (-1.821255978 + t * 1.330274429))));
  return z > 0 ? 1 - tail : tail;
}
const tasksFor = (points, tries) => (2.8016 * gainSpread(tries) / (points / 100)) ** 2;

Object.assign(PLAY, {
  // Chapter 47: the same runs, counted as tries and counted as tasks
  tries_47(el) {
    const left = 20, wide = 680, low = -16, high = 24, x = p => left + wide * (Math.min(high, Math.max(low, p)) - low) / (high - low), sign = n => { const s = Math.abs(n).toFixed(1); return s == '0.0' ? '0' : (n < 0 ? '−' : '+') + s; };
    panel(el, `<h3>Tries or tasks?</h3><p>The new prompt did 4 points better. Each bar is the range that the real difference is in, if you believe the sum. The line is 0.</p><svg class="chart" viewBox="0 0 720 196" role="img"></svg><div class="row">${range('tasks', 'Tasks', 20, 1000, 100, 20)}${range('tries', 'Tries at each', 1, 50, 10)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const rows = [['Counting tries', byTry(v.tasks, v.tries), 'dotty'], ['Counting tasks', byTask(v.tasks, v.tries), 'col']], real = rows.map(r => r[1] < 4);
      $('svg', el).innerHTML = `${rows.map(([name, m, kind], i) => `<text x="${left}" y="${20 + i * 74}" class="who">${name}: ${sign(4 - m)} to ${sign(4 + m)}</text><rect x="${x(4 - m)}" y="${30 + i * 74}" width="${x(4 + m) - x(4 - m)}" height="26" rx="4" class="${kind}"/><path class="hold" d="M${x(0)} ${26 + i * 74}v34"/>`).join('')}<path class="hold" d="M${x(0)} 152v8"/><path class="axis" d="M${left} 160H${left + wide}"/>${[-10, 0, 10, 20].map(p => `<text x="${x(p)}" y="184" text-anchor="middle">${p < 0 ? '−10' : p ? '+' + p : 0}</text>`).join('')}`;
      const text = rows.map(([name, m]) => `${name}, it’s from ${sign(4 - m)} to ${sign(4 + m)}.`).join(' ');
      $('svg', el).setAttribute('aria-label', text); out('tasks', v.tasks.toLocaleString('en')); out('tries', v.tries);
      say(`${(2 * v.tasks * v.tries).toLocaleString('en')} runs cost $${Math.round(.2 * v.tasks * v.tries).toLocaleString('en')}. ${real[1] ? 'Counting tasks, 0 is outside the range, so you can say that it’s better.' : real[0] ? 'Counting tries says that it’s better. Counting tasks says that you can’t tell yet.' : 'Either way, you can’t tell yet.'}`);
    });
  },
  // Chapter 47: how many tasks, before you begin
  plan_47(el) {
    panel(el, `<h3>How many before you begin?</h3><p>Say that the new prompt really is better, by this much. How often would your eval notice? Orange is how often you’d be told “can’t tell”.</p><div class="bars wide"><span>Noticed</span><i data-b="0"></i><output data-o="b0"></output></div><div class="row">${range('points', 'It’s better by', 1, 15, 4)}${range('tasks', 'Tasks', 50, 2000, 100, 50)}${range('tries', 'Tries at each', 1, 20, 10)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const p = noticed(v.points, v.tasks, v.tries), need = tasksFor(v.points, v.tries), about = +need.toPrecision(2);
      $('[data-b="0"]', el).style.setProperty('--w', 100 * p + '%'); out('b0', `${Math.min(99, Math.round(100 * p))}%`);
      out('points', v.points + (v.points == 1 ? ' point' : ' points')); out('tasks', v.tasks.toLocaleString('en')); out('tries', v.tries);
      say(`To notice it four times in five, you need about ${about.toLocaleString('en')} tasks. ${need <= v.tasks * 1.005 ? 'You have enough.' : `Writing those takes ${Math.round(about / 2).toLocaleString('en')} hours, at half an hour each.`}`);
    });
  },
});
