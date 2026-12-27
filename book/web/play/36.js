// Chapter 36: a booking that arrives after we've stopped waiting for it. All times are in seconds.
function lateRun({ limit, lands, again, mark }) {
  if (lands <= limit) return { how: 'booked', from: lands, to: null };
  if (mark) return { how: 'refused', from: null, to: null };
  const second = again ? limit + again : null;
  if (second != null && second >= lands) return { how: 'caught', from: lands, to: second };
  return { how: 'stray', from: lands, to: null };
}
// Chapter 36: how many trips need something undone, and how many bookings are left behind
function tripRun({ steps, works, trips, late }) {
  const fails = 1 - (works / 100) ** steps, day = trips * fails;
  return { fails, day, month: day * 30, left: Math.round(day * 30 * late / 100) };
}

Object.assign(PLAY, {
  late(el) {
    const left = 40, wide = 640, end = 600, x = t => left + wide * Math.min(t, end) / end;
    panel(el, `<h3>Which gets there first?</h3><p>The top bar is how long we wait for an answer. The one below is the time that the hotel has a room for us.</p><svg class="chart" viewBox="0 0 720 208" role="img"></svg><div class="row">${range('limit', 'We wait for an answer for', 10, 300, 30, 10)}${range('lands', 'The booking gets there after', 10, 590, 90, 10)}</div><div class="row">${range('again', 'We cancel a second time after', 0, 300, 0, 10)}${tickbox('mark', 'The hotel remembers a cancel')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = lateRun(v), gaveUp = v.lands > v.limit, second = gaveUp && v.again ? v.limit + v.again : null, to = r.to ?? end;
      const ticks = [0, 120, 240, 360, 480, 600];
      $('svg', el).innerHTML = `<path class="axis" d="M${left} 174H${left + wide}"/>${ticks.map(t => `<path class="axis" d="M${x(t)} 174v6"/><text x="${x(t)}" y="198" text-anchor="middle">${t}s</text>`).join('')}
<text x="${left}" y="20" class="who">Us: waiting${gaveUp ? ', then we cancel' : ''}</text><rect x="${left}" y="28" width="${x(Math.min(v.limit, v.lands)) - left}" height="22" rx="4" class="col"/>${gaveUp ? `<circle cx="${x(v.limit)}" cy="39" r="6" class="beat"/>` : ''}${second != null ? `<circle cx="${x(second)}" cy="39" r="6" class="beat"/>` : ''}
<text x="${left}" y="98" class="who">The hotel: ${{ booked: 'a room for a real trip', refused: 'no room, the booking is refused', caught: 'a room, until the second cancel', stray: 'a room for a trip that’s closed' }[r.how]}</text>${r.from == null ? '' : `<rect x="${x(r.from)}" y="106" width="${Math.max(2, x(to) - x(r.from))}" height="22" rx="4" class="${r.how == 'booked' ? 'col' : 'dotty'}"/>`}`;
      out('limit', `${v.limit}s`); out('lands', `${v.lands}s`); out('again', v.again ? `${v.again}s` : 'never');
      const words = {
        booked: `The answer comes after ${v.lands} seconds, while we’re still waiting. There’s nothing to undo.`,
        refused: `Our cancel gets there first, and the hotel remembers it. When the booking arrives after ${v.lands} seconds, it’s refused.`,
        caught: `The first cancel finds nothing. The booking arrives after ${v.lands} seconds, and the second cancel finds it after ${second}.`,
        stray: `The cancel${second != null ? 's find' : ' finds'} nothing, and the booking arrives after ${v.lands} seconds. The trip is closed, and we pay $200 for a room that stays empty.`,
      };
      say(words[r.how]);
      $('svg', el).setAttribute('aria-label', words[r.how]);
    });
  },
  trips(el) {
    const n = x => Math.round(x).toLocaleString('en-GB');
    panel(el, `<h3>How often does a trip have to be undone?</h3><p>Teal is a trip where everything was booked. Orange needs something undone.</p><div class="bars wide"><span>Out of all trips</span><i data-b="ok"></i><output data-o="ok"></output></div><div class="row">${range('steps', 'Bookings in a trip', 1, 12, 5)}${range('works', 'Each one works', 90, 99.9, 98, 0.1)}</div><div class="row">${range('trips', 'Trips a day', 100, 5000, 1000, 100)}${range('late', 'Failures that are only slow', 0, 50, 10)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = tripRun(v);
      $('[data-b="ok"]', el).style.setProperty('--w', 100 * (1 - r.fails) + '%');
      out('ok', `${(100 * (1 - r.fails)).toFixed(1)}%`); out('steps', String(v.steps)); out('works', `${v.works.toFixed(1)}%`); out('trips', n(v.trips)); out('late', `${v.late}%`);
      say(`${(100 * r.fails).toFixed(1)}% of trips need something undone: ${n(r.day)} a day, and ${n(r.month)} a month. ${r.left ? `If ${v.late}% of those were only slow, ${n(r.left)} bookings a month are left behind. At $200 each, that’s $${n(r.left * 200)}.` : 'None of those was only slow, so nothing is left behind.'}`);
    });
  },
});
