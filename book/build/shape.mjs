// The parts that make a page a chapter of this book, and the rules for one. STYLE.md says what each part is for.
// The first four functions each take the lines between "::: name" and ":::".
import { shown, LINE } from './source.mjs';

const CARD = ['The problem', 'The idea', 'Think of it when', "You don't need it when", "You've met it as"];
const RANK = { must: 'Fix before merging', later: 'Can wait', fine: 'Leave it alone' };

// Splits "?? one", some lines, "?? two", some lines
function questions(lines, mark, bad, where) {
  const all = []; let code = false;
  for (const l of lines) {
    if (/^```/.test(l)) code = !code;
    if (!code && l.startsWith(mark)) all.push({ head: l.slice(mark.length).trim(), body: [] });
    else if (all.length) all.at(-1).body.push(l);
    else if (l.trim()) bad(`"${l.slice(0, 50)}" in ::: ${where} comes before the first ${mark.trim()}`);
  }
  return all;
}

// ::: pattern The lease
// Five lines, always the same five, so that a reader can compare one pattern with another
export function pattern(name, lines, { inline, heading, bad }) {
  const rows = lines.filter(l => l.trim()).map(l => l.match(/^([^:]+): (.+)/) || bad(`::: pattern can't read "${l.slice(0, 50)}"`) || []);
  if (rows.map(r => r[1]).join() != CARD.join()) bad(`::: pattern needs these lines, in this order: ${CARD.join(', ')}`);
  return `<section class="pattern">${heading(`The pattern: ${name}`)}<dl>${rows.map(([, label, text]) => `<div><dt>${inline(label || '')}</dt><dd>${inline(text || '')}</dd></div>`).join('')}</dl></section>`;
}

// ::: pick A table | A managed queue
// ?? the situation, then "= A table", and then why
export function pick(arg, lines, { inline, sub, bad }) {
  const options = arg.split('|').map(s => s.trim()).filter(Boolean), all = questions(lines, '?? ', bad, 'pick'), used = new Set();
  if (options.length < 3) bad('::: pick needs at least three things to choose from');
  const items = all.map(({ head, body }) => {
    const k = body.findIndex(l => l.startsWith('= ')), mine = k < 0 ? '' : body[k].slice(2).trim();
    if (!options.includes(mine)) bad(`::: pick "${head.slice(0, 40)}" needs a line like "= ${options[0]}"`);
    used.add(mine);
    return `<li data-mine="${options.indexOf(mine)}"><p class="case">${inline(head)}</p><details class="why"><summary>What I’d pick</summary><div><p class="mine">${inline(mine)}</p>${sub(body.slice(k + 1))}</div></details></li>`;
  });
  if (used.size < 3) bad('::: pick has the same answer nearly every time');
  return { html: `<section class="pick" aria-label="Which would you pick?" data-options="${options.map(o => inline(o)).join('|')}"><ol>${items.join('')}</ol></section>`, count: all.length };
}

// Highlighted code, cut into lines, with a colour that runs over several lines opened again on each
const byLine = html => { const open = []; return html.split('\n').map(line => { const start = open.join(''); for (const [tag] of line.matchAll(/<i class="\w">|<\/i>/g)) tag == '</i>' ? open.pop() : open.push(tag); return start + line + '</i>'.repeat(open.length); }); };

// ::: review 4 worker.py
// The code is the unsolved exercise 4 of this chapter, so what you review is what you then fix.
// @ must `a piece of the first line` to `a piece of the last` | What's wrong, and then why it matters
export function review(arg, lines, { inline, sub, bad, highlight, mine }) {
  const [, no, file] = arg.match(/^(\d+) (\S+)$/) || [], e = mine[no - 1];
  if (!e) { bad('::: review needs the number of an exercise and a file name, like "::: review 4 worker.py"'); return { html: '', must: 0, rest: 0 }; }
  const code = shown(e, 'starter').split(LINE)[0].trim(), rows = code.split('\n');
  for (const r of rows) if (r.length > NARROW) bad(`::: review: a line of exercise ${e.id} is ${r.length} characters wide, and only ${NARROW} fit: "${r.trim().slice(0, 40)}"`);
  const at = text => { const on = rows.flatMap((r, i) => r.includes(text) ? [i + 1] : []); if (on.length != 1) bad(`::: review: \`${text}\` is on ${on.length} lines of exercise ${e.id}, and it has to be on one`); return on[0] || 1; };
  const all = questions(lines, '@ ', bad, 'review').map(({ head, body }) => {
    const m = head.match(/^(must|later|fine) `(.+?)`(?: to `(.+?)`)? \| (.+)$/); if (!m) { bad(`::: review can't read "@ ${head.slice(0, 60)}"`); return null; }
    const from = at(m[2]), to = m[3] ? at(m[3]) : from; if (to < from) bad(`::: review: "${m[4]}" ends before it begins`);
    return { rank: m[1], from, to, title: m[4], html: sub(body) };
  }).filter(Boolean);
  const order = Object.keys(RANK); if (all.some((f, i) => i && order.indexOf(f.rank) < order.indexOf(all[i - 1].rank))) bad('::: review goes from what matters most to what matters least: must, later, fine');
  const count = r => all.filter(f => f.rank == r).length;
  return {
    must: count('must'), rest: count('later') + count('fine'),
    html: `<section class="review" data-review="${e.id}"><div class="code sample"><div class="codebar"><span>${file}, as it was submitted</span><span class="codebtns"><button type="button" class="copy">Copy</button></span></div><pre tabindex="0"><code>${byLine(highlight(code)).map((l, i) => `<span class="ln" data-l="${i + 1}">${l || ' '}</span>`).join('\n')}</code></pre></div>
<p class="marked" role="status"></p><details class="findings"><summary>Compare with my review</summary><div><ol>${all.map(f => `<li class="${f.rank}" data-from="${f.from}" data-to="${f.to}"><h3>${inline(f.title)}</h3><p class="at"><span>${f.from == f.to ? `Line ${f.from}` : `Lines ${f.from} to ${f.to}`}</span> <b>${RANK[f.rank]}</b></p>${f.html}</li>`).join('')}</ol></div></details></section>`,
  };
}

// ::: interview The question
// ?? what they push on next, then "Checking: what they want to know", the answer, and maybe "Weaker: what falls flat"
export function interview(ask, lines, { inline, sub, bad }) {
  const all = questions(lines, '?? ', bad, 'interview').map(({ head, body }) => {
    const take = label => { const k = body.findIndex(l => l.startsWith(label + ': ')); return k < 0 ? '' : body.splice(k, 1)[0].slice(label.length + 2); };
    const checking = take('Checking'), weaker = take('Weaker'); if (!checking) bad(`::: interview "${head.slice(0, 40)}" needs a "Checking: " line`);
    return `<details><summary>${inline(head)}</summary><div><p class="checking"><b>What they’re checking</b> ${inline(checking)}</p>${sub(body)}${weaker ? `<p class="weaker"><b>What falls flat</b> ${inline(weaker)}</p>` : ''}</div></details>`;
  });
  if (!ask) bad('::: interview needs its question on the same line');
  return { html: `<section class="interview"><blockquote><p>${inline(ask)}</p></blockquote><ol>${all.map(d => `<li>${d}</li>`).join('')}</ol></section>`, count: all.length };
}

// Wording that STYLE.md rules out, as far as a machine can tell. A reader has to judge the rest.
const AVOID = [
  [/\b(somebody|someone|nobody|anybody|no one)\b/i, 'say who it is, like "the worker", "the team" or "a customer"'],
  [/\b(simply|obviously|of course|note that|needless to say)\b/i, 'leave it out'],
  [/\b(leverag\w+|utili[sz]e\w*|robust\w*|seamless\w*|powerful|production-grade|cutting-edge|crucial\w*|delve\w*|holistic\w*)\b/i, 'use a plain word, or a number'],
  [/\b(let’s dive|let's dive|in this (?:chapter|section),? we|as we saw|it(?: i|')s (?:important to|worth noting))\b/i, 'say the thing, and don\'t announce it'],
  [/—/, 'use a full stop, a comma or a colon instead of a dash'],
];
const ABSTRACT = /\b(logical|semantics?|mechanisms?|abstractions?|paradigms?|primitives?|constructs?|entity|entities|facilitat\w+|granular\w*|asynchronous\w*)\b/i;
const LONG_WORDS = 50; // words in one definition

// "text" is a list of [where, words]
export function wording(bad, text) {
  for (const [where, words] of text) {
    const prose = words.replace(/^```[\s\S]*?^```/gm, '').replace(/`[^`\n]+`/g, '').replace(/\]\([^)]*\)/g, ']');
    for (const line of prose.split('\n')) for (const [no, why] of AVOID) { const m = line.match(no); if (m) bad(`${where}: "…${line.slice(Math.max(0, m.index - 30), m.index + m[0].length + 20).trim()}…": ${why}`); }
  }
}

// The words, all of them, whether or not their chapter is written yet
export function definitions(bad, terms) {
  for (const t of terms) {
    const m = t.means.match(ABSTRACT), n = t.means.split(/\s+/).length;
    if (m) bad(`glossary: "${t.name}" is explained with "${m[0]}". Say what it's for, in words that need no explaining`);
    if (n > LONG_WORDS) bad(`glossary: "${t.name}" takes ${n} words, and ${LONG_WORDS} is the most`);
  }
}

// What a chapter has to have. The rest is up to the chapter.
export const LONGEST = 24; // lines of code that one program shows
const WIDE = 64, NARROW = 60; // characters of code that fit in a window 700 pixels wide, on the page and in a review
export function check(need, { first, seen, heads, mine, needs, programs }) {
  need(first || (needs >= 2 && needs <= 4), 'it needs a !needs line, with two to four words from earlier chapters');
  need(seen.pattern == 1, 'it needs one ::: pattern'); need(seen.ask >= 3, 'it should stop to ask the reader at least three things (?>)');
  need(seen.figure >= 1, 'it has no drawing (!figure)'); need(seen.play >= 1 && seen.play <= 3, 'it needs one to three things to play with (!play)');
  need(programs.length >= 3, 'it should be built up over at least three programs'); for (const [n, l, w] of programs) { need(l <= LONGEST, `program ${n} shows ${l} lines, and ${LONGEST} is the most. Hide what the reader has already seen, with "#~ "`); need(w <= WIDE, `program ${n} has a line of ${w} characters, and only ${WIDE} fit on the page`); }
  need(seen.wild == 1, 'it needs one "In the wild" (::: wild)'); need(seen.papers <= 1, 'it names more than one paper');
  for (const h of ['When to reach for it', 'Where it breaks down', 'Read this code', 'In the interview', 'Your turn']) need(heads.includes(h.toLowerCase().replace(/ /g, '-')), `it needs "## ${h}"`);
  need(seen.pick >= 4, 'it needs ::: pick, with four situations or more'); need(seen.must >= 3 && seen.rest >= 1, 'it needs ::: review, with at least three faults that block a merge, and one that doesn’t');
  need(seen.interview >= 5, 'it needs ::: interview, with five questions or more'); need(seen.answers >= 1, 'it needs ::: answers under "Your turn"');
  need(seen.exercises == 1 && mine.length >= 4 && mine.length <= 6, 'it needs !exercises, and four to six of them');
  need(mine[0]?.kind == 'number' && mine.at(-1)?.kind == 'build', 'its exercises should rise, from a number to a build'); need(mine.every(e => e.mins), 'each exercise needs its minutes, like "@ build 45m | Title"');
}
