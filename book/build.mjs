#!/usr/bin/env node
// Makes the book. One source, three things: the site, the exercise files, and the runner's list.
//
//   node book/build.mjs            build dist/, exercises/, solutions/ and runner/list.json, running every program
//   node book/build.mjs serve      the same, and then show it at http://localhost:4180
//   node book/build.mjs browser    the same, and then run every program in the pages, in Chrome without a window
//   node book/build.mjs browser 39 only that chapter's. "1-30" works too, so two halves can run side by side
//
//   --sample   the page with every part on it, from book/sample, into dist-sample/
//   --fresh    write over exercises that somebody has been working in
import fs from 'node:fs';
import path from 'node:path';
import { curriculum, glossary, exercises as readExercises, chapterFile, slug, KINDS, LINE } from './build/source.mjs';
import { sharedCode, pins, fullFile, runAll, writeExercises } from './build/programs.mjs';
import { maker, symbols, icon, urlOf, curl as q, esc, plain } from './build/pages.mjs';
import { definitions } from './build/shape.mjs';
import { home } from './build/home.mjs';
import { serve } from './build/serve.mjs';

const args = process.argv.slice(2), command = args.find(a => !/^(--|\d)/.test(a)) || 'build', sample = args.includes('--sample');
const strange = args.filter(a => !['build', 'serve', 'browser', '--sample', '--fresh'].includes(a) && !(command == 'browser' && /^\d+(-\d+)?$/.test(a)));
if (strange.length) { console.error(`I don't know "${strange[0]}". Try: build, serve, browser, browser 39, --sample, --fresh`); process.exit(2); }

const book = import.meta.dirname, root = path.dirname(book), from = sample ? path.join(book, 'sample') : book;
const out = path.join(root, sample ? 'dist-sample/site' : 'dist'), repo = sample ? path.join(root, 'dist-sample/repo') : root;
const problems = [], problem = m => problems.push(m), todos = [], todo = m => todos.push(m), read = f => fs.readFileSync(f, 'utf8');

/* ---------- Read ---------- */
const info = JSON.parse(read(path.join(book, 'book.json'))), parts = curriculum(path.join(sample ? from : root, 'CURRICULUM.md'));
if (sample) { info.title += ': the sample'; info.store += '-sample'; }
const chapters = parts.flatMap(p => p.chapters), terms = glossary(path.join(from, 'glossary.txt')), modules = sharedCode(path.join(book, 'code')), versions = pins(root);
parts.forEach((p, i) => p.blurb = info.blurbs[i]);
for (const c of chapters) {
  const f = chapterFile(path.join(from, 'chapters'), c.n); if (!fs.existsSync(f)) continue;
  c.md = read(f); c.draft = /^!draft$/m.test(c.md);
  const title = (c.md.match(/^# (.*)/m) || [])[1]; if (title != `${c.n}. ${c.title}`) problem(`chapter ${c.n}: it's called "${title}" here, and "${c.n}. ${c.title}" in CURRICULUM.md`);
}
const written = chapters.filter(c => c.md), exercises = written.flatMap(c => readExercises(path.join(from, 'exercises'), c.n));
for (const e of exercises) e.file = `exercises/${String(e.ch).padStart(2, '0')}_${slug(chapters.find(c => c.n == e.ch).title, '_')}/${e.n}_${slug(e.title, '_')}.py`;
for (const t of terms) if (!chapters.some(c => c.n == t.ch)) problem(`glossary: "${t.name}" says chapter ${t.ch}, and there isn't one`);
definitions(problem, terms);
const shared = path.join(book, 'web'), web = f => read(path.join(shared, f));
// Each chapter's sliders are in a file of their own, and in a function of their own, so that two can use the same name inside
const play = [web('play.js'), ...fs.readdirSync(path.join(shared, 'play')).filter(f => /^\d\d\.js$/.test(f)).sort().map(f => `(() => {\n${web('play/' + f)}})();`), "for (const el of $$('.play')) PLAY[el.dataset.play](el);\n"].join('\n'), playNames = [...play.matchAll(/^  (\w+)\(el\) \{/gm)].map(m => m[1]);

/* ---------- Turn into pages, and run the programs ---------- */
const make = maker({ chapters, terms, modules, versions, playNames, problem, todo });
for (const c of written) Object.assign(c, make.chapter(c, exercises));
const jobs = written.flatMap(c => c.jobs);
for (const j of jobs) if (j.exercise) j.code = fullFile(j.exercise, j.which, modules);
await runAll(jobs, modules, root, jobs.some(j => j.local));
for (const j of jobs) {
  const say = m => problem(`${j.name}: ${m}\n${(j.out + j.err).trim().split('\n').slice(-12).map(l => '      ' + l).join('\n')}`), printed = j.out.trimEnd(), last = j.err.trim().split('\n').at(-1);
  if (j.exercise) {
    const notYet = /^not yet/m.test(j.out);
    if (j.which == 'solution') { if (j.status !== 0 || notYet || !/^ok\b/m.test(j.out)) say('the answer doesn’t pass'); else if (j.err) say('the answer passes, and complains'); }
    else if (j.status === 0) say('it passes before anybody has changed it'); else if (!notYet) say('it should fail with "not yet"');
  } else if (j.fails) { if (!j.status) say('it should go wrong, and it didn’t'); else if ([printed, last].filter(Boolean).join('\n') != j.prints.trimEnd()) say('it goes wrong in another way than the book says'); }
  else if (j.status !== 0) say(`it didn’t finish (${j.status})`); else if (j.err) say('it finishes, and complains'); else if (printed != j.prints.trimEnd()) say('it prints something else than the book says');
}

/* ---------- Write the site ---------- */
fs.rmSync(out, { recursive: true, force: true }); for (const d of ['assets/fonts', 'chapters']) fs.mkdirSync(path.join(out, d), { recursive: true });
const asset = (name, text) => fs.writeFileSync(path.join(out, 'assets', name), text);
asset('book.css', web('style.css') + web('extra.css')); asset('home.css', web('home.css'));
asset('site.js', web('site.js')); asset('programs.js', [web('highlight.js'), web('python.js'), web('run.js')].join('\n')); asset('play.js', play); asset('chapter.js', web('chapter.js'));
fs.cpSync(path.join(shared, 'fonts'), path.join(out, 'assets/fonts'), { recursive: true });
asset('icon.svg', icon);

const choices = [['size', 'Text size', [['s', 'Small'], ['m', 'Medium'], ['l', 'Large'], ['x', 'Largest']]], ['theme', 'Theme', [['auto', 'Match device'], ['light', 'Light'], ['dark', 'Dark']]]]
  .map(([n, l, o]) => `<fieldset><legend>${l}</legend><div class="seg">${o.map(([v, t]) => `<label><input type="radio" name="${n}" value="${v}"><span>${t}</span></label>`).join('')}</div></fieldset>`).join('');
const contents = n => parts.map(p => `<h3>Part ${p.n}. ${q(p.name)}</h3><ol>${p.chapters.map(c => c.md
  ? `<li><a href="@/${urlOf(c)}" data-n="${c.n}"${c.n == n ? ' aria-current="page"' : ''}><span class="num">${c.n}</span>${q(c.title)}</a></li>`
  : `<li class="soon"><span class="num">${c.n}</span><span>${q(c.title)}<span class="hid">, not written yet</span></span></li>`).join('')}</ol>`).join('');

// How many exercises each chapter has
const many = Object.fromEntries(written.map(c => [c.n, exercises.filter(e => e.ch == c.n).length]));
function page(file, { title, desc, body, cls = '', n = 0, crumb = info.title, css = [], data = {} }) {
  const up = '../'.repeat(file.split('/').length - 1), scripts = ['site.js', data.programs && 'programs.js', /class="play"/.test(body) && 'play.js', /class="(review|pick|route)"/.test(body) && 'chapter.js'].filter(Boolean);
  const all = JSON.stringify({ store: info.store, root: up, of: [written.length, exercises.length], many, ...data }).replace(/</g, '\\u003c');
  const html = `<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8"><title>${title}</title><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="${esc(desc).replace(/"/g, '&quot;')}"><meta name="robots" content="noindex">
<meta name="theme-color" content="#f4faf9" media="(prefers-color-scheme:light)"><meta name="theme-color" content="#0d2731" media="(prefers-color-scheme:dark)"><link rel="icon" href="@/assets/icon.svg" type="image/svg+xml">
<script>try{const g=k=>JSON.parse(localStorage.getItem('${info.store}.'+k)),t=g('theme'),s=g('size'),d=document.documentElement;if(t&&t!='auto')d.dataset.theme=t;if(s)d.dataset.size=s}catch{}</script>
${['book.css', ...css].map(f => `<link rel="stylesheet" href="@/assets/${f}">`).join('')}</head><body class="${cls}"${n ? ` data-n="${n}"` : ''}>
${symbols}
<a class="skip" href="#main">Skip to the text</a>
<header class="bar"><button type="button" id="open-toc">Contents</button><a class="crumb" href="@/index.html">${crumb}</a><span class="tools"><button type="button" id="open-search">Search</button><button type="button" id="open-look" popovertarget="look">Display</button></span>${n ? '<span class="along" aria-hidden="true"><i></i></span>' : ''}</header>
<main id="main">${body}</main>
<dialog id="toc" aria-labelledby="toch"><div class="dhead"><h2 id="toch">Contents</h2><button type="button" class="close">Close</button></div><nav aria-label="Contents"><p><a href="@/index.html">Front page</a> <a href="@/exercises.html">All the exercises</a> <a href="@/words.html">Words you’ve met</a></p>${contents(n)}</nav></dialog>
<dialog id="search" aria-labelledby="sh"><div class="dhead"><h2 id="sh">Search the book</h2><button type="button" class="close">Close</button></div><label for="q">Word or phrase</label><input id="q" type="search" autocomplete="off"><p id="scount" role="status"></p><ol id="hits"></ol></dialog>
<div id="look" popover><h2>Display</h2>${choices}</div><div id="card" popover role="dialog" aria-label="Meaning"></div>
<script type="application/json" id="data">${all}</script>${scripts.map(f => `<script src="@/assets/${f}"></script>`).join('')}</body></html>`;
  fs.writeFileSync(path.join(out, file), html.replace(/(href|src)="@\//g, `$1="${up}`));
}

for (const c of written) {
  const used = {}, t = {}; for (const p of Object.values(c.programs)) for (const u of [...p.uses, ...(p.check ? ['check'] : [])]) used[u] = modules[u];
  const body = make.recall(c.n) + c.html;
  for (const [, i] of body.matchAll(/class="term" data-t="(\d+)"/g)) { const w = make.written(terms[i].ch); t[i] = [q(terms[i].name), q(terms[i].means), w ? urlOf(w) : '', terms[i].ch]; }
  const next = chapters.find(x => x.n == c.n + 1), before = written.filter(x => x.n < c.n).at(-1);
  const turn = `<nav class="turn" aria-label="Next and previous chapter">${!next ? '<a class="next" href="@/index.html"><span>That’s the whole book</span><b>Back to the front page</b></a>'
    : next.md ? `<a class="next" href="@/${urlOf(next)}"><span>Next: chapter ${next.n}</span><b>${q(next.title)}</b></a>`
    : `<div class="next wait"><span>Next, when it’s written: chapter ${next.n}</span><b>${q(next.title)}</b></div>`}${before ? `<a class="prev" href="@/${urlOf(before)}"><span>${before.n == c.n - 1 ? 'Previous' : `Back to chapter ${before.n}`}</span><b>${q(before.title)}</b></a>` : ''}</nav>`;
  page(urlOf(c), {
    n: c.n, title: `${q(c.title)} | ${info.title}`, crumb: q(c.title), desc: `Chapter ${c.n}: ${q(c.sub)}.`,
    data: { terms: t, ...(Object.keys(c.programs).length ? { programs: c.programs, modules: used, line: LINE, pyodide: info.pyodide } : {}) },
    body: `<section class="chapter outlined" id="chapter"><nav class="route" aria-label="In this chapter"><p>In this chapter</p><ol>${c.outline.filter(h => h.h == 2).map(h => `<li><a href="#${h.id}">${h.text}</a></li>`).join('')}</ol></nav><article><header><p class="where">Chapter ${c.n}, from part ${c.part.n}: ${q(c.part.name)}${c.draft ? '. A draft' : ''}</p><h1 tabindex="-1">${q(c.title)}</h1><p class="sub">${q(c.sub)}. <span>About ${c.mins} minutes to read${(m => m ? `, and ${m} for the exercises` : '')(exercises.filter(e => e.ch == c.n).reduce((n, e) => n + e.mins, 0))}.</span></p>${c.heads.includes('hands-on') ? '<p class="skipto"><a href="#hands-on">Go straight to the exercises</a></p>' : ''}</header>${body}${turn}<p class="examples">The incidents in this book are made-up examples. Where one really happened, there’s a link to it.</p></article></section>`,
  });
}
const none = what => `<p>${what}</p><p><a href="@/index.html">Back to the front page</a></p>`;
page('exercises.html', {
  title: `All the exercises | ${info.title}`, crumb: 'All the exercises', desc: 'Every exercise in the book, chapter by chapter.',
  body: `<section class="chapter" id="exercises"><article><header><h1>All the exercises</h1><p class="sub">Four to six for each chapter, and each one says how long it takes. <span id="tally"></span></p></header>${exercises.length ? `<p>Every one is a small program that isn’t right yet. Change it, and go on until each check says <code>ok</code>. If you’re stuck, there’s a hint and an answer under each one.</p>${parts.map(p => {
    const has = p.chapters.filter(c => exercises.some(e => e.ch == c.n)); return !has.length ? '' : `<h2 id="part-${p.n}">Part ${p.n}. ${q(p.name)}</h2>${has.map(c => `<h3>${c.n}. ${q(c.title)}</h3><ul class="exlist">${exercises.filter(e => e.ch == c.n).map(e => `<li data-e="${e.id}"><a href="@/${urlOf(c)}#e${e.n}">${make.inline(e.title)}</a> <span>${KINDS[e.kind]}${e.mins ? `, ${e.mins} minutes` : ''}</span></li>`).join('')}</ul>`).join('')}`;
  }).join('')}` : none('There aren’t any yet. They come with the chapters.')}</article></section>`,
});
page('words.html', {
  title: `Words you’ve met | ${info.title}`, crumb: 'Words you’ve met', desc: 'Every special word in the book, in plain English, and the chapter that explains it.',
  body: `<section class="chapter" id="glossary"><article><header><h1>Words you’ve met</h1><p class="sub">Every special word in the book, and the chapter that explains it.</p></header>${terms.length ? `<p><label for="gfilter">Find a word</label><input id="gfilter" type="search" autocomplete="off"></p><dl>${[...terms].sort((a, b) => a.name.localeCompare(b.name, 'en', { sensitivity: 'base' })).map(t => `<div class="g"><dt>${q(t.name)}</dt><dd>${esc(q(t.means))} ${make.where(t.ch)}</dd></div>`).join('')}</dl><p id="gnone" hidden>No word here matches that. Try fewer letters, or use Search to look through the chapters.</p>` : none('There aren’t any yet. Each chapter adds its own.')}</article></section>`,
});
page('index.html', { title: info.title, cls: 'home', css: ['home.css'], desc: `${info.subtitle}.`, body: home({ info, parts, chapters, written, exercises, jobs, urlOf, q }) });

// The search list: one entry for each section, and one for each exercise
const text = h => plain(h.replace(/<(figure|noscript|nav|header)\b[\s\S]*?<\/\1>/g, ' ').replace(/<label class="did">[\s\S]*?<\/label>/g, ' ').replace(/<div class="codebar">[\s\S]*?<\/div>/g, ' ').replace(/<\/(p|li|h2|h3|pre|td|th|summary|div)>/g, ' $&')).replace(/\s+/g, ' ').trim(), index = [];
for (const c of written) {
  const label = `${c.n}. ${q(c.title)}`; let head = '', id = '';
  for (const s of c.html.split(/(?=<h2 id=)|(?=<section class="ex")|(?<=<\/section>)/)) {
    const e = s.match(/^<section class="ex" id="([^"]+)" data-e="([^"]+)"/), h = s.match(/^<h2 id="([^"]+)">([\s\S]*?)<\/h2>/); if (h) { id = h[1]; head = plain(h[2]); }
    const t = text(e ? s.split('<details')[0] : h ? s.slice(h[0].length) : s); if (t) index.push([urlOf(c) + (e ? '#' + e[1] : id ? '#' + id : ''), label + (e ? `, exercise ${e[2]}` : head ? `, ${head}` : ''), t]);
  }
}
asset('search.js', `// Made by the build\nconst SEARCH = ${JSON.stringify(index)};\n`);

/* ---------- Check the site ---------- */
const files = fs.readdirSync(out, { recursive: true }).map(f => f.split(path.sep).join('/')).filter(f => f.endsWith('.html')), ids = {};
for (const f of files) { const all = [...read(path.join(out, f)).matchAll(/ id="([^"]+)"/g)].map(m => m[1]); ids[f] = new Set(all); for (const i of ids[f]) if (all.filter(x => x == i).length > 1) problem(`${f}: two things are called "${i}"`); }
const lead = (f, href) => { const [p, a] = href.split('#'), to = p ? path.posix.normalize(path.posix.join(path.posix.dirname(f), p)) : f; if (!fs.existsSync(path.join(out, to)) || (a && ids[to] && !ids[to].has(a))) problem(`${f}: a link to ${href} goes nowhere`); };
let links = 0;
for (const f of files) {
  const html = read(path.join(out, f)), bare = html.replace(/<(pre|code|script|style)\b[\s\S]*?<\/\1>/g, '');
  for (const [, h] of html.replace(/<(pre|code)\b[\s\S]*?<\/\1>/g, '').matchAll(/<(?:a|link|script|img)\b[^>]*? (?:href|src)="([^"]+)"/g)) if (!/^https?:/.test(h)) { links++; lead(f, h); }
  for (const m of bare.match(/\*\*|:::|\?&gt;|\]\((?:ch:|http)|\u0001/g) || []) problem(`${f}: some markup is left over: ${m}`);
}
for (const [u] of index) lead('index.html', u);

/* ---------- The exercise files and the runner's list ---------- */
const kept = problems.length ? [] : writeExercises(repo, exercises, chapters, modules, args.includes('--fresh'));

const count = (n, one, many = one + 's') => `${n} ${n == 1 ? one : many}`;
console.log(`${written.length} of ${chapters.length} chapters${written.some(c => c.draft) ? ` (${written.filter(c => c.draft).length} still a draft)` : ''}, ${count(exercises.length, 'exercise')}, ${count(jobs.length, 'program run', 'programs run')}, ${count(files.length, 'page')}, ${count(links, 'link')} checked`);
if (todos.length) console.log(`\nStill to do, before "!draft" can go:\n${todos.map(t => '  ' + t).join('\n')}\n`);
for (const f of kept) console.log(`left alone, because you've been working in it: ${f}`);
if (problems.length) { console.error(`\n${count(problems.length, 'problem')}. The exercise files weren't touched.\n`); for (const p of problems) console.error('  ' + p); process.exit(1); }
console.log(`ok   ${path.relative(root, out)}/index.html opens by itself, without a server`);
if (command == 'serve') serve(out);
// "browser 39" or "browser 1-30 39" only tries those chapters
const ranges = args.filter(a => /^\d+(-\d+)?$/.test(a)).map(a => a.split('-').map(Number)), asked = n => !ranges.length || ranges.some(([a, b = a]) => n >= a && n <= b);
if (command == 'browser') { const { browser } = await import('./build/browser.mjs'); process.exitCode = await browser(out, written.filter(c => asked(c.n))) ? 0 : 1; }
