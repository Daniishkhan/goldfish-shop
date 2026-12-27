// Chapter 2: what temperature and top-p do to the scores for the next token. "Others" are 100,000 tokens that each
// have hardly any chance. The rules are the ones in the chapter's `chances` and `top_p`.
function nextChances({ temperature, p }) {
  const all = [['“4”', 9, 1], ['“41”', 8.6, 1], ['“ about”', 4, 1], ['“ the”', 2, 1], ['100,000 others', -7.3, 1e5]];
  const raised = all.map(([, s, n]) => temperature ? n * Math.exp((s - 9) / temperature) : s == 9 ? 1 : 0), total = raised.reduce((a, b) => a + b), was = raised.map(r => r / total);
  const kept = []; let sum = 0;
  was.forEach((c, i) => {
    const n = all[i][2], each = c / n;
    if (!each || (sum >= p - 1e-12 && i)) return kept.push(0);
    const take = n == 1 ? 1 : Math.min(n, Math.ceil((p - sum) / each - 1e-9)); // how many of these it needs
    kept.push(take * each); sum += take * each;
  });
  return all.map(([name], i) => ({ name, chance: kept[i] / sum }));
}

// Chapter 2: 100,000 claim files, read a few times each. A file is done when all of its readings agree.
function voteRun({ temperature, readings }) {
  const top = temperature ? 1 / (1 + (0.4 / 0.6) ** (1 / temperature)) : 1; // the likeliest amount has 60% at temperature 1
  let people = 0, wrong = 1000; // 1,000 files have the same wrong amount every time
  for (const [files, right] of [[3000, top], [2000, 1 - top]]) {
    const agree = right ** readings, astray = (1 - right) ** readings;
    wrong += files * astray; people += files * (readings == 1 ? 0 : 1 - agree - astray);
  }
  return { people, wrong, hours: people / 30, extra: (readings - 1) * 1610 };
}

Object.assign(PLAY, {
  next(el) {
    const names = nextChances({ temperature: 1, p: 1 }).map(t => t.name), pc = c => c && c < 0.001 ? 'under 0.1%' : `${(c * 100).toFixed(1).replace(/\.0$/, '')}%`;
    panel(el, `<h3>What comes after “We paid the builder $”?</h3><p>The scores never change. Only what you do with them does.</p><div class="bars wide" style="--orange:var(--pale)">${names.map((name, i) => `<span>${name}</span><i data-b="${i}"></i><output data-o="b${i}"></output>`).join('')}</div><div class="row">${range('temperature', 'Temperature', 0, 2, 1, 0.1)}${range('p', 'Top-p', 0.5, 1, 1, 0.01)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const now = nextChances(v), odd = now[4].chance, same = now.reduce((sum, t, i) => sum + (i < 4 ? t.chance ** 2 : 0), 0);
      now.forEach((t, i) => { $(`[data-b="${i}"]`, el).style.setProperty('--w', t.chance * 100 + '%'); out('b' + i, pc(t.chance)); });
      out('temperature', v.temperature.toFixed(1)); out('p', v.p.toFixed(2));
      const twice = now[0].chance > 0.9999 ? 'It’s “4” every time, so two readings never differ.' : `Two readings pick the same token ${pc(same)} of the time.`;
      const junk = 1 - (1 - odd) ** 200;
      say(`${twice} ${junk < 0.0005 ? 'None of the odd tokens gets in.' : `In 200 tokens like this one, the chance that at least one of the 100,000 odd ones gets in is ${pc(junk)}.`}`);
    });
  },
  votes(el) {
    const bars = ['Wrong, and marked as done', 'Sent to a person'], n = x => Math.round(x).toLocaleString('en-US');
    panel(el, `<h3>What do the extra readings buy?</h3><p>100,000 files. A file is done if all of its readings agree. Only the 5,000 torn files can change.</p><div class="bars wide" style="--orange:var(--pale)">${bars.map((name, i) => `<span>${name}</span><i data-b="${i}"></i><output data-o="b${i}"></output>`).join('')}</div><div class="row">${range('temperature', 'Temperature', 0, 1.5, 0, 0.1)}${range('readings', 'Readings of each file', 1, 7, 3)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = voteRun(v);
      [r.wrong, r.people].forEach((x, i) => { $(`[data-b="${i}"]`, el).style.setProperty('--w', x / 50 + '%'); out('b' + i, n(x)); });
      out('temperature', v.temperature.toFixed(1)); out('readings', String(v.readings));
      say(v.readings == 1 ? `One reading can’t disagree with itself. ${n(r.wrong)} wrong amounts go through, and nothing tells you which.`
        : !v.temperature ? `You pay $${n(r.extra)} more for readings that can’t differ, and ${n(r.wrong)} wrong amounts are marked as done.`
        : `You pay $${n(r.extra)} more. A person spends ${n(r.hours)} hours on the files that differ, and ${n(r.wrong)} wrong amounts still get through.`);
    });
  },
});
