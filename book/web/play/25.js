// Chapter 25: one slow branch makes the whole step slow. "slow" is the share of checks that are slow, "branches" how many
// there are in one report, and the two times are in seconds.
const slowStep = ({ branches, slow, quick, late }) => { const share = 1 - (1 - slow) ** branches; return { share, mean: quick * (1 - share) + late * share, check: quick * (1 - slow) + late * slow }; };
// Chapter 25: `tries` around the whole step, or around each branch. How many reports are lost, and how many checks are paid for?
function retryPlace({ branches, fails, tries, inside }) {
  const works = (1 - fails) ** branches, bad = inside ? fails : 1 - works, paid = Array.from({ length: tries }, (_, i) => bad ** i).reduce((a, b) => a + b, 0) * branches;
  return { lost: inside ? 1 - (1 - fails ** tries) ** branches : bad ** tries, paid };
}

Object.assign(PLAY, {
  barrier(el) {
    const time = s => s < 60 ? `${Math.round(s)}s` : `${Math.floor(Math.round(s) / 60)} min ${Math.round(s) % 60}s`;
    panel(el, `<h3>How many reports are slow?</h3><p>100 reports. The orange ones have at least one slow check, so all of it waits.</p><div class="dots" role="img">${'<i></i>'.repeat(100)}</div><div class="row">${range('branches', 'Checks in a report', 1, 100, 20)}${range('slow', 'Checks that are slow', 0, 20, 5, 0.1)}</div><div class="row">${range('late', 'A slow one takes', 1, 10, 4)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = slowStep({ branches: v.branches, slow: v.slow / 100, quick: 30, late: v.late * 60 }), n = Math.round(100 * r.share);
      $$('.dots i', el).forEach((d, i) => d.classList.toggle('lost', i < n));
      $('.dots', el).setAttribute('aria-label', `${n} of 100 reports are slow.`);
      out('branches', v.branches); out('slow', `${v.slow}%`); out('late', `${v.late} min`);
      say(`${n} in 100 reports are slow. An average check takes ${time(r.check)}, and an average report ${time(r.mean)}.`);
    });
  },
  retryplace(el) {
    const bars = ['Reports lost', 'Checks paid for'], pc = n => n > 0 && n < .001 ? 'under 0.1%' : `${(100 * n).toFixed(n < .01 ? 2 : n < .1 ? 1 : 0).replace(/\.0+$/, '')}%`;
    panel(el, `<h3>Where do you put the retry?</h3><p>The second bar is full when every try is used up.</p><div class="bars">${bars.map((name, i) => `<span>${name}</span><i data-b="${i}"></i><output data-o="b${i}"></output>`).join('')}</div><div class="row">${range('branches', 'Checks in a report', 1, 100, 20)}${range('fails', 'Checks that fail', 0, 50, 5)}${range('tries', 'Tries', 1, 5, 3)}</div><div class="row">${tickbox('inside', 'Try only the failed check again')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = retryPlace({ ...v, fails: v.fails / 100 }), other = retryPlace({ ...v, fails: v.fails / 100, inside: !v.inside });
      [r.lost, r.paid / (v.branches * v.tries)].forEach((n, i) => { const b = $(`[data-b="${i}"]`, el); b.style.width = `${Math.max(.5, 100 * n)}%`; b.classList.toggle('hot', i == 0 && n > .05); });
      out('b0', pc(r.lost)); out('b1', r.paid < 10 ? r.paid.toFixed(1).replace(/\.0$/, '') : Math.round(r.paid)); out('branches', v.branches); out('fails', `${v.fails}%`); out('tries', v.tries);
      const cost = `$${(r.paid / 10).toFixed(2)} a report`;
      say(!v.fails ? `Nothing fails, so it doesn’t matter where the retry is. ${cost}.`
        : v.tries == 1 ? `With one try there’s nothing to place. ${pc(r.lost)} of the reports are lost.`
        : `${pc(r.lost)} of the reports are lost, at ${cost}. ${v.inside ? 'With the tries around the whole step' : 'With the tries around each check'} it would be ${pc(other.lost)}, at $${(other.paid / 10).toFixed(2)}.${v.inside && r.lost > .05 ? ' Some checks fail every time now, so mark the gaps and send the report.' : ''}`);
    });
  },
});
