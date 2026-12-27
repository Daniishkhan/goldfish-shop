// Chapter 5: what a strict check and a second try do to the orders whose email names no date
function doorRun({ undated, invents, again, nullable, still }) {
  const all = 400000, none = all * undated / 100;
  if (nullable) return { made: none * still / 100, refused: 0, asked: none * (100 - still) / 100, all };
  const left = none * (1 - invents / 100) ** again;
  return { made: none - left, refused: left, asked: 0, all };
}

Object.assign(PLAY, {
  // Chapter 5: watch the error rate fall while the made-up dates pile up
  door(el) {
    const bars = [['refused', 'Refused: what the chart shows'], ['made', 'Dates that no customer gave'], ['asked', 'Customers who get a question']];
    const n = x => Math.round(x).toLocaleString('en-GB'), pc = x => `${x.toFixed(2).replace(/\.?0+$/, '')}%`;
    panel(el, `<h3>Where do the orders without a date go?</h3><p>400,000 orders a month. These are the ones that don’t name a delivery date.</p><div class="bars">${bars.map(([k, name]) => `<span>${name}</span><i data-b="${k}"${k == 'made' ? ' class="hot"' : ''}></i><output data-o="${k}"></output>`).join('')}</div><div class="row">${range('undated', 'Emails without a date', 1, 10, 4)}${range('again', 'Times you ask again', 0, 5, 2)}${range('invents', 'Asked again, it makes one up', 0, 100, 80, 5)}</div><div class="row">${tickbox('nullable', 'The date may be null')}${range('still', 'It makes one up all the same', 0, 100, 5, 5)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = doorRun(v), none = r.made + r.refused + r.asked;
      bars.forEach(([k]) => { $(`[data-b="${k}"]`, el).style.width = 100 * r[k] / none + '%'; out(k, n(r[k])); });
      out('undated', v.undated + '%'); out('again', String(v.again)); out('invents', v.invents + '%'); out('still', v.still + '%');
      for (const k of ['again', 'invents']) $(`[data-k="${k}"]`, el).disabled = v.nullable;
      $('[data-k="still"]', el).disabled = !v.nullable;
      const rate = pc(100 * r.refused / r.all);
      say(v.nullable ? `Nothing is refused. ${n(r.asked)} customers are asked for a date.${r.made ? ` ${n(r.made)} dates are still made up, and only the email can show you which.` : ''}`
        : !r.made ? `The error rate is ${rate}. It looks bad, and every one of those errors is honest.`
        : `The error rate has fallen from ${v.undated}% to ${rate}, and ${n(r.made)} orders have a date that no customer gave.`);
    });
  },
});
