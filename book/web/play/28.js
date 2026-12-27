// Chapter 28: tries from an old checkpoint. The run is the chapter's: 50 steps, the wrong note at step 31, the decision at 46
// and the order at 47. Each fork has a key of its own, so each order that it sends is a real one.
function forkRun({ from, tries, stop }) {
  const end = stop ? 46 : 50, each = Math.max(0, end - from), right = from < 31;
  const decides = from < 46, orders = !stop && from < 47 ? tries : 0;
  return { each, steps: tries * each, again: tries * 50, right, decides, orders, pumps: 480 + orders * (right ? 40 : 480) };
}
// The chance that at least one of some useless prompts gets every one of its tries right. "old" is how often the old prompt
// is right, and the new ones are no better.
const luckyFix = ({ prompts, tries, old }) => 1 - (1 - old ** tries) ** prompts;

Object.assign(PLAY, {
  // Chapter 28: where to fork from, and what it does outside
  forks(el) {
    const bars = ['From the beginning', 'From the checkpoint'], num = n => n.toLocaleString('en');
    panel(el, `<h3>Go back, and try again</h3><p>How many steps do the tries take, and what does the supplier see? Each fork has a key of its own.</p><div class="bars">${bars.map((name, i) => `<span>${name}</span><i data-b="${i}"></i><output data-o="b${i}"></output>`).join('')}</div><div class="row">${range('from', 'Fork after step', 0, 49, 45)}${range('tries', 'Tries, with prompt v2', 1, 20, 8)}</div><div class="row">${tickbox('stop', 'Stop after step 46, before the order')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = forkRun(v);
      [r.again, r.steps].forEach((n, i) => { $(`[data-b="${i}"]`, el).style.width = 100 * n / r.again + '%'; out('b' + i, `${num(n)} steps`); });
      out('from', v.from); out('tries', v.tries);
      const decided = !r.decides ? 'The number was decided at step 46, so these tries don’t change it.'
        : r.right ? 'The note is made again, with its unit, and every try decides on 40.'
        : 'The wrong note from step 31 is already in the state, so every try decides on 480.';
      say(`${r.each ? decided : 'There’s nothing left to run.'} ${r.orders ? `${r.orders == 1 ? 'One more order goes' : `${r.orders} more orders go`} out, and the supplier now has ${num(r.pumps)} pumps to send.` : 'Nothing is sent, and the supplier still has July’s 480.'}`);
    });
  },
  // Chapter 28: how easily a useless prompt looks like a fix
  luck(el) {
    panel(el, `<h3>Is it a fix, or is it luck?</h3><p>None of these new prompts is any better than the old one. How likely is it that at least one of them looks like a fix, because all of its tries come out right?</p><div class="bars"><span>Looks like a fix</span><i data-b="0"></i><output data-o="b0"></output></div><div class="row">${range('prompts', 'New prompts', 1, 20, 8)}${range('tries', 'Tries for each', 1, 10, 1)}${range('old', 'The old prompt is right', 10, 90, 50, 5)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const p = luckyFix({ prompts: v.prompts, tries: v.tries, old: v.old / 100 }), pc = 100 * p, text = pc > 99.95 ? 'over 99.9%' : pc < .1 ? 'under 0.1%' : pc.toFixed(1).replace(/\.0$/, '') + '%';
      const bar = $('[data-b="0"]', el); bar.style.width = pc + '%'; bar.classList.toggle('hot', p > .05);
      out('b0', text); out('prompts', v.prompts); out('tries', v.tries); out('old', `${v.old}% of the time`);
      const steps = v.prompts * v.tries * 16;
      say(`${text[0].toUpperCase() + text.slice(1)}, for ${steps.toLocaleString('en')} steps. ${p > .5 ? `Finding a “fix” here says almost nothing.` : p > .05 ? 'That’s still too often to believe it.' : 'If one of them does pass, luck alone isn’t a likely reason.'}`);
    });
  },
});
