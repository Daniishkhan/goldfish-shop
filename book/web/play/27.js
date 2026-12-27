// Chapter 27: a step that charges a card and then asks. Every answer runs the step again from its top, and the payment
// service forgets a key some hours after it first saw it. The same rules as Card in the chapter's programs.
function askedAndCharged({ wait, keeps, questions, row }) {
  const runs = Array.from({ length: questions + 1 }, (_, i) => i * wait), charged = [];
  let seen = null;
  for (const now of runs) {
    if (row && charged.length) continue; // our own table has the result, so it doesn't call the payment service
    if (seen == null || now - seen >= keeps) { charged.push(now); seen = now; }
  }
  return { runs, charged };
}

Object.assign(PLAY, {
  // Chapter 27: how long a key is remembered, against how long people take
  wait(el) {
    const left = 20, wide = 680, long = h => h < 100 ? `${h} hours` : `${Math.round(h / 2.4) / 10} days`;
    panel(el, `<h3>How often is the card charged?</h3><p>The step charges $640 and then asks. Each block is a run of the step from its top: orange if the card is charged, teal if it isn’t. The line underneath is how long the key is remembered.</p><svg class="chart" viewBox="0 0 720 130" role="img"></svg><div class="row">${range('wait', 'Each answer takes', 1, 168, 69)}${range('keeps', 'The key is remembered for', 1, 336, 24)}${range('questions', 'Questions in the step', 1, 4, 1)}</div><div class="row">${tickbox('row', 'Save the charge in our own table')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = askedAndCharged(v), last = Math.max(...r.runs, 24), step = [6, 12, 24, 48, 96, 168].find(s => last / s <= 7) || 168, end = Math.ceil(last * 1.04 / step) * step, x = h => left + wide * Math.min(h, end) / end;
      const ticks = Array.from({ length: Math.round(end / step) + 1 }, (_, i) => i * step);
      $('svg', el).innerHTML = `<path class="axis" d="M${left} 96H${left + wide}"/>${ticks.map(t => `<path class="axis" d="M${x(t)} 96v6"/><text x="${t == end ? 718 : t ? x(t) : left}" y="121" text-anchor="${t == end ? 'end' : t ? 'middle' : 'start'}">${t}h</text>`).join('')}${r.charged.map(t => `<path class="hold" d="M${x(t)} 74H${x(t + v.keeps)}${t + v.keeps <= end ? 'm0 -5v10' : ''}"/>`).join('')}${r.runs.map(t => `<rect x="${x(t) - 6}" y="24" width="12" height="34" rx="4" class="${r.charged.includes(t) ? 'dotty' : 'col'}"/>`).join('')}`;
      $('svg', el).setAttribute('aria-label', `The step runs at ${r.runs.map(t => `${t} hours`).join(', ')}. The card is charged at ${r.charged.map(t => `${t} hours`).join(', ')}.`);
      out('wait', long(v.wait)); out('keeps', long(v.keeps)); out('questions', String(v.questions));
      const n = r.charged.length;
      say(`The step runs ${r.runs.length} times, and the customer pays ${n == 1 ? 'once' : n == 2 ? 'twice' : `${n} times`}: $${(n * 640).toLocaleString('en-US')}. ${v.row ? 'Your own table doesn’t forget, so it doesn’t matter how long people take.' : n > 1 ? (v.wait < v.keeps ? 'Each answer came in time, but together they took longer than the key.' : 'The key was gone when the answer came.') : 'The key held this time.'}`);
    });
  },
});
