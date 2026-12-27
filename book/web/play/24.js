// Chapter 24: where a month's letters end up. The rules are the ones in the chapter: 20,000 letters, some that no draft
// can fix, the others refused with the same chance on each draft, and a reviewer that may miss a bad one.
function lapsRun({ hopeless, again, drafts, missed, early }) {
  const all = 20000, bad = all * hopeless / 100, laps = early ? Math.min(drafts, 2) : drafts;
  const slipped = bad * (1 - (1 - missed / 100) ** laps), fixable = (all - bad) * (again / 100) ** drafts;
  const first = Math.round(100 * (bad * (1 - missed / 100) + (all - bad) * again / 100) / all) / 100; // the team rounds it
  return { first, person: bad - slipped + fixable, slipped, dice: all * first ** drafts, hours: (bad - slipped + fixable) / 6 };
}

Object.assign(PLAY, {
  laps(el) {
    const bars = ['Never approved', 'By the average', 'Bad, but approved'], n = x => Math.round(x).toLocaleString('en-GB');
    panel(el, `<h3>What comes out of the loop?</h3><p>20,000 letters a month. “By the average” is the team’s sum, which takes every draft for a fresh roll of the dice.</p><div class="bars">${bars.map((name, i) => `<span>${name}</span><i data-b="${i}"${i == 2 ? ' class="hot"' : ''}></i><output data-o="b${i}"></output>`).join('')}</div><div class="row">${range('drafts', 'Drafts at most', 1, 10, 5)}${range('hopeless', 'Letters that no draft can fix', 0, 10, 3)}${range('again', 'Of the others, refused each time', 5, 70, 38)}${range('missed', 'Bad letters that the reviewer misses', 0, 30, 0)}</div><div class="row">${tickbox('early', 'Stop when the note repeats')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = lapsRun(v), counts = [r.person, r.dice, r.slipped], most = Math.max(1000, ...counts);
      counts.forEach((c, i) => { $(`[data-b="${i}"]`, el).style.width = 100 * c / most + '%'; out('b' + i, n(c)); });
      out('drafts', v.drafts); out('hopeless', v.hopeless + '%'); out('again', v.again + '%'); out('missed', v.missed + '%');
      say(`${n(r.person)} letters are never approved, and by the average you’d expect ${n(r.dice)}. At ten minutes each, that’s ${n(r.hours)} hours a month for the people who get them.${r.slipped >= 0.5 ? ` ${n(r.slipped)} letters that should have been stopped are approved, because each draft is another chance to slip through.` : ''}`);
    });
  },
});
