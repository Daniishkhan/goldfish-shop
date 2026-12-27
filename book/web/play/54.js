// Chapter 54: what a million tickets cost, in dollars. up is the share that's passed up, small how many times cheaper the small model is, and big the big model's price in cents
function cascadeBill(up, small, big) {
  const all = big * 1e4, first = all / small, second = up * all;
  return { all, first, second, both: first + second, stops: 1 - 1 / small };
}
// One rare queue among the others: what the average says, and how many tickets of each go astray in a month
function rareQueue(share, found, others) {
  return { average: share * found + (1 - share) * others, lost: 1e6 * share * (1 - found), astray: 1e6 * (1 - share) * (1 - others) };
}

Object.assign(PLAY, {
  // Chapter 54: small first, big second. At which share does it stop paying?
  cascade_54(el) {
    const bars = ['Big model only', 'Small first'], money = n => '$' + (Math.round(n / 10) * 10).toLocaleString('en');
    panel(el, `<h3>What does passing up cost?</h3><p>The bill for a million tickets.</p><div class="bars">${bars.map((name, i) => `<span>${name}</span><i data-b="${i}"></i><output data-o="b${i}"></output>`).join('')}</div><div class="row">${range('up', 'Passed up', 0, 100, 26)}${range('small', 'The small model is cheaper by', 2, 50, 20)}${range('big', 'The big model, for each ticket', 1, 40, 20)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const { all, first, second, both, stops } = cascadeBill(v.up / 100, v.small, v.big / 10), most = Math.max(all, both);
      [all, both].forEach((n, i) => { $(`[data-b="${i}"]`, el).style.setProperty('--w', 100 * n / most + '%'); out('b' + i, money(n)); });
      out('up', v.up + '%'); out('small', v.small + ' times'); out('big', (v.big / 10).toFixed(1) + '¢');
      say(`${money(first)} for the small model and ${money(second)} for the big one. ` + (both > all ? `That’s ${money(both - all)} more than the big one alone.` : `That saves ${money(all - both)} a month.`) + ` It stops paying when more than ${Math.floor(100 * stops)}% are passed up.`);
    });
  },
  // Chapter 54: a rare queue can vanish, and the average hardly moves
  rare_54(el) {
    const bars = ['The average', 'The rare queue'], pc = n => `${(100 * n).toFixed(1).replace(/\.0$/, '')}%`, count = n => (Math.round(n / 100) * 100).toLocaleString('en');
    panel(el, `<h3>What does the average hide?</h3><p>How many tickets are sorted right, out of a million. Orange is the rest.</p><div class="bars wide">${bars.map((name, i) => `<span>${name}</span><i data-b="${i}"></i><output data-o="b${i}"></output>`).join('')}</div><div class="row">${range('share', 'Fraud’s share of the tickets', 0.5, 20, 2.5, 0.5)}${range('found', 'Fraud sorted right', 0, 100, 32)}${range('others', 'The other five, sorted right', 90, 100, 98)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const { average, lost, astray } = rareQueue(v.share / 100, v.found / 100, v.others / 100);
      [average, v.found / 100].forEach((n, i) => { $(`[data-b="${i}"]`, el).style.setProperty('--w', 100 * n + '%'); out('b' + i, pc(n)); });
      out('share', v.share + '%'); out('found', v.found + '%'); out('others', v.others + '%');
      say(`The report says ${pc(average)}. Behind it, ${count(lost)} fraud reports go astray, and ${count(astray)} other tickets. If every fraud report were lost, it would still say ${pc(rareQueue(v.share / 100, 0, v.others / 100).average)}.`);
    });
  },
});
