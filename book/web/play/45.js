// Chapter 45: what a bad release costs. 600 runs start in an hour, and it refunds 60 in 100 where 30 would be right, at $40 each
function badRelease(share, hours, ready, both) {
  const started = 600 * hours * share / 100, decided = started * ready / 100, asleep = started - decided;
  return { asleep, before: decided * .3, after: both ? 0 : asleep * .3 };
}
// 5,000 runs a day. The number of runs on each side is the chapter's formula, runs_needed
function firstGroup(share, old, now) {
  const needed = Math.ceil(7.849 * (old * (1 - old) + now * (1 - now)) / (now - old) ** 2 - 1e-9), day = 50 * share;
  return { needed, day, days: needed / day, extra: needed * (now - old) };
}

Object.assign(PLAY, {
  // Chapter 45: go back earlier, or go back twice
  asleep_45(el) {
    const bars = ['Before going back', 'After it'], n0 = n => Math.round(n).toLocaleString('en');
    panel(el, `<h3>Take it back</h3><p>Refunds that v42 pays and shouldn’t, before the team goes back and after.</p><div class="bars">${bars.map((name, i) => `<span>${name}</span><i data-b="${i}"></i><output data-o="b${i}"></output>`).join('')}</div><div class="row">${range('hours', 'The team goes back after', 1, 8, 3)}${range('share', 'Customers who get v42', 1, 100, 100)}${range('ready', 'The photo is ready for', 1, 10, 3)}${tickbox('both', 'Take it back from the runs that are asleep, too')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = badRelease(v.share, v.hours, 100 / v.ready, v.both), most = Math.max(r.before, r.after, 1);
      [r.before, r.after].forEach((n, i) => { $(`[data-b="${i}"]`, el).style.width = 100 * n / most + '%'; out('b' + i, n0(n)); });
      out('hours', v.hours + (v.hours == 1 ? ' hour' : ' hours')); out('share', v.share + ' in 100'); out('ready', v.ready == 1 ? 'everyone' : 'one in ' + v.ready);
      say(`${n0(r.asleep)} runs are asleep on v42 when the team goes back. ${v.both ? 'They’re moved to v41, so it pays nothing more.' : r.after > r.before ? 'Most of the harm is still to come.' : 'Most of the harm is done by then.'} In all: $${n0(40 * (r.before + r.after))}.`);
    });
  },
  // Chapter 45: a bigger group is quicker, and it costs the same
  group_45(el) {
    const n0 = n => Math.round(n).toLocaleString('en');
    panel(el, `<h3>How long until you know?</h3><p>5,000 runs a day. How long it takes to tell the two releases apart, and how many extra mistakes that costs.</p><div class="row">${range('share', 'The first group', 1, 50, 1)}${range('old', 'Mistakes in the old release', 1, 30, 2)}${range('more', 'And the new one makes', 1, 30, 2)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = firstGroup(v.share, v.old / 100, (v.old + v.more) / 100), long = r.days >= 1.95 ? `${n0(r.days)} days` : r.days * 24 >= 1.5 ? `${n0(r.days * 24)} hours` : 'about an hour';
      out('share', v.share + '%'); out('old', v.old + ' in 100'); out('more', v.more + ' more');
      say(`From ${v.old}% to ${v.old + v.more}% takes ${n0(r.needed)} finished runs. This group has ${n0(r.day)} a day, so that’s ${long}. By then the new release has made ${n0(r.extra)} extra mistakes, whatever the size of the group.`);
    });
  },
});
