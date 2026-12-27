// Chapter 19: how long a wrong note lasts, on average, for customers who ring at random. The formula is the chapter's:
// the days from a call until the first gap that's longer than the limit. If only the customer can renew it, it's the limit.
const noteLasts = ({ gap, limit, echo }) => echo ? gap * (Math.exp(limit / gap) - 1) : limit;
// Chapter 19: the share of calls that start with at least one note that isn't true
const callsMisled = ({ wrong, read }) => 1 - (1 - wrong / 100) ** read;

Object.assign(PLAY, {
  echo(el) {
    const who = [['Every two months', 60], ['Once a month', 30], ['Every two weeks', 14], ['Once a week', 7], ['Twice a week', 3.5]], most = 365;
    const time = d => d > 3650 ? 'over 10 years' : d > 730 ? `${Math.round(d / 365)} years` : `${Math.round(d)} days`;
    panel(el, `<h3>How long does a wrong note last?</h3><p>On average, by how often the customer rings. The bars stop at a year.</p><div class="bars">${who.map(([name], i) => `<span>${name}</span><i data-b="${i}"></i><output data-o="b${i}"></output>`).join('')}</div><div class="row">${range('limit', 'A note is thrown away after', 5, 90, 30, 5)}${tickbox('echo', 'What the assistant says is noted too', true)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const all = who.map(([, gap]) => noteLasts({ gap, ...v }));
      all.forEach((d, i) => { const b = $(`[data-b="${i}"]`, el); b.style.width = `${Math.min(100, 100 * d / most)}%`; b.classList.toggle('hot', d > v.limit * 1.5); out('b' + i, time(d)); });
      out('limit', `${v.limit} days`);
      say(v.echo ? `Your limit says ${v.limit} days. For a customer who rings once a week, it’s ${time(all[3])}.` : `${v.limit} days for everyone. Now the limit means what it says, however often they ring.`);
    });
  },
  reads(el) {
    const pc = n => `${Math.round(n * 100)}%`;
    panel(el, `<h3>How many calls start with something untrue?</h3><p>A hundred calls. The empty ones have at least one wrong note.</p><div class="dots">${'<i></i>'.repeat(100)}</div><div class="row">${range('wrong', 'Notes that are wrong', 0, 20, 5)}${range('read', 'Notes read in each call', 1, 40, 10)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const bad = callsMisled(v), n = Math.round(bad * 100);
      $$('.dots i', el).forEach((d, i) => d.classList.toggle('lost', i >= 100 - n));
      out('wrong', `${v.wrong}%`); out('read', v.read);
      say(`${100 - v.wrong}% of the notes are right, and ${pc(bad)} of the calls start with at least one that isn’t.`);
    });
  },
});
