// Things to play with. A chapter asks for one with "!play name", and the build checks that it's here.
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
  // Chapter 30: run some steps, kill the worker, and pick the job up again
  crash(el) {
    const steps = ['Orders API: look up order 812', 'Model: how much to refund?', 'Payments API: send $40', 'Model: write the email', 'Email API: send it'];
    let place = 0, history = 0, calls = 0, refunds = 0, said = '';
    el.innerHTML = `<h3>Kill the worker</h3><p>One refund job, five steps. A real call costs time and money, and a replayed one doesn’t.</p><ol class="steps"></ol><div class="row"><button class="btn" data-do="next">Run the next step</button><button class="btn alt" data-do="kill">Kill the worker</button><button class="btn alt" data-do="again">Start again</button>${tickbox('d', 'Keep an event history', true)}</div><p class="say" role="status"></p>`;
    const keeps = () => $('[data-k="d"]', el).checked;
    const draw = () => {
      $('.steps', el).innerHTML = steps.map((line, i) => `<li class="${i < place ? 'did-it' : ''}"><span>${line}</span><b>${i < history ? 'in the history' : ''}</b></li>`).join('');
      $('[data-do="next"]', el).disabled = place == steps.length;
      $('[data-do="kill"]', el).disabled = place == 0 || place == steps.length;
      $('.say', el).textContent = `${said} Real calls: ${calls}. Refunds sent: ${refunds}.`;
    };
    const start = () => { place = history = calls = refunds = 0; said = 'Nothing has run yet.'; draw(); };
    const next = () => {
      const old = history - place;
      if (old > 0) place = history;
      if (place < steps.length) { calls++; refunds += place == 2; place++; if (keeps()) history = place; }
      said = `${old > 0 ? `Replayed ${old} ${old == 1 ? 'step' : 'steps'} from the history, then ran` : 'Ran'} step ${place}${place == steps.length ? ', and the job is done' : ''}.`;
      draw();
    };
    const kill = () => { place = 0; said = 'The worker is dead. A new one starts at the top, with nothing in memory.'; draw(); };
    el.addEventListener('click', e => ({ next, kill, again: start })[e.target.dataset.do]?.());
    el.addEventListener('change', start);
    start();
  },
  // Chapter 17: put the timestamp somewhere, and see what's paid for again
  clock(el) {
    const parts = [['Tools', 5000], ['System prompt', 15000], ['History', 0], ['New message', 1000]], where = ['before the tools', 'before the system prompt', 'after the system prompt', 'in the newest message'];
    panel(el, `<h3>Where does the timestamp go?</h3><p>This is one request, late in a job. Orange is paid for again, and teal is read from the cache.</p><div class="bars">${parts.map(([name], i) => `<span>${name}</span><i data-b="${i}"></i><output data-o="b${i}"></output>`).join('')}</div><div class="row">${range('p', 'The timestamp is', 0, 3, 0)}${range('n', 'Steps so far', 2, 60, 40)}</div><p class="say" role="status"></p>`, (v, out, say) => {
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
      say(`${v.n} steps cost $${bill.toFixed(2)}, and the cache hit rate is ${Math.round(100 * cached / all)}%.${v.p == 3 ? ' Only the new message is paid for in full.' : ''}`);
    });
  },
  // Chapter 1: forty jobs, and three things that decide how many of them finish
  jobs(el) {
    panel(el, `<h3>Forty jobs a day</h3><p>Each square is a job. It only finishes if every step of it is right.</p><div class="dots">${'<i></i>'.repeat(40)}</div><div class="row">${range('r', 'The model is right at each step', 90, 100, 99, .5)}${range('n', 'Steps in a job', 5, 60, 30, 5)}${range('c', 'Mistakes the harness catches', 0, 100, 0, 10)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const p = v.r / 100, step = p + (1 - p) * v.c / 100 * p, good = Math.round(40 * step ** v.n), bad = 40 - good;
      out('r', v.r + '%'); out('n', v.n); out('c', v.c ? v.c + '%, with one retry' : 'none');
      $$('.dots i', el).forEach((f, i) => f.classList.toggle('lost', i >= good));
      say(bad ? `${bad} of 40 jobs fail.${v.c >= 50 && v.r < 100 ? ' The model hasn’t changed. The harness has.' : ''}` : 'Every job finishes, or near enough.');
    });
  },
  // From the Rust book's first chapter: a hundred jobs, and how many of them finish
  chain(el) {
    panel(el, `<h3>How many jobs finish?</h3><p>Each square is a job, and it only finishes if every step is right.</p><div class="dots">${'<i></i>'.repeat(100)}</div><div class="row">${range('r', 'Each step is right', 80, 100, 95)}${range('n', 'Steps in the job', 1, 50, 20)}${tickbox('c', 'Check each step, and try once more if it’s wrong')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const p = v.r / 100, step = v.c ? 1 - (1 - p) ** 2 : p, good = Math.round(100 * step ** v.n);
      out('r', v.r + '%'); out('n', v.n);
      $$('.dots i', el).forEach((f, i) => f.classList.toggle('lost', i >= good));
      say(`About ${good} of 100 finish without a mistake${v.c ? ', now that every step is checked.' : '.'}`);
    });
  },
};
for (const el of $$('.play')) PLAY[el.dataset.play](el);
