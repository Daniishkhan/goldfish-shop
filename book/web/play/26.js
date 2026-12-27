// Chapter 26: how many steps a job pays for, if each step has a chance of being cut off. A crash goes back to the last
// checkpoint, and the step that was cut off is paid for as well. "every" is how many steps lie between two checkpoints.
function stepsPaid(steps, crash, every) {
  const stretch = n => crash ? ((1 - crash) ** -n - 1) / crash : n;
  return Math.floor(steps / every) * stretch(every) + stretch(steps % every);
}

Object.assign(PLAY, {
  crash_cost(el) {
    const names = ['Never interrupted', 'With checkpoints', 'Starting again'], n = x => x < 1e6 ? Math.round(x).toLocaleString('en-GB') : 'over a million', cash = x => x >= 1e6 ? 'over a million dollars' : x >= 100 ? `$${Math.round(x).toLocaleString('en-GB')}` : `$${x.toFixed(2)}`;
    panel(el, `<h3>How many steps do you pay for?</h3><p>On average, for one job. A step costs 6.5 cents.</p><div class="bars">${names.map((name, i) => `<span>${name}</span><i data-b="${i}"${i ? ' class="hot"' : ''}></i><output data-o="b${i}"></output>`).join('')}</div><div class="row">${range('steps', 'Steps in the job', 5, 200, 100, 5)}${range('crash', 'Steps that get cut off', 0, 5, 2, .5)}${range('every', 'A checkpoint after every', 1, 50, 1)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const p = v.crash / 100, paid = [v.steps, stepsPaid(v.steps, p, v.every), stepsPaid(v.steps, p, v.steps)], most = Math.max(...paid);
      paid.forEach((x, i) => { $(`[data-b="${i}"]`, el).style.width = `${100 * x / most}%`; out('b' + i, n(x)); });
      out('steps', v.steps); out('crash', v.crash + '%'); out('every', v.every == 1 ? 'step' : `${v.every} steps`);
      const saved = (paid[2] - paid[1]) * .065;
      say(!p ? 'Nothing ever gets cut off, so checkpoints save you nothing.' : v.every >= v.steps ? 'There’s no checkpoint before the end, so every crash starts the job again.'
        : saved < .1 ? `Checkpoints save ${Math.max(0, saved * 100).toFixed(0)} cents a job. Starting again is fine.`
        : `Checkpoints save ${cash(saved)} a job. They pay for ${n(paid[1])} steps, and starting again pays for ${n(paid[2])}.`);
    });
  },
});
