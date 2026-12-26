// The front page: the quay, and then all the chapters, going down
import { scene as quay } from './figures.mjs';

// Up here the title needs the room, so the gulls fly further out
const scene = quay.replace('<g class="gull">', '<g class="gull" transform="translate(170 -60)">');

const random = (i, k) => ((Math.sin(i * k) * 43758.5453) % 1 + 1) % 1;
const stars = `<svg class="stars" viewBox="0 0 1440 500" preserveAspectRatio="xMidYMin slice" aria-hidden="true">${Array.from({ length: 60 }, (_, i) => `<circle class="star" cx="${Math.round(random(i + 1, 12.9898) * 1440)}" cy="${Math.round(random(i + 1, 78.233) * 330)}" r="${(random(i + 1, 37.719) * 1.3 + .6).toFixed(1)}"/>`).join('')}</svg>`;
const NUMBERS = { 60: 'Sixty', 50: 'Fifty' };

export function home({ info, parts, chapters, written, exercises, jobs, urlOf, q }) {
  const first = written[0], start = first ? `<a class="start" href="@/${urlOf(first)}">Start with chapter ${first.n}</a> ` : '';
  const row = c => c.md
    ? `<li><a href="@/${urlOf(c)}" data-n="${c.n}"><span class="num">${c.n}</span><span class="t">${q(c.title)}</span><span class="s">${q(c.sub)}</span><span class="bits" aria-hidden="true"><i></i><i></i><i></i></span></a></li>`
    : `<li class="soon"><span class="num">${c.n}</span><span class="t">${q(c.title)}<span class="hid">, not written yet</span></span><span class="s">${q(c.sub)}</span></li>`;
  const bands = parts.map(p => {
    const k = p.chapters.filter(c => c.md).length, all = p.chapters.length;
    return `<section class="band b${p.n}"><div class="inner"><header><h2>Part ${p.n}. ${q(p.name)}</h2><p>${p.blurb || ''}</p><p class="sofar">${k == all ? `All ${all} chapters are here.` : k ? `${k} of ${all} chapters written so far.` : 'Not written yet.'}</p></header><ol>${p.chapters.map(row).join('')}</ol></div></section>`;
  }).join('');
  return `<div class="hero">${stars}<div class="title"><h1>${info.title}</h1><p>${q(info.subtitle)}.</p><p class="go">${start}<a class="gl" href="#contents-list">See all ${chapters.length} chapters</a>${exercises.length ? ' <a class="gl" href="@/exercises.html">Go to the exercises</a>' : ''}</p><p class="since"></p></div>${scene}</div>
<div class="shallows"><section><h2>The suit works. Now it has customers.</h2><div class="pair"><p class="lede">Biscuit is a goldfish who’s read everything and remembers nothing. In the first book, you built her a suit. Now Juno has turned the sign on the workshop door to OPEN, and there’s a queue.</p><p class="lede">Jobs last for days. They wait for a signature on Thursday, and they have to survive a power cut. You build each piece that makes that work, by hand, and then you meet it in LangGraph and Temporal.</p></div></section></div>
<div class="dive" id="contents-list"><div><div class="below"><h2>${NUMBERS[chapters.length] || chapters.length} chapters, all the way down</h2></div>${bands}
<section class="bed"><h2>${first ? 'Down you go' : 'The first chapters are on their way'}</h2><p class="lede">${first ? `The first one takes about ${first.mins} minutes.` : 'What’s above is the plan. Each chapter turns into a link when it’s written.'}</p>${start}<svg class="floor" viewBox="0 0 1440 144" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><g class="weeds"><path d="M250 130c-18-26 16-38 0-66s12-34 4-52M284 132c14-22-12-34 2-54M700 134c-14-20 12-30 0-50M724 134c16-26-14-38 2-68s-8-26-2-40M905 134c12-18-10-28 2-46"/></g><path class="sand" d="M0 118c180-26 330 14 560 2s420-24 620-6 180 12 260 2v30H0z"/></svg></section></div>
<div class="line" aria-hidden="true"><div class="diver"><svg viewBox="0 0 300 400"><use href="#suit" width="300" height="400"/></svg></div></div></div>
<p class="colophon">${written.length} of ${chapters.length} chapters so far${jobs.length ? `, with ${exercises.length} exercises. All ${jobs.length} programs behind these pages were run when the book was built, and what they print is what you see` : ''}. Biscuit is pretend, so nothing here needs a key or costs any money. The programs run inside the page, and what you type stays on your computer.</p>`;
}
