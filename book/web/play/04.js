// Chapter 4: how much "it" takes from each word. The scores are the ones that the chapter's head would give.
function lookShares({ party, action, mask }) {
  const label = { tenant: [1, 0], paid: [0, 1], late: [0, 1], so: [0, 0], it: [0, 0], owes: [0, 1], bank: [1, 0] };
  const all = Object.entries(label).map(([word, [p, a]], i) => [word, mask && i > 4 ? -Infinity : party * p + action * a]);
  const e = all.map(([, s]) => Math.exp(s)), sum = e.reduce((a, b) => a + b);
  return all.map(([word], i) => [word, e[i] / sum]);
}

// Chapter 4: lawyers take turns, ten questions each. Each card keeps the contracts that were used last.
function notesRun({ lawyers, pages, cards, sticky }) {
  const contract = pages * 625 * 131072, room = Math.floor(56e9 / contract), kept = Array.from({ length: cards }, () => []);
  let read = 0;
  for (let round = 0; round < 10; round++) for (let who = 0; who < lawyers; who++) {
    const card = kept[(sticky ? who : round + who) % cards], at = card.indexOf(who);
    if (at >= 0) card.splice(at, 1); else { read++; if (card.length == room) card.shift(); }
    card.push(who);
  }
  return { room, read, questions: lawyers * 10, gb: contract / 1e9, seconds: pages * 625 / 10000 };
}

Object.assign(PLAY, {
  // Chapter 4: change what "it" asks for
  look(el) {
    const names = ['tenant', 'paid', 'late', 'so', 'it', 'owes', 'bank'], pc = n => `${Math.round(n * 100)}%`;
    panel(el, `<h3>What does “it” look at?</h3><p>The tenant paid late, so <b>it</b> owes the bank a fee.</p><div class="bars">${names.map((n, i) => `<span>${n}</span><i data-b="${i}"></i><output data-o="b${i}"></output>`).join('')}</div><div class="row">${range('party', '“It” asks for a party', 0, 8, 5)}${range('action', '“It” asks for an action', 0, 8, 0)}</div><div class="row">${tickbox('mask', 'Hide the words that come later', true)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const all = lookShares(v), top = [...all].sort((a, b) => b[1] - a[1]);
      all.forEach(([, s], i) => { const b = $(`[data-b="${i}"]`, el); b.style.width = s * 100 + '%'; b.classList.toggle('hot', i > 4); out('b' + i, pc(s)); });
      out('party', v.party); out('action', v.action);
      const later = all[5][1] + all[6][1];
      say(!v.party && !v.action ? 'It asks for nothing, so every word that it can see counts the same. That’s the average again.'
        : `It takes most from “${top[0][0]}”: ${pc(top[0][1])}.${top[1][1] > .3 ? ` “${top[1][0]}” is close behind, with ${pc(top[1][1])}.` : ''}${later > .02 ? ` And ${pc(later)} comes from words that it shouldn’t have seen yet.` : ''}`);
    });
  },
  // Chapter 4: how many lawyers fit, and what one too many does
  notes(el) {
    const n1 = n => `${Math.round(n * 10) / 10}`, bars = ['A card’s room in use', 'Questions that wait for a reading'];
    panel(el, `<h3>One lawyer too many</h3><p>The lawyers take turns and ask ten questions each. A card has 56 GB for notes and reads 10,000 tokens a second. With more than one card, a lawyer’s next question goes to the next card, unless you tick the box.</p><div class="bars">${bars.map((n, i) => `<span>${n}</span><i data-b="${i}"></i><output data-o="b${i}"></output>`).join('')}</div><div class="row">${range('lawyers', 'Lawyers', 1, 14, 7)}${range('pages', 'Pages in each contract', 10, 200, 160, 10)}${range('cards', 'Cards', 1, 3, 1)}</div><div class="row">${tickbox('sticky', 'A contract always goes to the same card')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = notesRun(v), here = r.room ? Math.min(r.room, v.sticky ? Math.ceil(v.lawyers / v.cards) : v.lawyers) : 0, used = here * r.gb / 56 * 100, wait = r.read / r.questions * 100;
      [used, wait].forEach((s, i) => { const b = $(`[data-b="${i}"]`, el); b.style.width = s + '%'; b.classList.toggle('hot', i == 1); out('b' + i, `${Math.round(s)}%`); });
      out('lawyers', v.lawyers); out('pages', v.pages); out('cards', v.cards); $('[data-k="sticky"]', el).disabled = v.cards == 1;
      say(!r.room ? `The notes on one contract would take ${n1(r.gb)} GB. They don’t fit on a card at all, so nothing gets answered.`
        : `A card has room for ${r.room} contract${r.room == 1 ? '' : 's'}. ${r.questions} questions cost ${r.read} readings, which is ${Math.round(r.read * r.seconds)} seconds of reading. ${r.read == v.lawyers ? 'Each contract was read once.' : r.read == r.questions ? 'Every question waited for its contract to be read again.' : 'Some of the contracts were read again and again.'}`);
    });
  },
});
