// Chapter 23: how many summaries go out with a source missing, if a counter says when all the readers are done.
// The slowest reader is missing as soon as one of the others was counted twice.
const earlyShare = ({ readers, twice }) => 1 - (1 - twice / 100) ** (readers - 1);
// The nth order (from 0) in which these can finish
function nthOrder(names, n) {
  const left = [...names], order = [];
  while (left.length) { let size = 1; for (let i = 2; i < left.length; i++) size *= i; order.push(left.splice(Math.floor(n / size), 1)[0]); n %= size; }
  return order;
}
const lastSaid = (order, says) => order.reduce((debt, s) => says[s] ?? debt, null);

Object.assign(PLAY, {
  // Chapter 23: count the readers, or look who's there
  counted(el) {
    panel(el, `<h3>“All readers finished”</h3><p>The reviews of one night. Orange went out with a source missing.</p><div class="bars"><span>Complete</span><i data-b="good"></i><output data-o="good"></output><span>Incomplete</span><i data-b="early" class="hot"></i><output data-o="early"></output></div><div class="row">${range('readers', 'Readers for each review', 2, 12, 5)}${range('twice', 'Readers that are run twice', 0, 20, 4)}${range('reviews', 'Reviews a night', 100, 5000, 2000, 100)}</div><div class="row">${tickbox('look', 'Don’t count, look who’s missing')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const share = v.look ? 0 : earlyShare(v), early = Math.round(v.reviews * share), big = n => n.toLocaleString('en');
      for (const [k, n] of [['good', v.reviews - early], ['early', early]]) { $(`[data-b="${k}"]`, el).style.width = `${100 * n / v.reviews}%`; out(k, big(n)); }
      out('readers', v.readers); out('twice', `${v.twice}%`); out('reviews', big(v.reviews));
      say(v.look ? 'A repeat lands in the same place, so it changes nothing. Every summary waits for its slowest reader.'
        : early ? `${big(early)} summaries say “${v.readers} of ${v.readers}”, and the slowest reader isn’t in them. That’s ${Math.round(share * 100)}% of the night, and there’s no error to tell you.`
        : 'As long as no reader is run twice, the counter is right. That’s why it passes its tests.');
    });
  },
  // Chapter 23: all 120 orders in which five readers can finish
  orders(el) {
    const says = { accounts: 41, owners: null, news: 14, contracts: 44, court: null }, names = Object.keys(says);
    panel(el, `<h3>Who finished last?</h3><p>The same five answers, in each of the 120 orders.</p><div class="row">${range('n', 'Order number', 1, 120, 1)}</div><p><b>They finish:</b> <output data-o="order"></output></p><p class="say" role="status"></p>`, (v, out, say) => {
      const order = nthOrder(names, v.n - 1), debt = lastSaid(order, says), who = names.find(s => says[s] == debt);
      out('n', v.n); out('order', order.map(s => says[s] == null ? s : `${s} (${says[s]})`).join(', '));
      say(`If the last one wins, the summary says $${debt} million, from the ${who}. If the state keeps what each source said, it says $41 million, from the accounts, and that the others disagree.`);
    });
  },
});
