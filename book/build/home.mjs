// The front page: one job that outlives its worker, and then all the chapters
const NUMBERS = { 60: 'Sixty', 50: 'Fifty' };
const lane = (name, cells) => `<b>${name}</b>${cells.map(([k, t, s]) => `<i class="${k}">${t}${s ? `<small>${s}</small>` : ''}</i>`).join('')}`;
const run = `<figure class="run"><div class="lanes" role="img" aria-label="Worker 1 looks up an order, chooses an amount, sends $40, and is killed. Worker 2 replays those three results from the history, emails the customer, and finishes the job.">
${lane('Worker 1', [['ran', 'look up order'], ['ran', 'choose amount'], ['ran', 'send $40'], ['dead', 'killed'], ['none', '']])}
${lane('Worker 2', [['old', 'look up order', 'from history'], ['old', 'choose amount', 'from history'], ['old', 'send $40', 'from history'], ['ran', 'email customer'], ['end', 'done']])}
</div><figcaption>One refund, two workers. The second replays what the first one did, and the money is sent once.</figcaption></figure>`;

export function home({ info, parts, chapters, written, exercises, jobs, urlOf, q }) {
  const first = written[0], start = first ? `<a class="start" href="@/${urlOf(first)}">Start with chapter ${first.n}</a> ` : '';
  const row = c => c.md
    ? `<li><a href="@/${urlOf(c)}" data-n="${c.n}"><span class="num">${c.n}</span><span class="t">${q(c.title)}</span><span class="s">${q(c.sub)}</span><span class="bits" aria-hidden="true">${'<i></i>'.repeat(exercises.filter(e => e.ch == c.n).length)}</span></a></li>`
    : `<li class="soon"><span class="num">${c.n}</span><span class="t">${q(c.title)}<span class="hid">, not written yet</span></span><span class="s">${q(c.sub)}</span></li>`;
  const bands = parts.map(p => {
    const k = p.chapters.filter(c => c.md).length, all = p.chapters.length;
    return `<section class="band b${p.n}"><div class="inner"><header><h2>Part ${p.n}. ${q(p.name)}</h2><p>${p.blurb || ''}</p><p class="sofar">${k == all ? `All ${all} chapters are here.` : k ? `${k} of ${all} chapters written so far.` : 'Not written yet.'}</p></header><ol>${p.chapters.map(row).join('')}</ol></div></section>`;
  }).join('');
  return `<div class="hero"><div class="title"><h1>${info.title}</h1><p>${q(info.subtitle)}.</p><p class="go">${start}<a class="gl" href="#contents-list">See all ${chapters.length} chapters</a>${exercises.length ? ' <a class="gl" href="@/exercises.html">Go to the exercises</a>' : ''}</p><p class="since"></p></div>${run}</div>
<div class="intro"><section><h2>The demo works. Now run it for three days.</h2><div class="pair"><p class="lede">An agent in production has to wait for an approval on Thursday, get through a deploy on Tuesday, and never send the same refund twice. The model does none of that for you.</p><p class="lede">So you build the parts that do, by hand and in Python: checkpoints, replay, retries, queues, evals. Then you meet each one in LangGraph and Temporal, and know what it’s doing.</p></div></section></div>
<div id="contents-list"><div class="below"><h2>${NUMBERS[chapters.length] || chapters.length} chapters</h2></div>${bands}</div>
<div class="last">${first ? `<p class="lede">${first.n == 1 ? 'The first chapter' : `Chapter ${first.n}`} takes about ${first.mins} minutes to read.</p>${start}` : '<p class="lede">What’s above is the plan. Each chapter turns into a link when it’s written.</p>'}</div>
<p class="colophon">${written.length} of ${chapters.length} chapters so far${jobs.length ? `, with ${exercises.length} exercises. All ${jobs.length} programs behind these pages were run when the book was built, and what they print is what you see` : ''}. The programs use a fake model that follows a script, so nothing here needs an API key or costs any money. They run inside the page, and what you type stays on your computer.</p>`;
}
