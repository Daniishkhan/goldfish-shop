// Chapter 56: what the design takes, against the four numbers that were agreed. The sums are the chapter's own.
// "signed" is the share of questions that get a number that finance has signed. The rest go the careful way.
function cornerSum({ signed, repair, three, judge, busiest }) {
  const ways = three ? 3 : 1, calls = 4 + (ways - 1) + (repair ? ways * 0.25 : 0) + (judge ? 1 : 0), rate = 12000 * busiest / 60, own = 1 - signed;
  const each = signed * 2 + own * calls;
  return {
    seconds: 24 + (repair ? 1 : 0) + (three ? 3 : 0) + (judge ? 4 : 0),
    queries: rate * (signed + own * ways * 8) / 60,
    tokens: rate * each * 10000 / 1e6,
    money: 12000 * 250 * each * 0.023 / 1000,
  };
}
// How many people are waiting, minute by minute from nine to five. A quarter of the day's questions come in the first hour.
function mondayQueue({ three, room }) {
  const canDo = room * 60 / 8 / (1 + 2 * three), line = [0];
  for (let m = 1; m <= 480; m++) line.push(Math.max(0, line.at(-1) + (m <= 60 ? 50 : 9000 / 420) - canDo));
  return { canDo, line };
}

Object.assign(PLAY, {
  // Chapter 56: switch the fixes on and off, and see which of the four numbers breaks
  corner_56(el) {
    const rows = [['seconds', 'Seconds to answer', 30], ['queries', 'Queries at once', 10], ['tokens', 'Million tokens a minute', 3], ['money', '$1,000 a year', 400]], n = (x, d) => (d ? x.toFixed(1) : String(Math.round(x)));
    panel(el, `<h3>Does it still fit?</h3><p>Each bar is full at twice its limit. Orange is over. A signed number skips all three fixes.</p><div class="bars">${rows.map(([k, name]) => `<span>${name}</span><i data-b="${k}"></i><output data-o="${k}"></output>`).join('')}</div><div class="row">${tickbox('repair', 'Repair a query that fails', true)}${tickbox('three', 'Ask in three ways', true)}${tickbox('judge', 'A judge reads each answer', true)}</div><div class="row">${range('signed', 'Questions with a signed number', 0, 90, 0, 5)}${range('busiest', 'Questions that come in the busiest hour', 13, 40, 25)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = cornerSum({ ...v, signed: v.signed / 100, busiest: v.busiest / 100 }), over = [];
      for (const [k, name, most] of rows) {
        const bar = $(`[data-b="${k}"]`, el), hot = r[k] > most + 1e-9, d = k == 'queries' || k == 'tokens';
        bar.style.width = Math.min(100, 50 * r[k] / most) + '%'; bar.classList.toggle('hot', hot); out(k, `${n(r[k], d)} of ${most}`);
        if (hot) over.push(name);
      }
      out('signed', v.signed + '%'); out('busiest', v.busiest + '%');
      const wait = Math.round(60 * (r.queries / 10 - 1));
      say(`${over.length ? `${['', 'One', 'Two', 'Three', 'All four'][over.length]} of the numbers ${over.length == 1 ? 'is' : 'are'} over the limit.` : 'Everything fits.'} ${wait > 0 ? `The last person to ask in the busiest hour waits ${wait} minute${wait == 1 ? '' : 's'} longer.` : r.queries > 8 ? 'But the warehouse is more than 80% full, so some people will wait.' : 'The warehouse keeps up.'}`);
    });
  },
  // Chapter 56: how many people are waiting on that Monday, from nine to five
  monday_56(el) {
    const left = 58, wide = 640, base = 214, tall = 180;
    panel(el, `<h3>Monday, from nine to five</h3><p>How many people are waiting for the warehouse. Each question is one query of 8 seconds, or three of them.</p><svg class="chart" viewBox="0 0 720 250" role="img"></svg><div class="row">${range('three', 'Questions asked in three ways', 0, 100, 100, 5)}${range('room', 'Room in the warehouse', 5, 30, 10)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const { canDo, line } = mondayQueue({ three: v.three / 100, room: v.room }), most = Math.max(...line), top = [100, 500, 2000, 5000, 10000].find(t => t >= most), x = m => left + wide * m / 480, y = q => base - tall * q / top;
      const wait = Math.round(line[60] / canDo), done = line.findIndex((q, m) => m > 60 && q < 0.5), clock = m => `${9 + Math.floor(m / 60)}:${String(m % 60).padStart(2, '0')}`;
      $('svg', el).innerHTML = `<path class="axis" d="M${left} ${base}H${left + wide}"/>${[0, 1, 2, 4, 6, 8].map(h => `<path class="axis" d="M${x(h * 60)} ${base}v6"/><text x="${h == 8 ? 712 : x(h * 60)}" y="${base + 26}" text-anchor="${h == 8 ? 'end' : 'middle'}">${9 + h}:00</text>`).join('')}<text x="${left - 8}" y="${base - tall + 5}" text-anchor="end">${top.toLocaleString('en-US')}</text><text x="${left - 8}" y="${base + 4}" text-anchor="end">0</text><path class="curve" d="${line.map((q, m) => `${m ? 'L' : 'M'}${x(m).toFixed(1)} ${y(q).toFixed(1)}`).join('')}"/>`;
      const end = most < 0.5 ? '' : done < 0 ? `At five o’clock, ${Math.round(line[480]).toLocaleString('en-US')} are still waiting.` : `The queue is gone at ${clock(done)}.`;
      out('three', v.three + '%'); out('room', `${v.room} queries`);
      const text = most < 0.5 ? `The warehouse gets through ${Math.round(canDo)} questions a minute, so no queue builds up.` : `It gets through ${Math.round(canDo)} questions a minute, and 50 arrive. At ten, ${Math.round(line[60]).toLocaleString('en-US')} people are waiting, and the last of them waits ${wait} minutes. ${end}`;
      $('svg', el).setAttribute('aria-label', text); say(text);
    });
  },
});
