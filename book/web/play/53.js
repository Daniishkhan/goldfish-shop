// Chapter 53: the toy from the chapter. For each of 20 parts it remembers scores for six prices, and "reads" is how
// strongly it follows a price in the prompt. The prices are laid out by a rule and not by dice, so it gives the same twice.
function memoryRun({ rounds, row, fresh, stale }) {
  const N = 6, parts = 20, memory = Array.from({ length: parts }, () => Array(N).fill(0)); let reads = 5;
  const then = p => p % N, july = p => (p + 1 + p % 5) % N, late = p => (p * 7) % parts < parts * stale / 100, today = p => late(p) ? (p + 2) % N : then(p);
  const chances = (p, at) => { const e = memory[p].map((m, k) => Math.exp(m + (k == at ? reads : 0))), sum = e.reduce((a, b) => a + b); return e.map(x => x / sum); };
  for (let r = 0; r < rounds; r++) for (let p = 0; p < parts; p++) {
    const made = (r * 5 + p + Math.floor(r / N)) % N, at = !row ? -1 : fresh ? made : today(p), answer = row && fresh ? made : then(p);
    chances(p, at).forEach((c, k) => { const step = 0.1 * ((k == answer) - c); memory[p][k] += step; if (k == at) reads += step; });
  }
  const mean = f => Array.from({ length: parts }, (_, p) => f(p)).reduce((a, b) => a + b) / parts;
  return { june: mean(p => chances(p, then(p))[then(p)]), fresh: mean(p => chances(p, july(p))[july(p)]), old: mean(p => chances(p, july(p))[then(p)]) };
}
// How big an adapter is: two thin matrices beside each of two squares in 32 layers, at 2 bytes a number
const rankRun = ({ rank, branches }) => { const one = 2 * 4096 * rank * 2 * 32 * 2; return { one, all: one * branches, share: 2 * 4096 * rank / 4096 ** 2, copies: 16e9 * branches }; };

Object.assign(PLAY, {
  memory_53(el) {
    const bars = [['june', 'Right, June’s prices'], ['fresh', 'Right, new prices'], ['old', 'Old price instead']], pc = x => `${Math.round(100 * x)}%`;
    panel(el, `<h3>Does it read, or remember?</h3><p>It starts as the supplier’s model: old quotes, and no price row in the examples.</p><div class="bars">${bars.map(([k, name]) => `<span>${name}</span><i data-b="${k}"${k == 'old' ? ' class="hot"' : ''}></i><output data-o="${k}"></output>`).join('')}</div><div class="row">${range('rounds', 'Times through the examples', 0, 600, 300, 20)}${range('stale', 'Rows that don’t match the old answer', 0, 100, 50, 10)}</div><div class="row">${tickbox('row', 'Put the price row in the examples')}${tickbox('fresh', 'Make the prices up')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = memoryRun(v);
      for (const [k] of bars) { $(`[data-b="${k}"]`, el).style.width = 100 * r[k] + '%'; out(k, pc(r[k])); }
      $('[data-k="fresh"]', el).disabled = !v.row; $('[data-k="stale"]', el).disabled = !v.row || v.fresh;
      out('rounds', String(v.rounds)); out('stale', v.stale + '%');
      say(!v.rounds ? 'It hasn’t been trained yet. It follows the price in the prompt, in June and in July.'
        : r.fresh > 0.95 ? `It passes in June, and in July it still follows the prompt.${v.row && !v.fresh && !v.stale ? ' Here every row matches its answer, so reading was enough.' : ''}`
        : r.june > 0.95 ? `June’s test says ${pc(r.june)}. In July it gives the old price ${pc(r.old)} of the time, with the new one in front of it.`
        : `It even fails June’s test now and then, and in July it’s right ${pc(r.fresh)} of the time.`);
    });
  },
  rank_53(el) {
    const size = b => b >= 1e12 ? `${(b / 1e12).toFixed(1)} TB` : b >= 1e9 ? `${(b / 1e9).toFixed(1)} GB` : `${(b / 1e6).toFixed(1)} MB`;
    panel(el, `<h3>What does a style of your own weigh?</h3><p>One model of 16 GB, and an adapter for each branch.</p><div class="bars"><span>Trained whole</span><i data-b="copies" class="hot"></i><output data-o="copies"></output><span>One, and adapters</span><i data-b="lora"></i><output data-o="lora"></output></div><div class="row">${range('rank', 'Rank', 1, 64, 8)}${range('branches', 'Branches', 1, 500, 200)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = rankRun(v), lora = 16e9 + r.all, most = Math.max(r.copies, lora);
      $('[data-b="copies"]', el).style.width = 100 * r.copies / most + '%'; $('[data-b="lora"]', el).style.width = 100 * lora / most + '%';
      out('copies', size(r.copies)); out('lora', size(lora)); out('rank', String(v.rank)); out('branches', String(v.branches));
      say(`One adapter is ${size(r.one)}, and ${v.branches == 1 ? 'that' : `all ${v.branches} of them`} take${v.branches == 1 ? 's' : ''} ${size(r.all)} beside the model. Each thin pair is ${(100 * r.share).toFixed(r.share < 0.001 ? 2 : 1)}% of the square it stands beside.`);
    });
  },
});
