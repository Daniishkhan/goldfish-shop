// Chapter 51: a test for a failure that shows up once in "every" tries. "tries" is how often the test is run
function neverSeen(every, tries) {
  const looksFine = Math.pow(1 - 1 / every, tries); let enough = 1;
  while (Math.pow(1 - 1 / every, enough) > .05) enough++;
  return { looksFine, enough };
}
// Wrong answers in a week of 10,000 conversations, of which 800 were flagged. The shares are in percent
function weekOfWrong(flagged, quiet, read) {
  const seen = 800 * flagged / 100, unseen = 9200 * quiet / 100;
  return { seen, unseen, noticed: seen + unseen ? seen / (seen + unseen) : 0, findOne: 1 - Math.pow(1 - quiet / 100, read) };
}

Object.assign(PLAY, {
  // How often a broken version gets through a test, by luck alone
  tries_51(el) {
    const pc = n => n > 0 && n < .005 ? 'under 1%' : n < 1 && n > .995 ? 'over 99%' : `${Math.round(100 * n)}%`;
    panel(el, `<h3>Has it been fixed, or was it luck?</h3><p>The old version is still broken. How often does the test show it?</p><div class="bars wide"><span>You see it fail</span><i data-b="0"></i><output data-o="b0"></output></div><div class="row">${range('every', 'It goes wrong once in', 1, 20, 3)}${range('tries', 'Times that you run the test', 1, 40, 1)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const { looksFine, enough } = neverSeen(v.every, v.tries);
      $('[data-b="0"]', el).style.setProperty('--w', 100 * (1 - looksFine) + '%'); out('b0', pc(1 - looksFine));
      out('every', v.every == 1 ? '1 try, so always' : v.every + ' tries'); out('tries', v.tries);
      say(v.every == 1 ? 'It fails every time, so one run is enough.' : `The broken version passes ${v.tries == 1 ? 'its one run' : `all ${v.tries} runs`} ${pc(looksFine)} of the time. To bring that down to 5%, run it ${enough} times.`);
    });
  },
  // What the signals show, and what they can't
  noticed_51(el) {
    const n = x => Math.round(x).toLocaleString('en-US'), pc = x => `${Math.round(100 * x)}%`;
    panel(el, `<h3>Which wrong answers do you hear about?</h3><p>A week of 10,000 conversations. 800 were flagged, because the customer did something that looked unhappy. 9,200 weren’t.</p><div class="bars"><span>Wrong and flagged</span><i data-b="0"></i><output data-o="b0"></output><span>Wrong, not flagged</span><i data-b="1"></i><output data-o="b1"></output></div><div class="row">${range('flagged', 'Flagged ones that are wrong', 0, 100, 50, 5)}${range('quiet', 'Others that are wrong', 0, 20, 5)}${range('read', 'Others that you read', 0, 200, 40, 10)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const { seen, unseen, noticed, findOne } = weekOfWrong(v.flagged, v.quiet, v.read);
      [seen, unseen].forEach((x, i) => { $(`[data-b="${i}"]`, el).style.setProperty('--w', 100 * x / 1840 + '%'); out('b' + i, n(x)); });
      out('flagged', v.flagged + '%'); out('quiet', v.quiet + '%'); out('read', v.read || 'none');
      say(!(seen + unseen) ? 'Nothing was wrong this week.' : `${n(seen + unseen)} wrong answers, and the signals point at ${pc(noticed)} of them. ${!unseen ? 'There’s nothing hidden among the others.' : v.read ? `Reading ${v.read} of the others, you’d come across at least one of the hidden ones ${pc(findOne)} of the time.` : 'You aren’t reading any of the others, so nothing tells you that the rest exist.'}`);
    });
  },
});
