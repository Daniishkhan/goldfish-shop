// Chapter 57: a search that keeps the best few of everything and then takes out what this person may not open.
// The chance that nothing is left, if what they may open has nothing to do with the question.
const nothingLeft57 = (share, found) => (1 - share / 100) ** found;

// Chapter 57: what a day of support costs. A person takes $30 an hour, and a wrong answer takes 15 minutes to put right.
function supportDay57({ alone, wrong, minutes, model }) {
  const questions = 5000, answered = questions * alone / 100, people = questions - answered, bad = answered * wrong / 100;
  return { answered, people, bad, model: questions * model / 100, handover: people * minutes / 60 * 30, repair: bad * 15 / 60 * 30, staff: people * minutes / 60 / 6 };
}

Object.assign(PLAY, {
  support_day_57(el) {
    const names = ['The model', 'People, for the rest', 'Putting wrong answers right'], money = n => `$${Math.round(n).toLocaleString('en')}`;
    panel(el, `<h3>Where does the money go?</h3><p>A day of 5,000 questions. A person costs $30 an hour, and a wrong answer takes one of them 15 minutes.</p><div class="bars">${names.map((n, i) => `<span>${n}</span><i data-b="${i}"></i><output data-o="b${i}"></output>`).join('')}</div><div class="row">${range('alone', 'Answered without a person', 0, 90, 60, 5)}${range('wrong', 'Of those, wrong', 0, 10, 2, 0.5)}</div><div class="row">${range('minutes', 'A person takes', 1, 12, 6, 0.5)}${range('model', 'The model, for each question', 1, 20, 5)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const d = supportDay57(v), parts = [d.model, d.handover, d.repair], most = Math.max(...parts, 1), all = parts.reduce((a, b) => a + b);
      parts.forEach((p, i) => { $(`[data-b="${i}"]`, el).style.width = 100 * p / most + '%'; out('b' + i, money(p)); });
      out('alone', v.alone + '%'); out('wrong', v.wrong + '%'); out('minutes', `${v.minutes} min`); out('model', `${v.model}¢`);
      say(`${money(all)} a day, or $${(all / (5000 - d.bad)).toFixed(2)} for each question that comes out right. ${Math.round(d.staff)} people take ${Math.round(d.people).toLocaleString('en')} questions, and ${Math.round(d.bad)} customers get a wrong answer.`);
    });
  },
  filter_57(el) {
    panel(el, `<h3>How often does the search come back with nothing?</h3><p>A hundred questions, each with an answer that this person may open. The search keeps the best passages of everybody’s, and only then takes out what they may not see. The empty ones find nothing.</p><div class="dots" role="img">${'<i></i>'.repeat(100)}</div><div class="row">${range('share', 'They may open', 1, 50, 1)}${range('found', 'The search keeps', 10, 1000, 50, 10)}</div><div class="row">${tickbox('first', 'Filter first')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const none = v.first ? 0 : nothingLeft57(v.share, v.found), n = Math.round(100 * none), left = v.found * v.share / 100;
      $$('.dots i', el).forEach((d, i) => d.classList.toggle('lost', i >= 100 - n)); $('.dots', el).setAttribute('aria-label', `${n} of 100 questions find nothing`);
      out('share', v.share + '%'); out('found', v.found);
      say(v.first ? `The search only looks at what they may open, so it keeps the best ${v.found} of those.` : `Of ${v.found} passages, ${left < 10 ? left.toFixed(1).replace(/\.0$/, '') : Math.round(left)} are left on average, and ${n < 1 && none > 0.0005 ? 'fewer than 1' : n} question${n == 1 ? '' : 's'} in 100 find${n == 1 ? 's' : ''} nothing at all.`);
    });
  },
});
