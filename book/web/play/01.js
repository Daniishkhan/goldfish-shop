// Chapter 1: the share of jobs that come out right. A step is right at once, or it's caught and the second try is right.
function jobOdds({ steps, right, caught }) {
  return (right + (1 - right) * caught * right) ** steps;
}

Object.assign(PLAY, {
  // Chapter 1: a day's 40 jobs, and how many of them come out wrong
  job_odds(el) {
    const day = 40;
    panel(el, `<h3>A day of 40 jobs</h3><p>Teal came out right. Orange is a customer with the wrong result.</p><div class="dots" role="img">${'<i></i>'.repeat(day)}</div><div class="row">${range('steps', 'Steps that the model decides', 1, 100, 30)}${range('right', 'Steps that it gets right', 95, 99.9, 99, 0.1)}${range('caught', 'Mistakes that a check catches', 0, 95, 0, 5)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const share = jobOdds({ steps: v.steps, right: v.right / 100, caught: v.caught / 100 }), wrong = day * (1 - share), whole = Math.round(wrong);
      const pc = share > 0.995 ? (share * 100).toFixed(1) : Math.round(share * 100);
      const dots = $('.dots', el); [...dots.children].forEach((d, i) => d.classList.toggle('lost', i >= day - whole)); dots.setAttribute('aria-label', `${day - whole} of ${day} jobs come out right, and ${whole} come out wrong`);
      out('steps', String(v.steps)); out('right', `${v.right.toFixed(1)}%`); out('caught', `${v.caught}%`);
      say(`${pc}% of the jobs come out right. On an average day that’s ${wrong.toFixed(1)} wrong, out of 40.${share >= 0.95 ? ' You’ve reached 95%.' : ''}`);
    });
  },
});
