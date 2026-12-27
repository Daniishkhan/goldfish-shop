// Chapter 58: how many sandboxes a day's tickets need, and what happens on a morning when they all come at once.
// Both sums are the ones in tools/chapter_sums/58.py: 40 minutes of work, 10 of tests, a working day of 480 minutes.
const sandboxNeed = ({ tickets, waits }) => ({ held: tickets * (50 + waits * 60) / 480, free: tickets * 50 / 480, asleep: tickets * waits * 60 / 480 });

function sandboxMorning({ tickets, room, keep }) {
  let queue = tickets, ready = 0, done = 0, writing = [], testing = [], used = 0;
  const steps = [];
  for (let now = 0; now <= 480; now++) {
    ready += writing.filter(t => t == now).length; done += testing.filter(t => t == now).length;
    writing = writing.filter(t => t > now); testing = testing.filter(t => t > now);
    for (;;) {
      used = writing.length + testing.length + (keep ? ready + testing.length : 0);
      if (used >= room) break;
      if (ready) { ready--; testing.push(now + 10); }
      else if (queue) { queue--; writing.push(now + 30 + queue % 21); }
      else break;
    }
    steps.push({ done, used, busy: writing.length + testing.length });
    if (done == tickets) return { steps, end: now, stuck: null };
    if (!writing.length && !testing.length) return { steps, end: null, stuck: now };
  }
  return { steps, end: null, stuck: null };
}

Object.assign(PLAY, {
  waits_58(el) {
    const n = x => Math.round(x).toLocaleString('en-GB'), names = ['If each keeps its own', 'If each lets go'];
    panel(el, `<h3>How many sandboxes does a day need?</h3><p>On average, over a working day. There’s room for 200.</p><div class="bars">${names.map((name, i) => `<span>${name}</span><i data-b="${i}"></i><output data-o="b${i}"></output>`).join('')}</div><div class="row">${range('tickets', 'Tickets a day', 100, 3000, 800, 50)}${range('waits', 'Hours that a ticket waits for people', 0, 40, 5)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = sandboxNeed(v), both = [r.held, r.free], most = Math.max(...both, 200);
      both.forEach((x, i) => { const bar = $(`[data-b="${i}"]`, el); bar.classList.toggle('hot', x > 200); bar.style.width = x / most * 100 + '%'; out('b' + i, n(x)); });
      out('tickets', n(v.tickets)); out('waits', v.waits + 'h');
      say(`${r.held <= 200 ? 'There’s room for all of them, so holding on would do.' : r.free <= 200 ? `Held on to, they need ${n(r.held)} sandboxes, and there are 200. If each lets go, ${n(r.free)} will do.` : 'Even the work itself needs more than 200 now. Letting go won’t help, and it’s time to order more room.'} About ${n(r.asleep)} jobs are asleep at any time, each of them a row and a branch.`);
    });
  },
  room_58(el) {
    const names = ['Out by ten o’clock', 'Out by noon'], clock = m => `${9 + Math.floor(m / 60)}:${String(m % 60).padStart(2, '0')}`;
    panel(el, `<h3>All at once, at nine</h3><p>How many of the changes are finished?</p><div class="bars">${names.map((name, i) => `<span>${name}</span><i data-b="${i}"></i><output data-o="b${i}"></output>`).join('')}</div><div class="row">${range('tickets', 'Tickets at nine', 50, 800, 400, 10)}${range('room', 'Room for sandboxes', 50, 800, 200, 10)}</div><div class="row">${tickbox('free', 'Each lets go before it asks for the tests')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = sandboxMorning({ tickets: v.tickets, room: v.room, keep: !v.free }), at = m => r.steps[Math.min(m, r.steps.length - 1)].done;
      [60, 180].forEach((m, i) => { $(`[data-b="${i}"]`, el).style.width = at(m) / v.tickets * 100 + '%'; out('b' + i, `${at(m)} of ${v.tickets}`); });
      out('tickets', v.tickets); out('room', v.room);
      say(r.stuck != null ? `Since ${clock(r.stuck)}, all ${v.room} sandboxes have been taken and none of them is doing anything. ${at(480)} changes are out, and there won’t be another.`
        : r.end != null ? `The last change is out at ${clock(r.end)}.${!v.free && v.tickets < v.room && v.room - v.tickets <= 10 ? ` With ${v.room - v.tickets} more tickets, there wouldn’t have been a first one.` : ''}` : `${at(480)} are out by five o’clock, and it’s still moving.`);
    });
  },
});
