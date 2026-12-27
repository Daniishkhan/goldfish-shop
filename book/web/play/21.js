// Chapter 21: a page that only one search found, against pages that both of them found.
// The page is first by words. Shared page number j is at place j + 1 by words, and at place j by meaning.
function joinedPlace({ k, shared }) {
  const alone = 1 / (k + 1), both = j => 1 / (k + j + 1) + 1 / (k + j);
  let ahead = 0;
  for (let j = 1; j <= shared; j++) if (both(j) > alone) ahead++;
  return { alone, first: shared ? both(1) : 0, last: shared ? both(shared) : 0, ahead, place: ahead + 1 };
}
// What a day of questions costs: the model reads every passage, or a reranker does and the model reads ten
function readingCost({ read, asked, size }) {
  const tokens = read * asked * size / 1e6, ten = Math.min(read, 10) * asked * size / 1e6; // in millions
  return { all: tokens * 2, sorted: tokens * 0.05 + ten * 2, reranker: tokens * 0.05 };
}

Object.assign(PLAY, {
  // Chapter 21: how far down the joined list the technician's page ends up
  fusion(el) {
    const bars = ['E-4012, first by words only', 'The best page that both found', 'The worst page that both found'], place = n => n + (n % 100 > 10 && n % 100 < 14 ? 'th' : ['th', 'st', 'nd', 'rd'][n % 10] ?? 'th');
    panel(el, `<h3>What outranks a first place?</h3><p>The longer the bar, the higher the page is in the joined list.</p><div class="bars">${bars.map((name, i) => `<span>${name}</span><i data-b="${i}"${i ? '' : ' class="hot"'}></i><output data-o="b${i}"></output>`).join('')}</div><div class="row">${range('k', 'The number k', 1, 100, 60)}${range('shared', 'Pages that both searches found', 0, 49, 16)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = joinedPlace(v), scores = [r.alone, r.first, r.last], most = Math.max(...scores);
      scores.forEach((s, i) => { $(`[data-b="${i}"]`, el).style.width = 100 * s / most + '%'; out('b' + i, s ? s.toFixed(4) : 'none'); });
      out('k', String(v.k)); out('shared', String(v.shared));
      say(`E-4012 is ${place(r.place)} in the joined list, ${r.place > 10 ? 'so the assistant never reads it' : 'so it’s among the ten that the assistant reads'}. ${!v.shared ? 'The searches have nothing in common, so nothing outranks it.' : r.ahead == v.shared ? 'Every page that both searches found is ahead of it.' : `Only ${r.ahead} of the ${v.shared} pages that both found ${r.ahead == 1 ? 'is' : 'are'} ahead of it.`}`);
    });
  },
  // Chapter 21: who should read the candidates
  reading(el) {
    const bars = ['The model reads them all', 'A reranker does, and the model reads ten'], money = n => '$' + (n < 100 ? n.toFixed(0) : Math.round(n).toLocaleString('en-US'));
    panel(el, `<h3>Who reads the candidates?</h3><p>The cost of a day, at $2 a million tokens for the model and 5 cents for the reranker.</p><div class="bars">${bars.map((name, i) => `<span>${name}</span><i data-b="${i}"${i ? '' : ' class="hot"'}></i><output data-o="b${i}"></output>`).join('')}</div><div class="row">${range('read', 'Candidates for each question', 5, 100, 37)}${range('asked', 'Questions a day', 1000, 50000, 6000, 1000)}${range('size', 'Tokens in a passage', 100, 1000, 500, 50)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = readingCost(v), costs = [r.all, r.sorted], most = Math.max(...costs);
      costs.forEach((c, i) => { $(`[data-b="${i}"]`, el).style.width = 100 * c / most + '%'; out('b' + i, money(c)); });
      out('read', String(v.read)); out('asked', v.asked.toLocaleString('en-US')); out('size', String(v.size));
      say(v.read <= 10 ? 'With ten or fewer, the model can read them all. A reranker would only change their order.' : `The reranker costs ${money(r.reranker)} a day, and it saves ${money(r.all - r.sorted)}.`);
    });
  },
});
