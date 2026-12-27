// Chapter 48: what a judge's marks are worth. "wrong" is the share of answers that are wrong. The judge fails some of the
// right ones, and passes some of the wrong ones. The sums are the ones in the chapter and in exercise 48.3.
function judgeMarks(wrong, fails, passes) {
  const right = 1 - wrong, agrees = right * (1 - fails) + wrong * (1 - passes), passed = right * (1 - fails) + wrong * passes, luck = right * passed + wrong * (1 - passed);
  return { agrees, stamp: right, finds: 1 - passes, kappa: (agrees - luck) / (1 - luck) };
}
function newMistakes(wrong, passes, read) {
  const said = (1 - wrong) * 29 / 30 + wrong * passes, fixed = Math.min(1, Math.max(0, (said - .3) / (29 / 30 - .3)));
  return { said, fixed, right: 1 - wrong, found: read * wrong * passes / said };
}

Object.assign(PLAY, {
  // Chapter 48: a judge beside a rubber stamp. How well they agree with the experts depends on how rare the mistakes are
  judge(el) {
    const bars = ['Judge agrees', 'Stamp agrees', 'Mistakes found'], pc = n => `${Math.round(100 * n)}%`;
    panel(el, `<h3>Is 94% good?</h3><p>How often each one agrees with the experts, and how many of the wrong answers the judge finds. Orange is the rest.</p><div class="bars wide">${bars.map((name, i) => `<span>${name}</span><i data-b="${i}"></i><output data-o="b${i}"></output>`).join('')}</div><div class="row">${range('wrong', 'Wrong answers', 1, 50, 10)}${range('fails', 'Right ones that it fails', 0, 15, 1)}${range('passes', 'Wrong ones that it passes', 0, 10, 3)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const { agrees, stamp, finds, kappa } = judgeMarks(v.wrong / 100, v.fails / 30, v.passes / 10);
      [agrees, stamp, finds].forEach((n, i) => { $(`[data-b="${i}"]`, el).style.setProperty('--w', 100 * n + '%'); out('b' + i, pc(n)); });
      out('wrong', v.wrong + ' in 100'); out('fails', v.fails + ' in 30'); out('passes', v.passes + ' in 10');
      const k = Math.abs(kappa) < .005 ? '0' : kappa.toFixed(2).replace('-', '−');
      say(v.passes / 10 >= 1 - v.fails / 30 ? `Kappa is ${k}. This judge passes wrong answers at least as often as right ones, so its verdict tells you nothing.`
        : stamp >= agrees ? `Kappa is ${k}. The stamp agrees with your experts ${pc(stamp) == pc(agrees) ? 'as often as the judge does' : 'more often than the judge does'}, and it has never found a mistake.`
        : `Kappa is ${k}. The judge beats the stamp by ${Math.round(100 * agrees) - Math.round(100 * stamp)} ${Math.round(100 * agrees) - Math.round(100 * stamp) == 1 ? 'point' : 'points'}, and finds ${pc(finds)} of the wrong answers.`);
    });
  },
  // Chapter 48: version 2 makes new mistakes. The correction still uses version 1's marks: 1 in 30, and 3 in 10
  newkind(el) {
    const bars = ['The judge says', 'After correcting', 'What’s right'], pc = n => `${(100 * n).toFixed(1).replace(/\.0$/, '')}%`, off = (n, truth) => { const d = Math.round(100 * (n - truth)); return d ? `${Math.abs(d)} ${Math.abs(d) == 1 ? 'point' : 'points'} too ${d > 0 ? 'high' : 'low'}` : 'about right'; };
    panel(el, `<h3>A new kind of mistake</h3><p>The first two bars are what you’d see: the judge’s score, before and after you correct it with the old marks. The third is the truth.</p><div class="bars wide">${bars.map((name, i) => `<span>${name}</span><i data-b="${i}"></i><output data-o="b${i}"></output>`).join('')}</div><div class="row">${range('wrong', 'Wrong answers', 1, 50, 20)}${range('passes', 'Wrong ones that the judge passes', 0, 10, 9)}${range('read', 'Passes that the experts read', 0, 300, 150, 10)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const { said, fixed, right, found } = newMistakes(v.wrong / 100, v.passes / 10, v.read);
      [said, fixed, right].forEach((n, i) => { $(`[data-b="${i}"]`, el).style.setProperty('--w', 100 * n + '%'); out('b' + i, pc(n)); });
      out('wrong', v.wrong + ' in 100'); out('passes', v.passes + ' in 10'); out('read', v.read || 'none');
      say(`The judge’s score is ${off(said, right)}, and the corrected one is ${off(fixed, right)}. ${v.read ? `In ${v.read} of its passes, the experts would find about ${Math.round(found)} wrong. With version 1 it was ${Math.round(v.read / 30)}.` : 'The experts aren’t reading what it passes, so nothing warns you.'}`);
    });
  },
});
