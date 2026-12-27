// Chapter 55: the chance of an offer, if at most "forgiven" rounds may end in a no. The same sum as tools/chapter_sums/55.py
function loopChance(rounds, forgiven = 0) {
  let noes = [1];
  for (const p of rounds) noes = [...noes, 0].map((a, i) => a * p + (i ? noes[i - 1] : 0) * (1 - p));
  return noes.slice(0, forgiven + 1).reduce((a, b) => a + b, 0);
}
// Which round gains the loop most from ten more points? A round can't go over 100%
function bestRound(rounds, forgiven = 0) {
  const gains = rounds.map((p, i) => loopChance(rounds.map((q, j) => j == i ? Math.min(1, q + .1) : q), forgiven) - loopChance(rounds, forgiven)), top = Math.max(...gains);
  return { top, at: gains.flatMap((g, i) => top - g < 1e-9 ? [i] : []) };
}

Object.assign(PLAY, {
  // Chapter 55: five rounds, their average, and what the whole loop comes to
  loop_55(el) {
    const names = ['Recruiter call', 'Coding', 'System design', 'Hiring manager', 'Values'], start = [90, 90, 80, 40, 90], bars = ['The average round', 'All five say yes', 'One no is forgiven'], pc = n => `${Math.round(100 * n)}%`;
    const which = ({ top, at }) => top < 1e-9 ? 'nothing would help' : at.length == 5 ? 'any round would do' : `work on ${at.map(i => names[i].toLowerCase()).join(' or ')}`;
    panel(el, `<h3>What does the loop come to?</h3><p>How often you’d pass each round, if you could know that.</p><div class="bars wide">${bars.map((name, i) => `<span>${name}</span><i data-b="${i}"></i><output data-o="b${i}"></output>`).join('')}</div><div class="row">${names.slice(0, 3).map((name, i) => range('r' + i, name, 5, 100, start[i], 5)).join('')}</div><div class="row">${names.slice(3).map((name, i) => range('r' + (i + 3), name, 5, 100, start[i + 3], 5)).join('')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const rounds = names.map((_, i) => v['r' + i] / 100), all = [rounds.reduce((a, b) => a + b) / 5, loopChance(rounds), loopChance(rounds, 1)];
      all.forEach((n, i) => { $(`[data-b="${i}"]`, el).style.setProperty('--w', 100 * n + '%'); out('b' + i, pc(n)); });
      names.forEach((_, i) => out('r' + i, v['r' + i] + '%'));
      say(`Ten more points in one round: if all five have to say yes, ${which(bestRound(rounds))}. If one no is forgiven, ${which(bestRound(rounds, 1))}.`);
    });
  },
});
