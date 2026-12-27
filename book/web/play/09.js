// Chapter 9: what a repair loop does to the answers that fail a check. Some are slips, which a second look can put right.
// The rest have no right answer on the page. Each repair fails as often as the first try did.
function repairRun({ fail, lost, repairs, out }) {
  const all = 10000, failed = all * fail / 100, noAnswer = failed * lost / 100, left = (fail / 100) ** repairs;
  const madeUp = out ? 0 : noAnswer * (1 - left), fixed = (failed - noAnswer) * (1 - left), once = all - failed;
  return { once, fixed, madeUp, person: all - once - fixed - madeUp };
}

Object.assign(PLAY, {
  repairs(el) {
    const bars = ['Valid, says the report', 'Right'], n = x => x < 0.5 ? (x < 0.05 ? '0' : '<1') : Number(x.toPrecision(x < 1000 ? 3 : 2)).toLocaleString('en');
    panel(el, `<h3>Where do the failures go?</h3><p>10,000 invoices a day. The bars show only the ones that failed a check the first time. Teal is yes, and orange is no.</p><div class="bars wide">${bars.map((name, i) => `<span>${name}</span><i data-b="${i}"></i><output data-o="b${i}"></output>`).join('')}</div><div class="row">${range('fail', 'Fail a check the first time', 1, 20, 4)}${range('lost', 'Of those, not on the page or wrong on it', 0, 100, 35, 5)}${range('repairs', 'Repairs allowed', 0, 5, 2)}</div><div class="row">${tickbox('out', 'It may answer null, or stand by its answer')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = repairRun(v), failed = 100 * v.fail, valid = (10000 - r.person) / 100, hours = r.person * 3 / 60;
      [r.fixed + r.madeUp, r.fixed].forEach((x, i) => { $(`[data-b="${i}"]`, el).style.setProperty('--w', 100 * x / failed + '%'); out('b' + i, n(x)); });
      out('fail', v.fail + '%'); out('lost', v.lost + '%'); out('repairs', v.repairs);
      const people = `People spend ${hours < 1 ? 'less than an hour' : hours < 1.5 ? 'about an hour' : `about ${Math.round(hours)} hours`} a day on the rest.`;
      say(!v.repairs ? `Without repairs, every failure goes to a person. ${people}`
        : v.out ? `Nothing has to be made up, as long as the model takes the way out. ${people}`
        : r.madeUp < 0.5 ? `The report says ${valid.toFixed(2)}% valid. Every failure was a slip, so repairing them is safe. ${people}`
        : `The report says ${valid.toFixed(2)}% valid. ${n(r.madeUp)} of those answers are made up, which is ${n(r.madeUp * 20)} in 20 working days. ${people}`);
    });
  },
});
