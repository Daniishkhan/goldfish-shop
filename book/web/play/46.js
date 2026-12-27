// Chapter 46: k tries at one task, each right with the chance p
const twoScores = (p, k) => ({ once: 1 - (1 - p) ** k, every: p ** k });
// Chapter 46: tasks where a card has to be blocked. In a shared bank, a card that's been blocked once stays blocked, so
// try n passes if any of the first n was right. All tries pass if the first one does.
function leakyScore(p, k, fresh) {
  const each = Array.from({ length: k }, (_, i) => fresh ? p : 1 - (1 - p) ** (i + 1));
  return { each, score: each.reduce((a, b) => a + b, 0) / k, all: fresh ? p ** k : p };
}

Object.assign(PLAY, {
  // Chapter 46: the same agent, scored in three ways
  twoscores_46(el) {
    const bars = ['One try', 'At least once', 'Every time'], pc = n => n > .9995 && n < 1 ? 'over 99.9%' : `${(100 * n).toFixed(1).replace(/\.0$/, '')}%`;
    panel(el, `<h3>One agent, three scores</h3><p>Orange is the rest.</p><div class="bars wide">${bars.map((name, i) => `<span>${name}</span><i data-b="${i}"></i><output data-o="b${i}"></output>`).join('')}</div><div class="row">${range('p', 'One try is right', 1, 100, 80)}${range('k', 'Tries at each task', 1, 10, 5)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const { once, every } = twoScores(v.p / 100, v.k);
      [v.p / 100, once, every].forEach((n, i) => { $(`[data-b="${i}"]`, el).style.setProperty('--w', 100 * n + '%'); out('b' + i, pc(n)); });
      out('p', v.p + '%'); out('k', v.k);
      say(v.k == 1 ? 'With one try, all three are the same number.' : v.p == 100 ? 'An agent that’s never wrong gets the same score each way.'
        : `Of 100 tasks, about ${Math.round(100 * every)} would be right all ${v.k} times. ${every >= .95 ? 'That’s an agent you can rely on.' : `For 95 of them, one try would have to be right ${(100 * .95 ** (1 / v.k)).toFixed(1)}% of the time.`}`);
    });
  },
  // Chapter 46: what the report says when the tries share a bank
  leak_46(el) {
    const bars = ['The report says', 'The truth', 'First try', 'Last try'], pc = n => `${(100 * n).toFixed(1).replace(/\.0$/, '')}%`;
    panel(el, `<h3>More tries, better score</h3><p>50 stolen cards. Orange is the rest.</p><div class="bars wide">${bars.map((name, i) => `<span>${name}</span><i data-b="${i}"></i><output data-o="b${i}"></output>`).join('')}</div><div class="row">${range('p', 'One try is really right', 10, 100, 80, 5)}${range('k', 'Tries at each task', 1, 10, 5)}</div><div class="row">${tickbox('fresh', 'A new bank for each try')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const p = v.p / 100, { each, score } = leakyScore(p, v.k, v.fresh);
      [score, p, each[0], each.at(-1)].forEach((n, i) => { $(`[data-b="${i}"]`, el).style.setProperty('--w', 100 * n + '%'); out('b' + i, pc(n)); });
      out('p', v.p + '%'); out('k', v.k);
      const off = 100 * (score - p);
      say(v.fresh ? 'Every try stands by itself, so the report tells the truth, however many tries there are.' : off < .05 ? (v.k == 1 ? 'With one try there’s nothing to share, so the report is right.' : 'This agent is never wrong, so there’s nothing to hide.')
        : `The report is ${off.toFixed(off < 10 ? 1 : 0)} points too high. ${v.k < 10 ? 'Add a try, and it gets better still.' : ''} The first try and the last one don’t agree, and that gives it away.`);
    });
  },
});
