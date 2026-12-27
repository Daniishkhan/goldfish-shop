// Chapter 60: the best of several prompts that are all equally good. The same sum as in exercise 60.1 and tools/chapter_sums/60.py
function bestOf(prompts, questions, share) {
  const most = []; let chance = (1 - share) ** questions, sum = 0;
  if (share >= 1) return { average: questions, atLeast: () => 1 };
  for (let k = 0; k <= questions; k++) { sum += chance; most.push(Math.min(1, sum)); chance *= (questions - k) / (k + 1) * share / (1 - share); }
  let average = 0; for (let k = 0; k < questions; k++) average += 1 - most[k] ** prompts;
  return { average, atLeast: k => k <= 0 ? 1 : 1 - most[k - 1] ** prompts };
}

Object.assign(PLAY, {
  bestof_60(el) {
    const bars = ['Your README', 'Their run'], pc = n => `${Math.round(100 * n)}%`;
    panel(el, `<h3>How much of it is luck?</h3><p>Every prompt here is equally good. You keep the one that scores best, and they run it again. These are averages.</p><div class="bars">${bars.map((name, i) => `<span>${name}</span><i data-b="${i}"></i><output data-o="b${i}"></output>`).join('')}</div><div class="row">${range('prompts', 'Prompts that you try', 1, 50, 15)}${range('questions', 'Questions', 10, 200, 40, 5)}${range('share', 'What each one really gets right', 50, 95, 85, 5)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const share = v.share / 100, { average, atLeast } = bestOf(v.prompts, v.questions, share), shown = average / v.questions;
      [shown, share].forEach((n, i) => { $(`[data-b="${i}"]`, el).style.setProperty('--w', 100 * n + '%'); out('b' + i, pc(n)); });
      out('prompts', v.prompts); out('questions', v.questions); out('share', v.share + '%');
      const gap = 100 * (shown - share), high = Math.min(v.questions, Math.ceil(v.questions * Math.min(1, share + .1) - 1e-9));
      say(v.prompts == 1 ? 'One prompt, so there’s nothing to choose, and the README is right on average.'
        : `Luck adds ${gap.toFixed(1)} points. The chance that the README says ${high} of ${v.questions} or better is ${pc(atLeast(high))}, and one ordinary run gets there ${pc(bestOf(1, v.questions, share).atLeast(high))} of the time.`);
    });
  },
});
