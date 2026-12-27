// Chapter 59: how many clients come back in each second. The dice are simple ones with a fixed seed, so that it's the same each time.
function comeBack59(clients, wait, spread) {
  let s = 7; const dice = () => (s = (s * 48271) % 2147483647) / 2147483647, secs = Array(wait + 41).fill(0);
  for (let i = 0; i < clients; i++) secs[Math.floor(wait + dice() * spread)]++;
  return secs;
}
// Chapter 59: what 40 minutes have room for, if each problem takes six
const PROBLEMS59 = ['the edge of the minute', 'saying when to come back', 'the crowd', 'two servers', 'a shared store that’s down'];
function round59({ ask, write, bug, tidy }) {
  const left = Math.max(0, 40 - ask - write - bug - tidy);
  return { left, done: Math.min(PROBLEMS59.length, Math.floor(left / 6)) };
}

Object.assign(PLAY, {
  crowd_59(el) {
    const left = 44, wide = 660, base = 190, tall = 160;
    panel(el, `<h3>They were all told ten seconds</h3><p>Each bar is one second. All of them were refused at second 0.</p><svg class="chart" viewBox="0 0 720 224" role="img"></svg><div class="row">${range('clients', 'Clients that were refused', 100, 2000, 1000, 100)}${range('spread', 'Extra wait, by chance, up to', 0, 40, 0, 1)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const secs = comeBack59(v.clients, 10, v.spread), most = Math.max(...secs), step = wide / secs.length, last = secs.findLastIndex(n => n);
      $('svg', el).innerHTML = `<path class="axis" d="M${left} ${base}H${left + wide}"/>${secs.map((n, t) => n ? `<rect x="${left + t * step + 1}" y="${base - tall * n / most}" width="${step - 2}" height="${tall * n / most}" class="col"/>` : '').join('')}${[0, 10, 20, 30, 40, 50].map(t => `<text x="${left + t * step + step / 2}" y="${base + 24}" text-anchor="middle">${t}s</text>`).join('')}<text x="${left + 10 * step - 8}" y="${base - tall + 14}" text-anchor="end">${most.toLocaleString('en')}</text>`;
      $('svg', el).setAttribute('aria-label', `The busiest second has ${most} requests, and the last ones are back in second ${last}.`);
      out('clients', v.clients.toLocaleString('en')); out('spread', v.spread + 's');
      say(v.spread < 1 ? `All ${v.clients.toLocaleString('en')} are back in second 10.` : `The busiest second gets ${most.toLocaleString('en')}. On average it’s ${Math.round(v.clients / v.spread).toLocaleString('en')} a second, and the last ones are back in second ${last}.`);
    });
  },
  round_59(el) {
    panel(el, `<h3>Where do 40 minutes go?</h3><p>It starts as the round that was lost. Each problem takes six minutes to find, talk about and mend.</p><div class="bars wide"><span>Before you break anything</span><i data-b="0"></i><output data-o="used"></output></div><div class="row">${range('ask', 'Questions', 0, 15, 2)}${range('write', 'Until it runs', 5, 30, 19)}${range('bug', 'Finding a bug in it', 0, 15, 8)}${range('tidy', 'Tidying up', 0, 10, 6)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const { left, done } = round59(v), used = 40 - left;
      for (const k of ['ask', 'write', 'bug', 'tidy']) out(k, `${v[k]} min`);
      out('used', `${used} min`); $('[data-b="0"]', el).style.setProperty('--w', used / 40 * 100 + '%');
      const them = PROBLEMS59.slice(0, done), list = them.length > 1 ? `${them.slice(0, -1).join(', ')} and ${them.at(-1)}` : them[0];
      say(`${left} minutes left. ${done ? `You get to ${done} of the 5 problems: ${list}.` : 'You don’t get to any of the 5 problems. The interviewer has to bring them up.'}${v.ask < 3 ? ' And with so few questions, it may be the wrong thing that runs.' : v.ask > 9 ? ' They’re starting to wonder when you’ll type.' : ''}`);
    });
  },
});
