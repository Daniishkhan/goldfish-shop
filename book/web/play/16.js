// Chapter 16: the input for one job, in dollars. The same sum as the chapter's cost(): 350 tokens a tool, 2,000 of
// instructions, 1,000 more of conversation each turn, and 3 tools for each search. $2 a million, 1.25 to write, 0.1 to read.
function toolBill({ tools, turns, every, how }) {
  let listed = (how == 'all' ? tools : how == 'list' ? 6 : 7) * 350, history = 1000, cached = 0, total = 0;
  for (let turn = 0; turn < turns; turn++) {
    for (const step of how != 'all' && turn % every == 0 ? ['search', 'work'] : ['work']) {
      const request = listed + 2000 + history;
      total += cached * 0.1 + (request - cached) * 1.25; cached = request;
      if (step == 'work') history += 1000;
      else if (how == 'list') { listed += 1050; cached = 0; }
      else history += 1050;
    }
  }
  return total * 2 / 1e6;
}

Object.assign(PLAY, {
  // Chapter 16: all the tools, or a search that adds to the front, or one that adds to the end
  toolbill(el) {
    const ways = [['all', 'All of them, always'], ['list', 'Found, in the tool list'], ['end', 'Found, at the end']], usd = n => `$${n.toFixed(2)}`;
    panel(el, `<h3>What does one job cost?</h3><p>The input for one job, with a prompt cache. The more teal in a bar, the dearer that way is.</p><div class="bars wide">${ways.map(([k, name]) => `<span>${name}</span><i data-b="${k}"></i><output data-o="b${k}"></output>`).join('')}</div><div class="row">${range('tools', 'Tools that are connected', 10, 300, 60, 5)}${range('turns', 'Turns in the job', 5, 80, 40, 5)}${range('every', 'Turns from one search to the next', 1, 20, 5)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const cost = Object.fromEntries(ways.map(([k]) => [k, toolBill({ ...v, how: k })])), most = Math.max(...Object.values(cost));
      ways.forEach(([k]) => { $(`[data-b="${k}"]`, el).style.setProperty('--w', cost[k] / most * 100 + '%'); out('b' + k, usd(cost[k])); });
      const searches = Math.ceil(v.turns / v.every), times = `${searches} search${searches == 1 ? '' : 'es'}`;
      out('tools', v.tools); out('turns', v.turns); out('every', v.every);
      const gap = cost.all - cost.end, small = Math.abs(gap) < 0.005;
      say(`${cost.list > cost.all ? `With ${times} in the job, adding to the tool list costs more than sending all ${v.tools} tools every time.` : `With ${times} in the job, even adding to the tool list is cheaper than sending all ${v.tools}.`} ${small ? 'Putting them at the end costs about the same as sending them all.' : gap > 0 ? `Putting them at the end saves ${usd(gap)} a job over sending them all.` : `Sending them all is the cheapest way here, by ${usd(-gap)} a job.`}`);
    });
  },
  // Chapter 16: two steps, and a dashboard that only sees the second
  shown(el) {
    const bars = ['What the dashboard says', 'What customers get'], pc = n => `${n.toFixed(1).replace(/\.0$/, '')}%`;
    panel(el, `<h3>97% of what?</h3><p>Teal is right. Orange is wrong, or never had a chance.</p><div class="bars wide">${bars.map((name, i) => `<span>${name}</span><i data-b="${i}"></i><output data-o="b${i}"></output>`).join('')}</div><div class="row">${range('seen', 'The right tool was shown', 50, 100, 88)}${range('pick', 'And then the model picked it', 50, 100, 97)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const share = [v.pick, v.seen * v.pick / 100], lost = 1000 - v.seen * 10, wrong = Math.round(v.seen * 10 * (100 - v.pick) / 100);
      share.forEach((s, i) => { $(`[data-b="${i}"]`, el).style.setProperty('--w', s + '%'); out('b' + i, pc(s)); });
      out('seen', v.seen + '%'); out('pick', v.pick + '%');
      say(`Of 1,000 jobs, ${lost} never see the right tool and ${wrong} see it and pick another. ${lost > wrong ? 'Work on the search and the descriptions first.' : lost < wrong ? 'Work on making the tools easier to tell apart first.' : lost ? 'Both steps lose the same number.' : 'Nothing is lost.'}`);
    });
  },
});
