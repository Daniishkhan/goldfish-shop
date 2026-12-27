// Chapter 40: three ways to read a pile of files, in tokens of input. The same sums as in tools/chapter_sums/40.py.
function readingCost({ files, size, report, cache }) {
  const all = files * size, resent = size * files * (files - 1) / 2;
  return { all, turns: cache ? all * 1.25 + resent * 0.1 : all + resent, once: all, helpers: all + files * report };
}
// The bank's 20 loans in millions, each with its share of sales to Halden Motors. The same list as in the chapter.
const BANK = [[42, 14], [18, 0], [35, 17], [22, 0], [28, 12], [15, 0], [31, 19], [20, 0], [26, 15], [38, 0], [24, 11], [30, 0], [12, 0], [24, 16], [21, 0], [25, 0], [33, 0], [19, 0], [14, 0], [23, 0]];
function seenAbove(limit) {
  const named = BANK.filter(([, share]) => share > limit);
  return { borrowers: named.length, millions: named.reduce((sum, [loan]) => sum + loan, 0) };
}

Object.assign(PLAY, {
  contexts(el) {
    const ways = [['turns', 'One agent, file by file'], ['once', 'All of them in one call'], ['helpers', 'A helper for each file']];
    const cash = tokens => { const d = tokens * 2e-6; return d < 1 ? `${Math.round(d * 100)} cents` : `$${d.toFixed(2)}`; };
    panel(el, `<h3>Who carries the files?</h3><p>What you pay for reading, at $2 a million tokens.</p><div class="bars wide" style="--orange:var(--pale)">${ways.map(([key, name]) => `<span>${name}</span><i data-b="${key}"></i><output data-o="b-${key}"></output>`).join('')}</div><div class="row">${range('files', 'Files', 2, 100, 20, 1)}${range('size', 'One file is', 2, 60, 10, 1)}${range('report', 'One report is', 100, 5000, 500, 100)}</div><div class="row">${tickbox('cache', 'The agent uses a prompt cache')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = readingCost({ files: v.files, size: v.size * 1000, report: v.report, cache: v.cache }), most = Math.max(r.turns, r.once, r.helpers);
      const full = r.all > 1e6;
      ways.forEach(([key]) => {
        const no = full && key != 'helpers';
        $(`[data-b="${key}"]`, el).style.setProperty('--w', (no ? 0 : 100 * r[key] / (full ? r.helpers : most)) + '%');
        out('b-' + key, no ? 'too long' : cash(r[key]));
      });
      out('files', v.files); out('size', `${v.size},000 tokens`); out('report', `${v.report.toLocaleString('en')} tokens`);
      const back = v.files * v.report;
      say(full ? `The files are ${(r.all / 1e6).toFixed(1)} million tokens together, and a window holds about one million. Only the helpers can read them all. ${back > 2e5 ? `Their reports alone are ${back.toLocaleString('en')} tokens, so the orchestrator is filling up next.` : ''}`
        : `File by file costs ${(r.turns / r.helpers).toFixed(1)} times as much as helpers. One call with everything costs ${cash(r.once)}, and the helpers ${cash(r.helpers)}, so it isn’t the price that decides between those two.`);
    });
  },
  threshold(el) {
    panel(el, `<h3>When does the carmaker come into view?</h3><p>The share of the loans that stands behind Halden Motors.</p><div class="bars wide" style="--orange:var(--pale)"><span>What the committee sees</span><i data-b="seen"></i><output data-o="seen"></output><span>What’s in the files</span><i data-b="real"></i><output data-o="real"></output></div><div class="row">${range('limit', 'Only name a customer above', 0, 25, 20, 1)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const s = seenAbove(v.limit), all = seenAbove(0), pc = n => Math.round(n / 5) + '%';
      $('[data-b="seen"]', el).style.setProperty('--w', s.millions / 5 + '%'); $('[data-b="real"]', el).style.setProperty('--w', all.millions / 5 + '%');
      out('seen', pc(s.millions)); out('real', pc(all.millions)); out('limit', v.limit + '%');
      say(!s.borrowers ? 'Nobody names Halden Motors. The summary is true, and it says nothing about $210 million.'
        : s.borrowers == all.borrowers ? 'All seven borrowers are named, and the committee sees the whole $210 million.'
        : `${s.borrowers} of the 7 borrowers ${s.borrowers == 1 ? 'is' : 'are'} named, with $${s.millions} million in loans. The other $${all.millions - s.millions} million is missing, and nothing says so.`);
    });
  },
});
