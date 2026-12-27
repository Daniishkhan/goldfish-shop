// Chapter 7: when the first words arrive, and when you know whether the answer is whole
function waitRun({ tokens, speed, first, stream, breaks }) {
  const end = first + tokens / speed, stops = breaks == null ? end : first + tokens * breaks / 100 / speed;
  const shown = stream ? first : breaks == null ? end : null; // when the reader first sees something
  const read = !stream ? 0 : Math.round(tokens * (breaks == null ? 100 : breaks) / 100);
  return { end, stops, shown, read, unchecked: stream ? stops - first : 0, share: stream ? 100 * (stops - first) / stops : 0 };
}

Object.assign(PLAY, {
  draft(el) {
    const left = 20, wide = 680, secs = n => `${n < 100 ? Math.round(n * 10) / 10 : Math.round(n)}s`;
    panel(el, `<h3>How long is it only a draft?</h3><p>Orange is text on the screen that may turn out to be half an answer. The line marks the moment when you know.</p><svg class="chart" viewBox="0 0 720 150" role="img"></svg><div class="row">${range('tokens', 'The answer is', 100, 4000, 800, 100)}${range('speed', 'Tokens a second', 10, 200, 50, 10)}${range('first', 'The first token takes', 0.2, 30, 0.6, 0.2)}</div><div class="row">${tickbox('stream', 'Stream it', true)}${tickbox('breaks', 'The connection breaks')}${range('at', 'After this much of the answer', 10, 90, 70, 10)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = waitRun({ tokens: v.tokens, speed: v.speed, first: v.first, stream: v.stream, breaks: v.breaks ? v.at : null });
      const step = [1, 2, 5, 10, 30, 60, 120].find(s => r.end / s <= 8) || 120, last = Math.ceil(r.end / step) * step, x = t => left + wide * t / last;
      const until = v.stream ? v.first : r.stops;
      $('svg', el).innerHTML = `<text x="${left}" y="20" class="who">On the screen</text><path class="hold" d="M${x(0)} 46H${x(until)}"/>${v.stream ? `<rect x="${x(v.first)}" y="32" width="${Math.max(2, x(r.stops) - x(v.first))}" height="28" rx="4" class="dotty"/>` : ''}<path class="hold" d="M${x(r.stops)} 26V84"/><text x="${Math.max(left, Math.min(x(r.stops), 700))}" y="104" text-anchor="${x(r.stops) > 360 ? 'end' : 'start'}" class="who">${v.breaks ? 'it breaks' : 'you know it’s whole'}</text><path class="axis" d="M${left} 118H${left + wide}"/>${Array.from({ length: Math.round(last / step) + 1 }, (_, i) => i * step).map(t => `<text x="${t == last ? 718 : x(t)}" y="142" text-anchor="${t == last ? 'end' : 'middle'}">${t}s</text>`).join('')}`;
      const what = v.stream ? `The first words appear after ${secs(v.first)}.` : `The screen is empty for ${secs(r.stops)}.`;
      const after = v.breaks ? (v.stream ? `The connection breaks at ${secs(r.stops)}, and by then ${r.read.toLocaleString('en')} tokens of an unfinished answer have been on the screen.` : 'Then the connection breaks. The wait was for nothing, but no half answer was shown.') : v.stream ? `The stop reason comes at ${secs(r.end)}, so for ${Math.round(r.share)}% of the time it’s a draft.` : 'Then the whole answer appears, and it has been checked.';
      $('svg', el).setAttribute('aria-label', `${what} ${after}`);
      out('tokens', `${v.tokens.toLocaleString('en')} tokens`); out('speed', v.speed); out('first', secs(v.first)); out('at', v.at + '%'); $('[data-k="at"]', el).disabled = !v.breaks;
      say(`${what} ${after}`);
    });
  },
});
