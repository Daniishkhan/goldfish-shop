// Turns the book's markdown into HTML. Links inside the book are written "@/page.html#place", and made relative at the end.
import fs from 'node:fs';
import path from 'node:path';
import { figures, symbols, icon } from './figures.mjs';
import { KINDS, LINE, shown, slug } from './source.mjs';
import { uses } from './programs.mjs';
import * as shape from './shape.mjs';

const web = path.join(import.meta.dirname, '../web');
export const { highlight, esc } = new Function(fs.readFileSync(path.join(web, 'highlight.js'), 'utf8') + ';return {highlight, esc: escapeHtml}')();
export const plain = s => s.replace(/<[^>]+>/g, '').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');
export const curl = s => s.replace(/(^|[\s(\[—*]|["'])(["'])(?=\S)/g, (_, a, q) => a + (q == '"' ? '“' : '‘')).replace(/"/g, '”').replace(/'/g, '’');
export const urlOf = c => `chapters/${c.n}-${slug(c.title)}.html`;

export function maker({ chapters, terms, modules, versions, playNames, problem, todo }) {
  const needs = new Map(); // chapter -> the words that its "!needs" line asks for
  const written = n => chapters.find(c => c.n == n && c.md);
  // Code is taken out first and put back last, so that nothing inside it is touched
  function inline(s) {
    const kept = [];
    const text = s.split(/(`[^`]+`)/).map((p, i) => {
      if (/^`.+`$/.test(p)) { kept.push(`<code>${esc(p.slice(1, -1))}</code>`); return `\u0001${kept.length - 1}\u0001`; }
      const t = curl(i ? 'x' + p : p); return esc(i ? t.slice(1) : t);
    }).join('');
    return text.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>').replace(/(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])/g, '<em>$1</em>')
      .replace(/\[([^\]]+)\]\((https?:[^)\s]+)\)/g, '<a href="$2" target="_blank" rel="noopener">$1</a>')
      .replace(/\[([^\]]+)\]\(ch:(\d+)\)/g, (_, t, n) => { if (!chapters.some(c => c.n == n)) problem(`there is no chapter ${n} to link to`); return written(+n) ? `<a href="@/${urlOf(written(+n))}">${t}</a>` : t; })
      .replace(/\u0001(\d+)\u0001/g, (_, k) => kept[k]);
  }

  function chapter(c, exercises) {
    const at = `chapter ${c.n}`, bad = m => problem(`${at}: ${m}`), programs = {}, jobs = [], seen = { ask: 0, figure: 0, play: 0, wild: 0, answers: 0, exercises: 0, papers: 0, pattern: 0, pick: 0, must: 0, rest: 0, interview: 0 };
    const mine = exercises.filter(e => e.ch == c.n), outline = [], sizes = [];
    let L = c.md.replace(/<!--[\s\S]*?-->/g, '').split('\n'); let i = 0, count = 0; const heads = [];
    const label = code => {
      const found = Object.keys(versions).filter(p => new RegExp(`^\\s*(from|import) ${p.replace(/-/g, '_')}\\b`, 'm').test(code)).map(p => `${p} ${versions[p]}`);
      return `Runs on your own machine${found.length ? `, with ${found.join(' and ')}` : ''}`;
    };
    const bar = (text, copy = true) => `<div class="codebar"><span>${text}</span><span class="codebtns">${copy ? '<button type="button" class="copy">Copy</button>' : ''}</span></div>`;
    const pre = code => `<pre tabindex="0"><code>${highlight(code)}</code></pre>`;
    const heading = (text, h = 2) => { let id = slug(plain(inline(text))); while (heads.includes(id)) id += '-again'; heads.push(id); outline.push({ id, h, text: inline(text) }); return `<h${h} id="${id}">${inline(text)}</h${h}>`; };
    // Turns a few lines into HTML, from inside another block
    const sub = lines => { const was = [L, i]; L = lines; i = 0; const html = blocks(); [L, i] = was; return html; };

    // ```python [local | fails | skip], with "#~ " lines at the top that run but aren't shown
    function program(flags, body, prints) {
      const known = ['local', 'fails', 'skip']; for (const f of flags) if (!known.includes(f)) bad(`"${f}" isn't a kind of program`);
      const has = f => flags.includes(f), lines = body.split('\n'); let k = 0; const hidden = [];
      while (/^#~/.test(lines[k] || '')) hidden.push(lines[k++].replace(/^#~ ?/, ''));
      const code = lines.slice(k).join('\n').trim(); if (/^#~/m.test(code)) bad('hidden "#~" lines must come first in a program');
      if (/^from fake_model import|^import fake_model/m.test(code) && has('skip')) bad('a program with the fake model can always be run');
      sizes.push([count + 1, code.split('\n').length, Math.max(...code.split('\n').map(l => l.length))]);
      const id = `p${++count}`, out = prints == null ? '' : `<div class="out"><span>${has('fails') ? 'It stops with' : 'It prints'}</span><pre tabindex="0"><code>${esc(prints)}</code></pre></div>`;
      if (has('skip')) return `<div class="code skip">${bar('Shown, not run')}${pre(code)}${out}</div>`;
      if (prints == null) bad(`program ${count} has no \`\`\`text block after it to say what it prints`);
      const whole = [hidden.join('\n'), code].filter(Boolean).join('\n\n');
      jobs.push({ name: `${at}, program ${count}`, code: whole, uses: uses(whole, modules), prints: prints ?? '', fails: has('fails'), local: has('local') });
      if (has('local')) return `<div class="code local">${bar(label(whole))}${pre(code)}${out}</div>`;
      programs[id] = { hidden: hidden.join('\n'), uses: uses(whole, modules), fails: has('fails') };
      return `<div class="code${has('fails') ? ' fail' : ''}" data-x="${id}">${bar(has('fails') ? 'Goes wrong, on purpose' : 'Python')}${pre(code)}${out}</div>`;
    }

    function bench() {
      seen.exercises++; const list = mine, mins = list.reduce((n, e) => n + e.mins, 0), many = ['', 'One', 'Two', 'Three', 'Four', 'Five', 'Six'][list.length];
      if (!list.length) return '';
      return heading('Hands on') + `<p>${inline(`${many} of them, and they rise. Together they take about ${mins} minutes. Change the marked part, ${list.every(e => e.local) ? '' : 'press **Run**, '}and go on until every check says \`ok\`.`)}</p>` + list.map(e => {
        const id = 'e' + e.n, use = uses(e.src, modules), answer = shown(e, 'solution').split(LINE)[0].trim();
        if (!e.local) programs[id] = { hidden: '', uses: use, check: true };
        for (const which of ['starter', 'solution']) jobs.push({ name: `exercise ${e.id}, ${which == 'starter' ? 'unsolved' : 'answer'}`, exercise: e, which, uses: use, local: e.local });
        return `<section class="ex" id="${id}" data-e="${e.id}" aria-labelledby="t${e.n}"><h3 id="t${e.n}"><span class="no">${e.id}</span> ${inline(e.title)}${e.mins ? ` <span class="mins">about ${e.mins} minutes</span>` : ''}</h3><div class="task">${sub(e.story.split('\n'))}</div>
<div class="code${e.local ? ' local' : ''}"${e.local ? '' : ` data-x="${id}"`}>${bar(e.local ? `${KINDS[e.kind]}. ${label(e.src)}` : KINDS[e.kind], !e.local)}${pre(shown(e, 'starter'))}${e.local ? `<p class="howto">Change <code>${e.file}</code>, and then type <code>uv run goldfish ${e.id}</code>.</p>` : ''}</div>
<details class="hint"><summary>Give me a hint</summary><p>${inline(e.hint)}</p></details><details class="hint"><summary>Show me one answer</summary><div class="code" data-answer="${id}">${pre(answer)}</div></details>
<label class="did"><input type="checkbox"><span>I’ve done this one</span></label><p class="after" hidden>${inline(e.done)}</p></section>`;
      }).join('');
    }

    function blocks(stop) {
      let o = '';
      while (i < L.length) {
        const l = L[i]; let m;
        if (stop && l.trim() == stop) { i++; return o; }
        if (!l.trim() || /^# /.test(l) || l == '!draft') { i++; continue; }
        if (m = l.match(/^!needs (.+)/)) { needs.set(c.n, m[1].split(',').map(w => w.trim()).map(w => { const t = terms.findIndex(t => t.name == w); if (t < 0 || terms[t].ch >= c.n) bad(`!needs "${w}", and glossary.txt has no such word from an earlier chapter. If that chapter isn't written yet, add the word all the same: CURRICULUM.md says which chapter it belongs to`); return t; }).filter(t => t >= 0)); i++; continue; }
        if (m = l.match(/^## (.*)/)) { if (/^Hands on$/i.test(m[1])) bad('"Hands on" comes from !exercises, so take the heading out'); o += heading(m[1]); i++; continue; }
        if (m = l.match(/^### (.*)/)) { o += heading(m[1], 3); i++; continue; }
        if (m = l.match(/^::: (pattern|pick|review|interview) ?(.*)/)) {
          const inside = []; let code = false; i++;
          while (i < L.length && (code || L[i].trim() != ':::')) { if (/^```/.test(L[i])) code = !code; inside.push(L[i++]); }
          if (i >= L.length) bad(`::: ${m[1]} is never closed`); i++;
          const r = shape[m[1]](m[2].trim(), inside, { inline, heading, sub, bad, highlight, mine });
          if (m[1] == 'pattern') { seen.pattern++; o += r; } else { o += r.html; if (m[1] == 'review') { seen.must += r.must; seen.rest += r.rest; } else seen[m[1]] += r.count; }
          continue;
        }
        if (l == '!exercises') { o += bench(); i++; continue; }
        if (m = l.match(/^!(figure|play) (\w+)$/)) {
          seen[m[1]]++; i++;
          if (m[1] == 'figure') { if (!figures[m[2]]) bad(`there's no drawing called ${m[2]}. It goes in book/build/figures/part${c.part.n}.mjs`); o += figures[m[2]] || ''; }
          else { if (!playNames.includes(m[2])) bad(`there's nothing to play with called ${m[2]}. It goes in book/web/play/${String(c.n).padStart(2, '0')}.js`); o += `<div class="play" data-play="${m[2]}"><noscript>This part is interactive, and needs JavaScript.</noscript></div>`; }
          continue;
        }
        if (m = l.match(/^```(.*)/)) {
          const grab = () => { const b = []; i++; while (i < L.length && !/^```/.test(L[i])) b.push(L[i++]); if (i >= L.length) bad('a ``` block is never closed'); i++; return b.join('\n'); };
          const [lang, ...flags] = m[1].trim().split(/\s+/), body = grab();
          if (lang != 'python') { o += `<div class="code sample"><pre tabindex="0"><code>${esc(body)}</code></pre></div>`; continue; }
          let j = i, prints = null; while (L[j] === '' || /^It (prints|stops with):$/.test(L[j] || '')) j++;
          if (/^```text\s*$/.test(L[j] || '')) { i = j; prints = grab(); }
          o += program(flags, body, prints); continue;
        }
        if (/^::: answers/.test(l)) { i++; seen.answers++; o += `<details class="answers"><summary>Compare your answers</summary><div>${blocks(':::')}</div></details>`; continue; }
        if (m = l.match(/^::: wild ?(.*)/)) {
          i++; seen.wild++; const stamp = m[1], inside = blocks(':::');
          if (!/checked \d+ \w+ \d{4}/.test(stamp)) bad('"In the wild" must say when it was checked, like "langgraph 1.3.6, checked 26 December 2026"');
          for (const [, p, v] of stamp.matchAll(/([\w-]+) (\d+[\w.]*)(?=,)/g)) if (versions[p] && versions[p] != v) bad(`"In the wild" was checked with ${p} ${v}, and pyproject.toml has ${versions[p]}`);
          seen.papers += (inside.match(/<p>(<strong>)?Paper:/g) || []).length;
          o += `<aside class="wild" aria-labelledby="in-the-wild"><h2 id="in-the-wild">In the wild</h2>${inside}<p class="stamp">${inline(stamp.replace(/checked/, 'Checked').replace(/^(.*), Checked (.*)$/, 'Checked on $2, with $1').replace(/^Checked (\d)/, 'Checked on $1'))}.</p></aside>`; continue;
        }
        if (m = l.match(/^\?> (.*)/)) { seen.ask++; o += `<aside class="ask" aria-label="Stop and think"><p>${inline(m[1])}</p></aside>`; i++; continue; }
        if (/^> ?/.test(l)) { const b = []; while (/^>/.test(L[i] || '')) b.push(L[i++].replace(/^> ?/, '')); o += `<blockquote>${b.join('\n').split(/\n\s*\n/).map(p => `<p>${p.split('\n').map(inline).join('<br>')}</p>`).join('')}</blockquote>`; continue; }
        if (/^\|/.test(l)) {
          const r = []; while (/^\|/.test(L[i] || '')) r.push(L[i++].replace(/^\||\|\s*$/g, '').split(/(?<!\\)\|/).map(x => inline(x.trim().replace(/\\\|/g, '|'))));
          const [h, , ...b] = r; if (b.some(x => x.length != h.length)) bad('a table row has the wrong number of cells');
          o += `<div class="scroller" tabindex="0" role="region" aria-label="Table"><table><thead><tr>${h.map(x => x ? `<th scope="col">${x}</th>` : '<td></td>').join('')}</tr></thead><tbody>${b.map(x => `<tr>${x.map(y => `<td>${y}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`; continue;
        }
        if (m = l.match(/^(?:(\d+)\.|-) /)) {
          const re = m[1] ? /^\d+\. (.*)/ : /^- (.*)/, items = [];
          for (;;) { let k = i; while (L[k] === '') k++; const q = (L[k] || '').match(re); if (!q || (k > i && !m[1])) break; i = k + 1; const more = [q[1]]; while (/^ +\S/.test(L[i] || '')) more.push(L[i++].trim()); items.push(`<li>${inline(more.join(' '))}</li>`); }
          o += m[1] ? `<ol${m[1] != '1' ? ` start="${m[1]}"` : ''}>${items.join('')}</ol>` : `<ul>${items.join('')}</ul>`; continue;
        }
        if (/^(:::|!|<|#{3,} )/.test(l)) { bad(`I don't know what to do with "${l.slice(0, 60)}"`); i++; continue; }
        const p = []; while (i < L.length && L[i].trim() && !/^(```|# |## |\||>|\?>|\?\? |:::|!|- |\d+\. )/.test(L[i])) p.push(L[i++]);
        if (!p.length) { bad(`I don't know what to do with "${l.slice(0, 60)}"`); i++; continue; }
        o += `<p>${inline(p.join(' '))}</p>`;
      }
      if (stop) bad(`a ${stop == ':::' ? '::: block' : 'block'} is never closed`);
      return o;
    }
    let html = blocks();

    // The shape in STYLE.md. While a chapter says "!draft", what's missing is a list of things to do, and not a problem.
    {
      const bad = m => (c.draft ? todo : problem)(`${at}: ${m}`);
      shape.check((ok, m) => ok || bad(m), { first: c == chapters[0], seen, heads, mine, needs: (needs.get(c.n) || []).length, programs: sizes });
      shape.wording(bad, [['the text', c.md], ...mine.map(e => [`exercise ${e.id}`, [e.title, e.story, e.hint, e.done].join('\n')])]);
    }
    html = link(html, c.n);
    const words = plain(html.replace(/<section class="ex"[\s\S]*?<\/section>/g, ' ')).split(/\s+/).length;
    return { html, programs, jobs, heads, outline, words, mins: Math.max(5, Math.round(words / 190)) };
  }

  // The first time an earlier chapter's word turns up, it becomes a button that recalls its meaning
  const skip = 'h2|h3|code|pre|strong|button|a|svg|table|summary|figcaption|span|noscript';
  function link(html, ch) {
    // "token" isn't a piece of text in a chapter that explains "fencing token"
    const own = needs.has(ch) ? terms.filter(g => g.ch == ch).flatMap(g => g.seen).filter(w => w.includes(' ')).flatMap(w => w.split(' ')) : [];
    terms.forEach((g, t) => {
      if (g.ch >= ch) return;
      for (const w of [...g.seen].sort((a, b) => b.length - a.length)) {
        if (own.includes(w)) continue;
        const re = new RegExp(`(^|[^\\w-])(${curl(w).replace(/[.*+?^${}()|[\]\\]/g, '\\$&')})(?![\\w-])`), parts = html.split(new RegExp(`(<(?:${skip})\\b[\\s\\S]*?</(?:${skip})>|<[^>]+>)`));
        const k = parts.findIndex(p => !p.startsWith('<') && re.test(p)); if (k < 0) continue;
        parts[k] = parts[k].replace(re, (_, a, b) => `${a}<button type="button" class="term" data-t="${t}">${b}</button>`); html = parts.join(''); break;
      }
    });
    return html;
  }

  // The words that a chapter leans on, which it names with "!needs"
  function recall(ch) {
    const list = needs.get(ch) || []; if (!list.length) return '';
    return `<aside class="recall" aria-label="What you need first"><p>You’ll need these in this chapter. Say what each one means in your own words, and then look.</p>${list.map(i => `<details><summary>${curl(terms[i].name)}</summary><p>${esc(curl(terms[i].means))} ${where(terms[i].ch)}</p></details>`).join('')}</aside>`;
  }
  const where = n => written(n) ? `<a href="@/${urlOf(written(n))}">Chapter ${n}</a>` : `Chapter ${n}`;
  return { inline, chapter, recall, where, written };
}
export { symbols, icon };
