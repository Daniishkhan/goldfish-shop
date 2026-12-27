// Chapter 34: a day of hourly runs. A run that would start while the last is still going is skipped.
// An hour's letters are "read", "lost" (no run will ever look at them) or "waiting" (a run is still to finish them).
function mailDay({ letters, seconds, atOnce, carryOn }) {
  const day = Array(24).fill(carryOn ? 'waiting' : 'lost'); let busy = 0, next = 0, runs = 0, longest = 0;
  for (let h = 0; h < 24; h++) {
    if (h * 60 < busy) continue;
    const from = carryOn ? next : h, takes = (h - from + 1) * letters * seconds / 60 / atOnce;
    busy = h * 60 + takes; runs++; longest = Math.max(longest, takes);
    for (let k = from; k <= h; k++) day[k] = carryOn && busy > 24 * 60 + 60 ? 'waiting' : 'read';
    next = h + 1;
  }
  return { day, runs, skipped: 24 - runs, longest };
}

Object.assign(PLAY, {
  // Chapter 34: at 60 minutes, half of the mail falls off a cliff
  skipped(el) {
    const names = { read: 'read', lost: 'never read', waiting: 'still waiting' };
    panel(el, `<h3>How much of the mail gets read?</h3><p>Each square is an hour of letters, from midnight to midnight. Teal has been read, or will be within the hour.</p><div class="dots" role="img" style="grid-template-columns:repeat(12,1fr)">${'<i></i>'.repeat(24)}</div><div class="row">${range('letters', 'Letters an hour', 100, 1500, 620, 20)}${range('seconds', 'Seconds to read one', 1, 20, 6)}${range('atOnce', 'Read at the same time', 1, 6, 1)}</div><div class="row">${tickbox('carryOn', 'Each run starts where the last one stopped')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = mailDay(v), missing = r.day.filter(s => s != 'read').length, takes = Math.round(v.letters * v.seconds / 60 / v.atOnce * 10) / 10;
      $$('.dots i', el).forEach((dot, i) => dot.classList.toggle('lost', r.day[i] != 'read'));
      $('.dots', el).setAttribute('aria-label', `Hours of mail that were read: ${24 - missing} of 24. ${missing ? `The others are ${names[v.carryOn ? 'waiting' : 'lost']}.` : ''}`);
      out('letters', v.letters.toLocaleString('en')); out('seconds', v.seconds + 's'); out('atOnce', String(v.atOnce));
      const hour = `An hour of letters takes ${takes} minutes. `, count = n => n.toLocaleString('en');
      say(hour + (!r.skipped ? 'No run is skipped, and every letter is read.'
        : !v.carryOn ? `${r.skipped} runs are skipped, and ${count(missing * v.letters)} letters are never read. Every run that started was successful.`
        : missing ? `${r.skipped} runs are skipped and nothing is lost, but at the end of the day ${count(missing * v.letters)} letters are still waiting. It can’t keep up.`
        : `${r.skipped} runs are skipped, and nothing is lost. The next run reads what the skipped ones would have.`));
    });
  },
});
