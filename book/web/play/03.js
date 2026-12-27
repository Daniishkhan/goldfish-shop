// Chapter 3: what a floor shows and hides, with two made-up models. Each has a mean and a spread for the best score of a
// question that has a page, and of one that hasn't. Gives back the two shares that get a page, in percent.
const FLOORS = { old: { page: [.88, .04], none: [.76, .03] }, new: { page: [.5, .1], none: [.22, .05] } };
function floorShares(floor, model) {
  const above = ([mean, spread]) => {
    const z = (floor - mean) / (spread * Math.SQRT2), t = 1 / (1 + .3275911 * Math.abs(z));
    const e = 1 - ((((1.061405429 * t - 1.453152027) * t + 1.421413741) * t - .284496736) * t + .254829592) * t * Math.exp(-z * z);
    return 50 * (1 - Math.sign(z) * e);
  };
  return { page: above(FLOORS[model].page), none: above(FLOORS[model].none) };
}
// Comparing a question with every vector: 22 ms for 400,000 of 1,024 numbers, measured on one core of a laptop.
// Four bytes for each number, and 500 tokens a passage at 2 cents a million.
function everyVector(passages, numbers, share) {
  const looked = passages * share / 100;
  return { looked, ms: 22 * looked / 400_000 * numbers / 1024, gb: passages * numbers * 4 / 1e9, dollars: passages * 500 * .02 / 1e6 };
}

Object.assign(PLAY, {
  floor(el) {
    const pc = n => `${n > 0 && n < 1 ? 'under 1' : n < 100 && n > 99 ? 'over 99' : Math.round(n)}%`;
    panel(el, `<h3>Where does the floor go?</h3><p>Teal is what you want. Orange is a mistake.</p><div class="bars wide"><span>A page answers it, and it’s shown</span><i data-b="page"></i><output data-o="page"></output><span>No page answers it, and nothing is shown</span><i data-b="none"></i><output data-o="none"></output></div><div class="row">${range('floor', 'The floor', 5, 95, 80)}${tickbox('next', 'Switch to the new model')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const s = floorShares(v.floor / 100, v.next ? 'new' : 'old'), quiet = 100 - s.none;
      $('[data-b="page"]', el).style.setProperty('--w', s.page + '%'); $('[data-b="none"]', el).style.setProperty('--w', quiet + '%');
      out('floor', (v.floor / 100).toFixed(2)); out('page', pc(s.page)); out('none', pc(quiet));
      say(s.page < 50 ? 'Most of the right pages are hidden. People are told that there’s nothing there.'
        : quiet < 50 ? 'Most questions that no page answers get a page all the same.'
        : s.page >= 90 && quiet >= 90 ? 'This floor fits this model. A few of each kind still go wrong.'
        : `Mistakes on both sides: ${pc(100 - s.page)} of the right pages are hidden, and ${pc(s.none)} of the questions without a page get one.`);
    });
  },
  everyone(el) {
    const counts = [10_000, 40_000, 100_000, 400_000, 1_000_000, 4_000_000, 10_000_000, 40_000_000], sizes = [256, 512, 1024, 2048, 3072], shares = [.1, 1, 10, 50, 100];
    const time = ms => ms < 1 ? 'under 1 ms' : ms < 1000 ? `${Math.round(ms)} ms` : `${(ms / 1000).toFixed(1)} s`, size = gb => gb < 1 ? `${Math.round(gb * 1000)} MB` : `${gb.toFixed(gb < 10 ? 1 : 0)} GB`, money = d => d < 1 ? `${Math.round(d * 100)} cents` : `$${Math.round(d).toLocaleString('en')}`;
    panel(el, `<h3>Can you compare with every one?</h3><p>The bar is the time for one search on one fast core, with the vectors in memory. It’s full at 200 ms, which is where I’d start to look for something faster.</p><div class="bars"><span>One search</span><i data-b="ms"></i><output data-o="ms"></output></div><div class="row">${range('count', 'Passages', 0, counts.length - 1, 3)}${range('size', 'Numbers in each vector', 0, sizes.length - 1, 2)}${range('share', 'One search looks at', 0, shares.length - 1, 4)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const n = counts[v.count], r = everyVector(n, sizes[v.size], shares[v.share]);
      $('[data-b="ms"]', el).style.width = Math.min(100, r.ms / 2) + '%';
      out('ms', time(r.ms)); out('count', n.toLocaleString('en')); out('size', sizes[v.size].toLocaleString('en')); out('share', `${shares[v.share]}% of them`);
      say(`${size(r.gb)} of vectors, and ${money(r.dollars)} to embed them all again. ${r.ms <= 50 ? 'Compare with every one.' : r.ms <= 200 ? 'Still fine for one search at a time. Count how many arrive at once.' : 'Too slow for a person who’s waiting. Ask first whether a search can look at fewer. If it can’t, use an index.'}`);
    });
  },
});
