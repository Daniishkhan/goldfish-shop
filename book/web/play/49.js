// Chapter 49: each version's share of right endings, among those who are owed a refund and those who aren't.
// The sums are the ones in the chapter's programs.
const VERSIONS_49 = { before: [.88, .80], after: [.76, .98], nothing: [0, 1] };
function mixScore(name, owed) {
  const [yes, no] = VERSIONS_49[name];
  return owed * yes + (1 - owed) * no;
}
function partsScore(found, used, luck) {
  return { right: found * used + (1 - found) * luck, search: (1 - found) * (1 - luck), model: found * (1 - used) };
}

Object.assign(PLAY, {
  // Chapter 49: the same two versions, and only the mix of customers changes
  mix_49(el) {
    const bars = [['before', 'Before'], ['after', 'After'], ['nothing', 'Does nothing']];
    panel(el, `<h3>Who’s in the test?</h3><p>The two versions from the program, and an agent that does nothing. Only the mix of customers changes. The eval had 50 in 100, and the shop has 90.</p><div class="bars">${bars.map(([id, name]) => `<span>${name}</span><i data-b="${id}"></i><output data-o="b${id}"></output>`).join('')}</div><div class="row">${range('owed', 'Customers who are owed a refund', 0, 100, 50, 5)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const score = Object.fromEntries(bars.map(([id]) => [id, mixScore(id, v.owed / 100)])), gap = Math.round(1000 * (score.after - score.before)) / 10;
      for (const [id] of bars) { $(`[data-b="${id}"]`, el).style.width = 100 * score[id] + '%'; out('b' + id, `${Math.round(100 * score[id])}%`); }
      out('owed', v.owed + ' in 100');
      say(`${gap ? `The new prompt looks ${Math.abs(gap)} ${Math.abs(gap) == 1 ? 'point' : 'points'} ${gap > 0 ? 'better' : 'worse'}.` : 'The two look exactly the same.'} Nothing about either version has changed.`);
    });
  },
  // Chapter 49: which part is worth working on?
  ceiling_49(el) {
    const bars = [['right', 'Right'], ['search', 'Lost by the search'], ['model', 'Lost by the model']];
    panel(el, `<h3>Which part would you fix?</h3><p>Of 100 customers who are owed a refund. An agent that pays without the page is guessing, and some of its guesses are right.</p><div class="bars">${bars.map(([id, name]) => `<span>${name}</span><i data-b="${id}"></i><output data-o="b${id}"></output>`).join('')}</div><div class="row">${range('found', 'The page is found', 0, 100, 80, 5)}${range('used', 'And used correctly', 0, 100, 95, 5)}${range('luck', 'Paid without the page', 0, 100, 0, 10)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const f = v.found / 100, u = v.used / 100, g = v.luck / 100, now = partsScore(f, u, g), pc = n => `${Math.round(100 * n)}%`;
      for (const [id] of bars) { $(`[data-b="${id}"]`, el).style.width = 100 * now[id] + '%'; out('b' + id, pc(now[id])); }
      out('found', v.found + '%'); out('used', v.used + '%'); out('luck', v.luck + '%');
      say(`A perfect model would take this to ${pc(partsScore(f, 1, g).right)}, and a perfect search to ${pc(partsScore(1, u, g).right)}.${g && f < 1 ? ` ${Math.round(100 * (1 - f) * g)} in 100 are paid by luck, and customers who aren’t owed anything are paid the same way.` : ''}`);
    });
  },
});
