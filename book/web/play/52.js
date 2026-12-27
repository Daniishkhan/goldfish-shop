// Chapter 52: the gate that compares with the last release. 400 tasks with five tries each, as in tools/chapter_sums/52.py
const JANUARY_52 = [...Array(200).fill(.995), ...Array.from({ length: 200 }, (_, i) => .695 + .3 * (i + .5) / 200)];
function above52(line, middle, spread) {
  const z = (line - middle) / spread / Math.SQRT2, t = 1 / (1 + .5 * Math.abs(z));
  const tail = t * Math.exp(-z * z - 1.26551223 + t * (1.00002368 + t * (.37409196 + t * (.09678418 + t * (-.18628806 + t * (.27886807 + t * (-1.13520398 + t * (1.48851587 + t * (-.82215223 + t * .17087277)))))))));
  return (z >= 0 ? tail : 2 - tail) / 2;
}
// drop and line are in points. Gives the chance that no week is red, and the first week by which a red is likelier than not
function driftRun52({ drop, line, weeks, jan }) {
  const wrong = w => JANUARY_52.reduce((sum, p) => { const q = p - w * drop / 100; return sum + q * (1 - q); }, 0), wobble = (a, b) => 100 * Math.sqrt((wrong(a) + wrong(b)) / 5) / 400;
  let quiet = 1, week = null;
  for (let w = 1; w <= weeks; w++) {
    const far = jan ? w * drop : drop, from = jan ? 0 : w - 1;
    quiet *= 1 - above52(line, far, wobble(from, w));
    if (jan && w > 1) quiet *= 1 - (above52(line, drop, wobble(w - 1, w)));
    if (week == null && quiet < .49999) week = w;
  }
  return { quiet, week, start: 100 * JANUARY_52.reduce((a, b) => a + b) / 400 };
}

Object.assign(PLAY, {
  // Chapter 52: many steady checks, and all of them have to pass
  green_52(el) {
    panel(el, `<h3>How often is it green?</h3><p>Nothing has been changed. Teal is green, and orange is red over nothing.</p><div class="bars wide"><span>All must pass</span><i data-b="0"></i><output data-o="b0"></output></div><div class="row">${range('checks', 'Checks in the suite', 10, 500, 200, 10)}${range('miss', 'Each one goes wrong by chance', 1, 30, 5)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const green = (1 - v.miss / 1000) ** v.checks, pc = n => n > 0 && n < .01 ? 'under 1%' : `${Math.round(100 * n)}%`;
      $('[data-b="0"]', el).style.setProperty('--w', 100 * green + '%'); out('b0', pc(green)); out('checks', v.checks); out('miss', `${v.miss} in 1,000`);
      const five = Math.round(5 * (1 - green));
      say(green > .9 ? `It’s red over nothing about 1 time in ${Math.round(1 / (1 - green))}. People will still look when it is.` : five >= 5 ? 'It’s red nearly every time. People stop reading it.' : `It’s red over nothing about ${five < 1 ? 'once' : five == 1 ? 'once' : five == 2 ? 'twice' : five + ' times'} in five runs. By next month, people will skip it.`);
    });
  },
  // Chapter 52: a little worse each week, compared with last week, or with January as well
  drift_52(el) {
    const left = 46, wide = 650, top = 14, high = 200;
    panel(el, `<h3>A little worse each week</h3><p>The curve is the share of right answers. The orange line marks where the gate would block.</p><svg class="chart" viewBox="0 0 720 262" role="img"></svg><div class="row">${range('drop', 'Each release loses', 0, 30, 10)}${range('line', 'The gate blocks a drop of', 10, 60, 30, 5)}${range('weeks', 'Weekly releases', 1, 24, 12)}</div><div class="row">${tickbox('jan', 'Compare with January’s version as well')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const drop = v.drop / 10, line = v.line / 10, r = driftRun52({ drop, line, weeks: v.weeks, jan: v.jan }), pt = n => `${n} ${n == 1 ? 'point' : 'points'}`;
      const stop = v.jan && r.week ? r.week : v.weeks, x = w => left + wide * w / v.weeks, now = w => r.start - w * drop, low = Math.max(0, Math.min(70, 10 * Math.floor((now(v.weeks) - line) / 10))), y = s => top + high * (100 - s) / (100 - low);
      const steps = Array.from({ length: stop }, (_, i) => `H${x(i + 1)}V${y(now(i + 1))}`).join(''), bar = v.jan ? `M${left} ${y(r.start - line)}H${left + wide}` : Array.from({ length: v.weeks }, (_, i) => `M${x(i)} ${y(now(i) - line)}H${x(i + 1)}`).join('');
      $('svg', el).innerHTML = `<path class="axis" d="M${left} ${top}V${top + high}H${left + wide}"/>${[100, (100 + low) / 2, low].map(s => `<text x="${left - 8}" y="${y(s) + 5}" text-anchor="end">${s}</text>`).join('')}<path class="mark" fill="none" d="${bar}"/><path class="curve" d="M${left} ${y(r.start)}${steps}"/><circle class="dot" cx="${x(stop)}" cy="${y(now(stop))}" r="7"/><text x="${left}" y="246">January</text><text x="${left + wide}" y="246" text-anchor="end">week ${v.weeks}</text>`;
      $('svg', el).setAttribute('aria-label', `The share of right answers goes from ${r.start.toFixed(0)}% to ${now(stop).toFixed(0)}% by week ${stop}.`);
      out('drop', pt(drop)); out('line', pt(line)); out('weeks', v.weeks);
      const all = r.quiet > .995 ? 'practically always' : r.quiet < .005 ? 'practically never' : `${Math.round(100 * r.quiet)}% of the time`;
      say(!drop ? `Nothing gets worse. The gate stays green all the way ${all}.`
        : v.jan && r.week ? `By week ${r.week} it has most likely gone red, at ${now(r.week).toFixed(0)}% right. Customers still have the version before.`
        : `All ${v.weeks} releases are green ${all}, and ${r.start.toFixed(0)}% right has become ${now(v.weeks).toFixed(0)}%.${!v.jan && r.week ? ` Most likely it goes red once by week ${r.week}, and only that one release is stopped.` : ''}`);
    });
  },
});
