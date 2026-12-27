// Chapter 20: how often something of "span" words is in no piece as a whole, for pieces of "size" that share "overlap"
// words with the next one. The latest piece that starts before it has the most room, so only that one counts.
function partedShare(span, size, overlap) {
  const step = size - overlap; let cut = 0;
  for (let start = 0; start < step; start++) if (start + span > size) cut++;
  return { share: cut / step, stored: size / step };
}
// What one word adds to a page's score, before its rarity. The average page has 200 words.
function credit(times, words, k1, b) { return times / (times + k1 * (1 - b + b * words / 200)); }

Object.assign(PLAY, {
  cuts(el) {
    const pc = n => n > 0 && n < .1 ? 'under 0.1%' : `${n.toFixed(n < 10 ? 1 : 0).replace(/\.0$/, '')}%`;
    panel(el, `<h3>What does a blind cut take apart?</h3><p>The first slider is how many words belong together: a sentence, or a rule with its exception.</p><div class="bars"><span>In no piece as a whole</span><i data-b="cut"></i><output data-o="cut"></output></div><div class="row">${range('span', 'Words that belong together', 5, 200, 20, 5)}${range('size', 'Words in a piece', 100, 800, 200, 50)}${range('overlap', 'Overlap, in words', 0, 95, 0, 1)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = partedShare(v.span, v.size, v.overlap), cut = r.share * 100;
      $('[data-b="cut"]', el).style.width = cut + '%';
      out('cut', pc(cut)); out('span', v.span); out('size', v.size); out('overlap', v.overlap);
      const stored = r.stored < 1.005 ? '' : ` You store ${r.stored.toFixed(2)} times the words.`;
      say(cut == 0 ? `Nothing of ${v.span} words is ever cut in two.${stored}`
        : `Of 12,000 places like that, ${Math.round(12000 * r.share).toLocaleString('en')} are cut in two.${stored}${v.span > v.size ? ' It’s longer than a piece, so no overlap can save it.' : v.overlap ? ` An overlap of ${v.span - 1} would save them all${v.span - 1 >= v.size / 2 ? ', and store everything at least twice' : ''}.` : ''}`);
    });
  },
  two_pages(el) {
    panel(el, `<h3>Which page comes first?</h3><p>A short page of 60 words says “roaming” twice. A long one says it more often. An average page has 200 words. The bar is what the word adds to each page’s score.</p><div class="bars"><span>The short page</span><i data-b="short"></i><output data-o="short"></output><span>The long page</span><i data-b="long"></i><output data-o="long"></output></div><div class="row">${range('times', 'The long page says it', 1, 40, 12)}${range('words', 'Words in the long page', 100, 3000, 1200, 100)}${range('k', 'k1', 0, 30, 12)}${range('b', 'b', 0, 20, 15)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const k1 = v.k / 10, b = v.b / 20, short = credit(2, 60, k1, b), long = credit(v.times, v.words, k1, b);
      $('[data-b="short"]', el).style.width = short * 100 + '%'; $('[data-b="long"]', el).style.width = long * 100 + '%';
      out('short', short.toFixed(2)); out('long', long.toFixed(2)); out('times', v.times == 1 ? 'once' : `${v.times} times`); out('words', v.words.toLocaleString('en')); out('k', k1.toFixed(1)); out('b', b.toFixed(2));
      const first = Math.abs(short - long) < .005 ? 'They’re level.' : short > long ? 'The short page comes first.' : 'The long page comes first.';
      say(`${first} ${k1 == 0 ? 'With k1 at 0, a page has the word or it hasn’t, and nothing else counts.' : b == 0 ? 'With b at 0, a long page isn’t held back for its length.' : k1 >= 2.5 ? 'With a high k1, saying the word again keeps on helping.' : short > long ? 'The long one has more words to say it in, so each mention counts for less.' : 'It says the word so often for its length that it’s probably about it.'}`);
    });
  },
});
