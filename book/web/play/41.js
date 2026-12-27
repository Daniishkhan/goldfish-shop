// Chapter 41: 1,000 contracts are waiting at nine, and one question comes a minute later. The rules are the ones in the
// chapter's programs: customers take turns by tokens, a bucket of 80,000, and a call takes 20 seconds.
function questionWaits({ workers, tokens, limit, first }) {
  const rate = limit / 60, size = 80000, question = 2000;
  let level = size, at = 0, asked = false, left = 1000, usedA = 0, usedB = 0;
  const take = (n, now) => { level = Math.min(size, level + (now - at) * rate) - n; at = now; return Math.max(0, -level / rate); };
  const free = Array(workers).fill(0); // sorted, the earliest first
  const back = t => { let lo = 0, hi = free.length; while (lo < hi) { const m = (lo + hi) >> 1; free[m] <= t ? lo = m + 1 : hi = m; } free.splice(lo, 0, t); };
  for (let i = 0; i < 1e6 && free.length; i++) {
    const now = free.shift();
    if (now >= 60 && !asked) { asked = true; usedB = Math.max(0, usedA - (left < 1000 ? tokens : 0)); }
    if (first) { const wait = take(0, now); if (wait > 0) { back(now + Math.max(wait, 0.1)); continue; } }
    if (asked && (usedB <= usedA - 1e-9 || !left)) { const start = first ? now : now + take(question, now); return { queue: now - 60, call: start - 60 }; }
    if (!left) { back(now + 1); continue; }
    left--; usedA += tokens;
    back(now + take(tokens, now) + 20);
  }
  return null;
}

// How long B's 200 questions take while A has a long line of contracts, in seconds
function turns({ big, small }) {
  const rate = 1e6 / 60;
  return { jobs: 200 * (big + small) / rate, tokens: 200 * small * 2 / rate, share: small / (big + small) };
}

const fewWords = s => s < 90 ? `${s < 10 ? Math.round(s * 10) / 10 : Math.round(s)}s` : `${Math.round(s / 6) / 10} min`;

Object.assign(PLAY, {
  waits(el) {
    panel(el, `<h3>Next in line, and still waiting</h3><p>At nine, A uploads 1,000 contracts. At 9:01, B asks one question. How long is it until the model gets it?</p><div class="bars"><span>What the queue’s dashboard says</span><i data-b="queue"></i><output data-o="queue"></output><span>What B waits</span><i class="hot" data-b="call"></i><output data-o="call"></output></div><div class="row">${range('workers', 'Workers', 10, 1000, 500, 10)}${range('tokens', 'Tokens in a contract', 10000, 80000, 40000, 5000)}${range('limit', 'The limit, a minute', 500000, 4000000, 1000000, 250000)}</div><div class="row">${tickbox('first', 'Wait first, then choose')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = questionWaits(v), most = Math.max(60, r.call);
      out('workers', v.workers); out('tokens', v.tokens.toLocaleString('en-GB')); out('limit', `${v.limit / 1e6} million`);
      for (const k of ['queue', 'call']) { $(`[data-b="${k}"]`, el).style.width = `${100 * r[k] / most}%`; out(k, fewWords(r[k])); }
      say(v.first ? `The job stays in the queue until there’s room for a call, so B is next: ${fewWords(r.call)}. More workers change nothing.`
        : r.call < 10 ? 'There’s hardly a worker waiting with a contract in its hands, so being next in the queue is as good as being next.'
        : `B is out of the queue after ${fewWords(r.queue)}, and then it waits behind the contracts that the other workers hold. The model gets it after ${fewWords(r.call)}.`);
    });
  },
  turns(el) {
    panel(el, `<h3>One turn each</h3><p>A has a long line of contracts, and B has 200 questions. The limit is a million tokens a minute. How long until B has them all?</p><div class="bars"><span>One job each</span><i class="hot" data-b="jobs"></i><output data-o="jobs"></output><span>The same tokens each</span><i data-b="tokens"></i><output data-o="tokens"></output></div><div class="row">${range('big', 'A contract', 2000, 80000, 40000, 2000)}${range('small', 'A question', 1000, 20000, 2000, 1000)}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = turns(v), most = Math.max(r.jobs, r.tokens);
      out('big', `${v.big.toLocaleString('en-GB')} tokens`); out('small', `${v.small.toLocaleString('en-GB')} tokens`);
      for (const k of ['jobs', 'tokens']) { $(`[data-b="${k}"]`, el).style.width = `${100 * r[k] / most}%`; out(k, fewWords(r[k])); }
      say(Math.abs(v.big - v.small) < 1 ? 'The jobs are the same size, so it doesn’t matter which you count.' : v.big > v.small ? `With one job each, B gets ${Math.max(1, Math.round(100 * r.share))}% of the tokens. With the same tokens each, it gets half.` : 'Now B’s jobs are the bigger ones, and one job each would give B more than half.');
    });
  },
});
