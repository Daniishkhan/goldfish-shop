// Chapter 50: the sums are the ones in the chapter. A hundred failed runs stand for 300, out of 1,000 questions.
const seenIn50 = (share, read) => 1 - (1 - share) ** read;
// Each group of runs, with everything that stands between it and a right answer
function fixes50({ second, search, page, date }) {
  const runs = [[60 - second, ['page']], [second, ['page', 'date']], [10, ['search']], [12, ['search', 'page']], [8, ['date']]], fixed = { search, page, date };
  const right = runs.reduce((n, [many, stops]) => n + (stops.every(s => fixed[s]) ? many : 0), 0);
  const first = (search ? 22 : 0) + (page ? 60 : 0) + (date ? 8 : 0);
  return { promised: 70 + .3 * first, got: 70 + .3 * right };
}

Object.assign(PLAY, {
  // Chapter 50: how many failed runs to read before each type has probably turned up
  read_50(el) {
    const types = [['Ignored the page', 60], ['Search missed it', 22], ['Wrong date sum', 8], ['Ran out of steps', 5], ['Wrong supplier', 3]], pc = n => n > .995 ? 'over 99%' : `${Math.round(100 * n)}%`;
    panel(el, `<h3>What would you have missed?</h3><p>The chance that each type turns up at least once. The last bar is a type of your own: choose how rare it is.</p><div class="bars wide">${[...types.map(t => t[0]), 'Your rare one'].map((name, i) => `<span>${name}</span><i data-b="${i}"></i><output data-o="b${i}"></output>`).join('')}</div><div class="row">${range('read', 'Runs that you read', 5, 300, 10, 5)}${range('rare', 'Your rare one is behind', 1, 20, 1)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const all = [...types.map(t => t[1]), v.rare].map(n => seenIn50(n / 100, v.read));
      all.forEach((n, i) => { $(`[data-b="${i}"]`, el).style.setProperty('--w', 100 * n + '%'); out('b' + i, pc(n)); });
      out('read', v.read); out('rare', `${v.rare} in 100`);
      const hours = v.read * 5 / 60, likely = all.slice(0, 5).filter(n => n >= .95).length;
      say(`${hours < 1.5 ? `${v.read * 5} minutes` : `${Math.round(hours)} hours`} of reading. ${likely == 5 ? 'All five types have' : likely == 1 ? 'Only one of the five types has' : likely ? `${likely} of the five types have` : 'None of the five types has'} a 95% chance of turning up. And if you never see your rare one, it could still be behind ${Math.max(1, Math.round(100 * (1 - .05 ** (1 / v.read))))} in 100 failures.`);
    });
  },
  // Chapter 50: what the table promises, and what the fixes bring
  fixes_50(el) {
    const bars = ['Today', 'The table says', 'You get'], pc = n => `${n.toFixed(1).replace(/\.0$/, '')}%`;
    panel(el, `<h3>What is a fix worth?</h3><p>The share of the 1,000 questions that come out right.</p><div class="bars wide">${bars.map((name, i) => `<span>${name}</span><i data-b="${i}"></i><output data-o="b${i}"></output>`).join('')}</div><div class="row">${tickbox('page', 'It uses the page that it found', true)}${tickbox('search', 'The search never misses')}${tickbox('date', 'Code does the date sum')}</div><div class="row">${range('second', 'Of the 60 that ignored the page, a wrong date sum is waiting in', 0, 60, 33)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const { promised, got } = fixes50(v), short = promised - got;
      [70, promised, got].forEach((n, i) => { $(`[data-b="${i}"]`, el).style.setProperty('--w', n + '%'); out('b' + i, pc(n)); });
      out('second', v.second);
      say(!v.page && !v.search && !v.date ? 'Nothing is fixed, so nothing changes.'
        : short < .05 ? `You get all of the ${(got - 70).toFixed(1).replace(/\.0$/, '')} points that the table promised.`
        : `The table promised ${(promised - 70).toFixed(1).replace(/\.0$/, '')} points, and you get ${(got - 70).toFixed(1).replace(/\.0$/, '')}. The rest of those runs fail at something else now.`);
    });
  },
});
