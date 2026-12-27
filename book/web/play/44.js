// Chapter 44: when to send a second copy. The waits are the ones in the chapter's program: 0.5 to 1.5 seconds,
// or 5 to 9 for the slow ones. It works out the chances, so there are no dice.
function hedgeOdds({ slow, after, lid }) {
  const over = t => { // the chance that one call takes longer than t
    const quick = Math.min(1, Math.max(0, 1.5 - t)), late = Math.min(1, Math.max(0, (9 - t) / 4));
    return (1 - slow) * quick + slow * late;
  };
  const late = over(after), copies = Math.min(late, lid), share = late ? copies / late : 0; // of the late ones, this share gets a copy
  const longer = t => t < after ? over(t) : over(t) * (1 - share + share * over(t - after));
  let low = 0, high = 9;
  for (let i = 0; i < 40; i++) { const t = (low + high) / 2; longer(t) > 0.01 + 1e-9 ? low = t : high = t; }
  return { copies, slowest: high };
}
// Refunds that no person saw, although the first model would have asked for one. 3,000 an hour, and ten hours a day
function unseen({ down, hedge, doubt }) {
  const gap = 0.20 - doubt;
  return { outage: 3000 * down * gap, month: 3000 * 10 * 30 * hedge * gap };
}

Object.assign(PLAY, {
  hedge_44(el) {
    panel(el, `<h3>When does the second copy go out?</h3><p>Orange is what you pay for twice.</p><div class="bars"><span>1 in 100 waits longer than</span><i data-b="wait"></i><output data-o="wait"></output><span>Calls that are sent twice</span><i class="hot" data-b="twice"></i><output data-o="twice"></output></div><div class="row">${range('after', 'Send a second copy after', 0, 6, 2, 0.5)}${range('slow', 'Calls that are slow', 0, 100, 5, 5)}</div><div class="row">${tickbox('lid', 'Never send more than one call in ten twice')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = hedgeOdds({ slow: v.slow / 100, after: v.after, lid: v.lid ? 0.1 : 1 }), twice = Math.round(r.copies * 100), wait = r.slowest.toFixed(1);
      $('[data-b="wait"]', el).style.width = `${r.slowest / 9 * 100}%`; $('[data-b="twice"]', el).style.width = `${twice}%`;
      out('wait', wait + 's'); out('twice', twice + '%'); out('after', v.after + 's'); out('slow', v.slow + '%');
      say(v.slow >= 50 ? (v.lid ? `Most calls are slow, so the provider has a bad day. The lid keeps the extra traffic at ${twice}%, and hedging can’t save this one.` : `Most calls are slow, and ${twice}% are sent twice. That’s extra traffic on the worst day for it.`)
        : !v.after ? `Every call ${v.lid ? 'wants a second copy, and one in ten gets it' : 'is paid for twice'}. The slowest one in a hundred waits ${wait} seconds.`
        : `The slowest one in a hundred waits ${wait} seconds, and ${twice} calls in 100 are paid for twice.`);
    });
  },
  bad_hour_44(el) {
    const n = x => Math.round(Math.abs(x)).toLocaleString('en-US');
    panel(el, `<h3>Which one does more harm?</h3><p>Refunds that no person looked at, although the first model would have asked for one. It asks in 20 cases out of 100.</p><div class="bars"><span>In the outage</span><i data-b="outage"></i><output data-o="outage"></output><span>In a month of hedging</span><i class="hot" data-b="month"></i><output data-o="month"></output></div><div class="row">${range('doubt', 'The backup asks for a person in', 0, 20, 2)}${range('down', 'The outage lasts', 0, 8, 1, 1)}${range('hedge', 'Calls that are hedged to the backup', 0, 10, 5)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = unseen({ down: v.down, hedge: v.hedge / 100, doubt: v.doubt / 100 }), most = Math.max(r.outage, r.month, 1);
      for (const k of ['outage', 'month']) { $(`[data-b="${k}"]`, el).style.width = `${r[k] / most * 100}%`; out(k, n(r[k])); }
      out('doubt', v.doubt + '%'); out('down', v.down == 1 ? '1 hour' : v.down + ' hours'); out('hedge', v.hedge + '%');
      say(v.doubt == 20 ? 'The backup asks as often as the first model does, so neither of them lets extra refunds through. That’s what the test is for.'
        : !v.hedge ? `Nothing is hedged, so the backup only does harm in the outage: ${n(r.outage)} refunds.`
        : `${n(r.outage)} in the outage, which everybody hears about. ${n(r.month)} in a month of ordinary days, which no dashboard shows.`);
    });
  },
});
