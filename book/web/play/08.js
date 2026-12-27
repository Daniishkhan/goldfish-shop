// Chapter 8: what a test can see. Cases drawn by lot can turn up a kind that the prompt gets wrong, and complaints can't.
// "kind" is its share of all requests. 30% of requests should get a yes, and every complaint should have got a no.
function lotTest({ lot, complaints, kind }) {
  const all = lot + complaints;
  return { found: 1 - (1 - kind) ** lot, lazy: all ? (complaints + lot * 0.7) / all : 0 };
}

Object.assign(PLAY, {
  // Chapter 8: where the cases come from, and whether they could have shown the mistake
  cases_by_lot(el) {
    const bars = ['The chance that the test shows it', 'What a program that always says no gets wrong'], pc = n => (n > 0.99 && n < 1 ? 'over 99%' : `${Math.round(n * 100)}%`);
    panel(el, `<h3>Could your test have seen it?</h3><p>The prompt gets one kind of request wrong. It starts as the airline’s test: 40 complaints, and none by lot. More teal is a better test.</p><div class="bars wide">${bars.map((name, i) => `<span>${name}</span><i data-b="${i}"></i><output data-o="b${i}"></output>`).join('')}</div><div class="row">${range('complaints', 'Cases from the complaints', 0, 200, 40, 5)}${range('lot', 'Cases drawn by lot', 0, 200, 0, 5)}${range('kind', 'Requests of that kind', 0.5, 20, 6, 0.5)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = lotTest({ lot: v.lot, complaints: v.complaints, kind: v.kind / 100 }), share = [r.found, v.lot || v.complaints ? 1 - r.lazy : 0];
      share.forEach((s, i) => { $(`[data-b="${i}"]`, el).style.setProperty('--w', s * 100 + '%'); out('b' + i, pc(s)); });
      out('lot', String(v.lot)); out('complaints', String(v.complaints)); out('kind', v.kind + '%');
      say(!v.lot && !v.complaints ? 'There are no cases at all, so there’s nothing to see.'
        : !v.lot ? 'Every case is a complaint about money that was paid. However many you add, this test can’t show a wrong no.'
        : `With ${v.lot} drawn by lot, the chance that at least one is of that kind is ${pc(r.found)}.${r.found < 0.95 ? ` For 95%, you’d need ${Math.ceil(Math.log(0.05) / Math.log(1 - v.kind / 100))}.` : ''}`);
    });
  },
});
