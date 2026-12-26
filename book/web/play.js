// Things to play with. A chapter asks for one with "!play name", and the build checks that it's here.
const FISH = '<svg aria-hidden="true"><use href="#fish"/></svg>';
const range = (k, label, min, max, val, step = 1) => `<label>${label} <output data-o="${k}"></output><input type="range" data-k="${k}" min="${min}" max="${max}" value="${val}" step="${step}"></label>`;
const tickbox = (k, label, on) => `<label class="check"><input type="checkbox" data-k="${k}"${on ? ' checked' : ''}><span>${label}</span></label>`;

// Draws `html`, and calls draw(values, out, say) now and after every change
function panel(el, html, draw) {
  el.innerHTML = html;
  const values = () => Object.fromEntries($$('[data-k]', el).map(i => [i.dataset.k, i.type == 'checkbox' ? i.checked : +i.value]));
  const out = (k, text) => { const o = $(`[data-o="${k}"]`, el); if (o) o.textContent = text; };
  const say = text => $('.say', el).textContent = text;
  const go = () => draw(values(), out, say);
  el.addEventListener('input', go);
  go();
  return go;
}

const PLAY = {
  // Chapter 30: read a script, cut the power, and read it again
  powercut(el) {
    const script = ['Biscuit: which town?', 'The ferry: a ticket', 'The hotel: two nights', 'Biscuit: what to pack?', 'Mr Pell: here’s the plan'];
    let place = 0, diary = 0, done = 0, tickets = 0, said = '';
    el.innerHTML = `<h3>Cut the power</h3><p>Otto reads the script, one line at a time. Everything he does for real costs time and money.</p><ol class="script"></ol><div class="row"><button class="btn" data-do="next">Read on</button><button class="btn alt" data-do="cut">Cut the power</button><button class="btn alt" data-do="again">Start again</button>${tickbox('d', 'He keeps a diary', true)}</div><p class="say" role="status"></p>`;
    const keeps = () => $('[data-k="d"]', el).checked;
    const draw = () => {
      $('.script', el).innerHTML = script.map((line, i) => `<li class="${i < place ? 'read' : ''}"><span>${line}</span><b>${i < diary ? 'in the diary' : ''}</b></li>`).join('');
      $('[data-do="next"]', el).disabled = place == script.length;
      $('[data-do="cut"]', el).disabled = place == 0 || place == script.length;
      $('.say', el).textContent = `${said} Done for real: ${done}. Ferry tickets bought: ${tickets}.`;
    };
    const start = () => { place = diary = done = tickets = 0; said = 'He’s at the top of the script.'; draw(); };
    const next = () => {
      const again = diary - place;
      if (again > 0) place = diary;
      if (place < script.length) { done++; tickets += place == 1; place++; if (keeps()) diary = place; }
      said = `${again > 0 ? '“' + Array(again).fill('done that').join(', ').replace('d', 'D') + '.” Then he' : 'He'} does line ${place}${place == script.length ? ', and that’s the end' : ''}.`;
      draw();
    };
    const cut = () => { place = 0; said = 'The lights go out, and come back. Otto’s at the top again, and remembers nothing.'; draw(); };
    el.addEventListener('click', e => ({ next, cut, again: start })[e.target.dataset.do]?.());
    el.addEventListener('change', start);
    start();
  },
  // Chapter 17: put the clock somewhere, and see what's paid for again
  clock(el) {
    const parts = [['Tools', 5000], ['Rule book', 15000], ['So far', 0], ['New card', 1000]], where = ['above the tools', 'above the rule book', 'below the rule book', 'on the newest card'];
    panel(el, `<h3>Where does the clock go?</h3><p>This is one step of a job. Orange is paid for again, and blue is read from the cache.</p><div class="bars">${parts.map(([name], i) => `<span>${name}</span><i data-b="${i}"></i><output data-o="b${i}"></output>`).join('')}</div><div class="row">${range('p', 'The clock is', 0, 3, 0)}${range('n', 'Steps so far', 2, 60, 40)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      let bill = 0, cached = 0, all = 0;
      for (let i = 0, seen = 0; i < v.n; i++) {
        const long = 20000 + 1000 * i, kept = Math.min(seen, [0, 5000, 20000, Infinity][v.p]);
        bill += (kept * .1 + (long - kept) * 1.25) * 2 / 1e6; cached += kept; all += long; seen = long;
      }
      parts[2][1] = 1000 * (v.n - 2);
      out('p', where[v.p]); out('n', v.n);
      parts.forEach(([, size], i) => {
        const bar = $(`[data-b="${i}"]`, el);
        bar.style.width = 100 * size / 60000 + '%'; bar.classList.toggle('hot', i >= v.p);
        out('b' + i, size.toLocaleString('en-GB'));
      });
      say(`${v.n} steps cost $${bill.toFixed(2)}, and the cache hit rate is ${Math.round(100 * cached / all)}%.${v.p == 3 ? ' Only the new card is paid for.' : ''}`);
    });
  },
  // Chapter 1: forty customers, and three things that decide how many go home happy
  day(el) {
    panel(el, `<h3>A day at the shop</h3><p>Forty customers come in. A job is only good if every step of it is right.</p><div class="school">${FISH.repeat(40)}</div><div class="row">${range('r', 'She’s right at each step', 90, 100, 99, .5)}${range('n', 'Steps in a job', 5, 60, 30, 5)}${range('c', 'Mistakes the suit notices', 0, 100, 0, 10)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const p = v.r / 100, step = p + (1 - p) * v.c / 100 * p, happy = Math.round(40 * step ** v.n), sad = 40 - happy;
      out('r', v.r + '%'); out('n', v.n); out('c', v.c ? v.c + '%, and she gets one more go' : 'none');
      $$('.school svg', el).forEach((f, i) => f.classList.toggle('lost', i >= happy));
      say(sad ? `${sad} of 40 go home unhappy.${v.c >= 50 && v.r < 100 ? ' The fish hasn’t changed. The suit has.' : ''}` : 'Everybody goes home happy, or near enough.');
    });
  },
  // From the Rust book's first chapter: a hundred jobs, and how many of them finish
  chain(el) {
    panel(el, `<h3>How many jobs finish?</h3><p>A hundred jobs come in. For each one, she has to get every step right.</p><div class="school">${FISH.repeat(100)}</div><div class="row">${range('r', 'Each step is right', 80, 100, 95)}${range('n', 'Steps in the job', 1, 50, 20)}${tickbox('c', 'Check each step, and try once more if it’s wrong')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const p = v.r / 100, step = v.c ? 1 - (1 - p) ** 2 : p, home = Math.round(100 * step ** v.n);
      out('r', v.r + '%'); out('n', v.n);
      $$('.school svg', el).forEach((f, i) => f.classList.toggle('lost', i >= home));
      say(`About ${home} of 100 finish without a mistake${v.c ? ', now that every step is checked.' : '.'}`);
    });
  },
};
for (const el of $$('.play')) PLAY[el.dataset.play](el);
