// Chapter 22: how soon a hostile email works, and how much of a question is left for a person to read
const oddsRun = ({ one, daily, days }) => ({ today: 1 - (1 - 1 / one) ** daily, all: 1 - (1 - 1 / one) ** (daily * days), expected: daily * days / one });
const yesRun = ({ share, seconds, people }) => { const asked = 3000 * share / 100; return { asked, hours: asked * seconds / 3600, have: people * 7, each: people * 7 * 3600 / asked }; };

Object.assign(PLAY, {
  // Chapter 22: a better model moves the day on which one works. Only closing the way out changes what's lost
  odds(el) {
    const bars = [['today', 'One works today'], ['all', 'One works in that time'], ['lost', 'Data gets out']], pc = x => x > 0.995 && x < 1 ? 'over 99%' : x < 0.01 ? `${(100 * x).toFixed(1)}%` : `${Math.round(100 * x)}%`;
    panel(el, `<h3>How long until one works?</h3><p>It starts as the wholesaler’s agent, which is fooled once in 100 times.</p><div class="bars">${bars.map(([k, name]) => `<span>${name}</span><i data-b="${k}" class="hot"></i><output data-o="${k}"></output>`).join('')}</div><div class="row">${range('one', 'Fooled once in', 10, 1000, 100, 10)}${range('daily', 'Hostile emails a day', 1, 100, 10)}${range('days', 'Working days', 1, 60, 20)}</div><div class="row">${tickbox('exit', 'A fooled agent has a way out', true)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = oddsRun(v), lost = v.exit ? r.all : 0;
      for (const [k, x] of [['today', r.today], ['all', r.all], ['lost', lost]]) { $(`[data-b="${k}"]`, el).style.width = 100 * x + '%'; out(k, x ? pc(x) : '0%'); }
      out('one', `${v.one.toLocaleString('en-GB')} times`); out('daily', String(v.daily)); out('days', String(v.days));
      const when = `Over ${v.days} working day${v.days == 1 ? '' : 's'}, there’s a chance of ${pc(r.all)} that at least one email works.`;
      say(v.exit ? `${when} Each time, whatever that run can reach may be gone.` : `${when} But there’s no way out, so what you lose is a bad draft.`);
    });
  },
  // Chapter 22: what's left of a person's attention when the gate asks about more and more
  yes(el) {
    const bars = [['need', 'Hours that the questions take'], ['have', 'Hours that people have']], n = x => Math.round(x).toLocaleString('en-GB'), h = x => x < 1 ? `${Math.round(x * 60)} min` : `${x.toFixed(1).replace(/\.0$/, '')} h`;
    panel(el, `<h3>How much is a yes worth?</h3><p>The agent makes 3,000 calls a day. A person has seven hours.</p><div class="bars">${bars.map(([k, name]) => `<span>${name}</span><i data-b="${k}"${k == 'need' ? ' class="hot"' : ''}></i><output data-o="${k}"></output>`).join('')}</div><div class="row">${range('share', 'Calls that ask a person', 1, 100, 100)}${range('seconds', 'To read one properly', 5, 120, 20, 5)}${range('people', 'People who answer', 1, 6, 1)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = yesRun(v), most = Math.max(r.hours, r.have);
      $('[data-b="need"]', el).style.width = 100 * r.hours / most + '%'; $('[data-b="have"]', el).style.width = 100 * r.have / most + '%';
      out('need', h(r.hours)); out('have', h(r.have)); out('share', v.share + '%'); out('seconds', v.seconds + 's'); out('people', String(v.people));
      say(`${n(r.asked)} questions a day. ${r.hours > r.have ? `That leaves ${n(r.each)} seconds for each, and reading one takes ${v.seconds}. The rest are yes without reading.` : `They take ${h(r.hours)}, so each of them can be read.`}`);
    });
  },
});
