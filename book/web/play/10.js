// Chapter 10: what the customer gets when a booking is slower than our patience. The same sum as visits() in tools/chapter_sums/10.py
function slowBooking({ takes, limit, tries, sameKey, honest }) {
  let booked = 0, ready = 0, asked = 0;
  // A model that hears "failed" or "ask again" asks again, up to its limit
  for (; asked < tries;) {
    const now = asked * limit; asked++;
    if (!(sameKey && booked)) { booked++; ready = now + takes; }
    if (ready - now <= limit) return { booked, asked, told: 'booked' };
  }
  return { booked, asked, told: honest ? 'unknown' : 'failed' };
}

Object.assign(PLAY, {
  // Chapter 10: 200 roofs on a slow day, with and without each of the two fixes
  three_answers(el) {
    const roofs = 200, price = 150;
    panel(el, `<h3>200 roofs on a slow day</h3><p>Teal is the visit that the customer wanted. Orange is one that they didn’t.</p><div class="bars"><span>Visits that were wanted</span><i data-b="0"></i><output data-o="b0"></output><span>Visits for nothing</span><i data-b="1" class="hot"></i><output data-o="b1"></output></div><div class="row">${range('takes', 'A booking takes', 5, 120, 40, 5)}${range('limit', 'We wait for', 10, 120, 30, 5)}${range('tries', 'The model asks at most', 1, 5, 3)}</div><div class="row">${tickbox('sameKey', 'The key is made from the claim')}${tickbox('honest', 'We say “I don’t know”, not “failed”')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = slowBooking(v), extra = roofs * (r.booked - 1), most = roofs * 4;
      [roofs, extra].forEach((n, i) => { $(`[data-b="${i}"]`, el).style.width = `${n / most * 100}%`; out('b' + i, String(n)); });
      out('takes', `${v.takes}s`); out('limit', `${v.limit}s`); out('tries', v.tries == 1 ? 'once' : `${v.tries} times`);
      const cost = extra ? `${extra} visits for nothing, or $${(extra * price).toLocaleString('en-US')}.` : 'One visit for each roof.';
      const told = r.told == 'booked' ? 'The letter says that a surveyor is coming, and that’s true.' : r.told == 'failed' ? 'The letter says that nothing could be booked, and that’s wrong.' : 'The letter says “we’ll confirm the day”, and your code has to find out which.';
      say(`${cost} ${r.told == 'booked' && r.booked > 1 ? 'The letter names one of them.' : told}`);
    });
  },
});
