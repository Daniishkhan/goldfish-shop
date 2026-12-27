// Chapter 31: the shop's day. Refunds start from 8:00 until noon, 475 an hour. A deploy empties the workers' memory,
// so the jobs that had started by then are replayed when the bank's report comes. With the machine's clock that's
// after noon, so they stop until midnight. If deploy and report fall in the same hour, the deploy comes first.
function noonSums({ deploy, report, fixed }) {
  const lost = deploy <= report ? 475 * Math.max(0, Math.min(12, deploy) - 8) : 0, stuck = fixed ? 0 : lost;
  return { paid: 1900, lost, stuck, onTime: 1900 - stuck, late: stuck ? 24 - report : 0 };
}
// The chance that every one of n decisions comes out as it did before
const againSums = ({ n, same }) => { const p = same / 100; return { all: p ** n, differs: 1 - p ** n }; };

Object.assign(PLAY, {
  // Chapter 31: when the deploy comes, and how many letters are late
  noon(el) {
    panel(el, `<h3>How many letters are late?</h3><p>1,900 refunds are paid between 8:00 and noon. Their letters wait for the bank’s report.</p><div class="bars"><span>On time</span><i data-b="onTime"></i><output data-o="onTime"></output><span>Stuck</span><i data-b="stuck" class="hot"></i><output data-o="stuck"></output></div><div class="row">${range('deploy', 'The deploy is at', 8, 23, 14)}${range('report', 'The bank’s report is at', 12, 23, 18)}</div><div class="row">${tickbox('fixed', 'The clock comes from the history')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = noonSums(v), n = x => x.toLocaleString('en-US');
      for (const k of ['onTime', 'stuck']) { $(`[data-b="${k}"]`, el).style.width = `${100 * r[k] / r.paid}%`; out(k, n(r[k])); }
      out('deploy', `${v.deploy}:00`); out('report', `${v.report}:00`);
      say(r.stuck ? `${n(r.stuck)} jobs lose their place at ${v.deploy}:00. At ${v.report}:00 they’re replayed, turn the wrong way and stop. Their letters are ${r.late} ${r.late == 1 ? 'hour' : 'hours'} late, and the dashboard says 0 failed.`
        : r.lost ? `${n(r.lost)} jobs lose their place and are replayed. They’re told the time at which they paid, so they turn the same way as before, and every letter goes out at ${v.report}:00.`
        : v.deploy > v.report ? 'Nothing is late. The letters had gone out before the workers restarted, so nothing was replayed. The wrong line is still there.'
        : 'Nothing is late. No refund had started when the workers restarted.');
    });
  },
  // Chapter 31: how often does a job with n unrecorded decisions replay the same way?
  again(el) {
    const pct = p => p > 0 && p < .001 ? 'under 0.1%' : p < .1 ? `${(100 * p).toFixed(1)}%` : p < 1 && p > .995 ? `${(100 * p).toFixed(1)}%` : `${Math.round(100 * p)}%`;
    panel(el, `<h3>Will it take the same way again?</h3><p>An agent whose decisions aren’t written down is replayed, so the model is asked again.</p><div class="bars"><span>The same way</span><i data-b="all"></i><output data-o="all"></output><span>Another way</span><i data-b="differs" class="hot"></i><output data-o="differs"></output></div><div class="row">${range('n', 'Decisions in the job', 1, 60, 30)}${range('same', 'The model says the same again', 50, 100, 98)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = againSums(v), one = Math.round(1 / r.all);
      for (const k of ['all', 'differs']) { $(`[data-b="${k}"]`, el).style.width = `${100 * r[k]}%`; out(k, pct(r[k])); }
      out('n', v.n); out('same', `${v.same}%`);
      say(v.same == 100 ? `It goes the same way each time. You still pay for ${v.n == 1 ? 'the answer' : `all ${v.n} answers`} again.`
        : r.all >= .5 ? `${pct(r.differs)} of these jobs don’t fit their history after a restart. Write the answers down, and it’s none.`
        : `Only one replay in ${one < 1e6 ? one.toLocaleString('en-US') : 'more than a million'} goes the same way. Write the answers down, and they all do.`);
    });
  },
});
