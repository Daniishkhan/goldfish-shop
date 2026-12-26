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
