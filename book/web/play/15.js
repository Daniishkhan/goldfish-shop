// Chapter 15: what one refund turns into when the model follows the error message, and what a month of them comes to.
// Amounts are in dollars. The model asks for the whole amount first, and then for as much as the message allows.
function splitRun({ owed, limit, perOrder, share, requests = 3600 }) {
  const calls = [];
  for (let left = owed, ask = owed; left > 0;) {
    if (ask > limit) { calls.push({ ask, paid: false }); if (perOrder) break; ask = Math.min(left, limit); continue; }
    calls.push({ ask, paid: true }); left -= ask; ask = Math.min(left, limit);
  }
  const paid = calls.reduce((sum, c) => sum + (c.paid ? c.ask : 0), 0), split = owed > limit && !perOrder;
  const months = split ? Math.round(requests * share / 100) : 0;
  return { calls, paid, split, months, money: months * owed };
}
// Chapter 15: a list that's cut. 90 tokens an order, $2 a million, and no cache
function cutRun({ orders, show, back, steps }) {
  const shown = Math.min(orders, show), tokens = shown * 90;
  return { shown, tokens, hidden: orders - shown, seen: back <= shown, exists: back <= orders, cost: tokens * steps * 2 / 1e6 };
}

Object.assign(PLAY, {
  cut(el) {
    const n = x => x.toLocaleString('en-GB'), bars = [['shown', 'Orders that the model sees'], ['hidden', 'Orders that it doesn’t']];
    panel(el, `<h3>What does the cut cost, and what does it hide?</h3><p>At 90 tokens for each order and $2 a million, without a cache.</p><div class="bars">${bars.map(([k, name]) => `<span>${name}</span><i data-b="${k}"${k == 'hidden' ? ' class="hot"' : ''}></i><output data-o="${k}"></output>`).join('')}</div><div class="row">${range('orders', 'Orders that the customer has', 10, 1900, 1900, 10)}${range('show', 'The tool shows at most', 10, 1900, 20, 10)}</div><div class="row">${range('back', 'They ask about an order this far back', 10, 1900, 140, 10)}${range('steps', 'Steps left in the chat', 1, 40, 10)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const back = Math.min(v.back, v.orders), r = cutRun({ ...v, back });
      for (const [k] of bars) { $(`[data-b="${k}"]`, el).style.width = 100 * r[k] / v.orders + '%'; out(k, n(r[k])); }
      out('orders', n(v.orders)); out('show', n(v.show)); out('back', n(back)); out('steps', String(v.steps));
      const cost = r.cost < 0.005 ? 'less than a cent' : `$${r.cost.toFixed(2)}`;
      say(`${n(r.tokens)} tokens, sent ${v.steps == 1 ? 'once' : `${v.steps} times`}: ${cost} for this chat. ${r.seen ? 'The order that they mean is on the list.' : `The order that they mean isn’t on the list. Without a note, the model says that it doesn’t exist.`}`);
    });
  },
  split(el) {
    const money = x => '$' + Math.round(x).toLocaleString('en-GB');
    panel(el, `<h3>How does the refund get paid?</h3><p>Each bar is a call to the tool. Orange was refused, and teal was paid. 3,600 requests a month are for this much.</p><div class="bars" data-calls></div><div class="row">${range('owed', 'The customer is owed', 50, 1000, 480, 10)}${range('limit', 'The limit is', 100, 500, 200, 50)}</div><div class="row">${range('share', 'The model splits this many', 0, 100, 25, 5)}${tickbox('perOrder', 'Count the limit on the order, and pass the rest to a person')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = splitRun(v);
      $('[data-calls]', el).innerHTML = r.calls.map((c, i) => `<span>Call ${i + 1}</span><i${c.paid ? '' : ' class="hot"'} style="width:${100 * c.ask / v.owed}%"></i><output>${money(c.ask)}</output>`).join('');
      out('owed', money(v.owed)); out('limit', money(v.limit)); out('share', v.share + '%'); $('[data-k="share"]', el).disabled = !r.split;
      const paid = r.calls.filter(c => c.paid).length;
      say(v.owed <= v.limit ? 'It’s within the limit, so one call pays it. No person has to look.'
        : v.perOrder ? `The first call is refused, and a person gets the request for ${money(v.owed)}. That’s 3,600 requests, or ${(3600 * 5 / 60).toLocaleString('en-GB')} hours a month at five minutes each.`
        : `${paid} calls pay ${money(v.owed)}, and each is within the limit. ${r.months ? `If the model does this with ${v.share}% of 3,600 requests, that’s ${money(r.money)} a month that no person approved.` : 'If the model never does this, no money gets past the limit.'}`);
    });
  },
});
