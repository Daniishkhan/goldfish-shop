// Reads the book: the curriculum, the chapters, the exercises and the words.
import fs from 'node:fs';
import path from 'node:path';

const read = f => fs.readFileSync(f, 'utf8');
const two = n => String(n).padStart(2, '0');
export const LINE = '# ---- The checks: leave these as they are ----';
export const KINDS = { number: 'Change one line', bug: 'Find the bug', fill: 'Fill it in', build: 'Build it' };

// Parts and chapters come from the curriculum, so a title is only ever written down once
export function curriculum(file) {
  const parts = []; let part;
  const lines = read(file).split('\n');
  lines.forEach((l, i) => {
    let m;
    if (m = l.match(/^## Part (\d+)\. (.*)/)) parts.push(part = { n: +m[1], name: m[2], chapters: [] });
    else if (/^## /.test(l)) part = null;
    else if (part && (m = l.match(/^### (\d+)\. (.*)/))) {
      const sub = (lines[i + 1].match(/^\*(.*)\*$/) || [])[1];
      if (!sub) throw Error(`${file}: chapter ${m[1]} needs its *subtitle* on the next line`);
      part.chapters.push({ n: +m[1], title: m[2], sub: sub.replace(/\.$/, ''), part });
    }
  });
  return parts;
}

// One line for each word: chapter|name|what it means|how it appears in the text, with commas between
export function glossary(file) {
  if (!fs.existsSync(file)) return [];
  return read(file).split('\n').filter(l => l.trim() && !l.startsWith('#')).map(l => {
    const [ch, name, means, seen = ''] = l.split('|');
    if (!means) throw Error(`${file}: "${l}" should be chapter|name|meaning|how it appears`);
    return { ch: +ch, name, means, seen: seen.split(',').map(s => s.trim()).filter(Boolean) };
  });
}

// "@ kind | Title", the story, a ``` program, "hint:" and "done:". In a deep chapter it's "@ kind 30m | Title", with the minutes.
// In a program, "-|" lines are only in the unsolved file, "+|" lines only in the answer, and "//////" is where the checks begin.
export function exercises(dir, n) {
  const file = path.join(dir, two(n) + '.txt');
  if (!fs.existsSync(file)) return [];
  return read(file).split(/^(?=@ )/m).filter(b => b.startsWith('@ ')).map((block, i) => {
    const id = `${n}.${i + 1}`, m = block.match(/^@ (\w+)( local)?(?: (\d+)m)? \| (.*)\n([\s\S]*?)\n```\n([\s\S]*?)\n```\n([\s\S]*)$/);
    if (!m || !KINDS[m[1]]) throw Error(`${file}: exercise ${id} isn't in the right shape`);
    const get = k => (m[7].match(new RegExp(`^${k}: (.*)$`, 'm')) || [])[1];
    const e = { ch: n, n: i + 1, id, kind: m[1], local: !!m[2], mins: +m[3] || 0, title: m[4], story: m[5].trim(), src: m[6], hint: get('hint'), done: get('done') };
    if (!e.hint || !e.done) throw Error(`${file}: exercise ${id} needs a hint and a done`);
    if (!e.src.includes('\n//////\n')) throw Error(`${file}: exercise ${id} needs a ////// line before its checks`);
    if (!/^-\|/m.test(e.src) && !/^\+\|/m.test(e.src)) throw Error(`${file}: exercise ${id} has no -| or +| lines, so the answer is the same as the question`);
    return e;
  });
}

// What the page shows: the unsolved program or the answer, and then the checks
export function shown(e, which) {
  const [keep, drop] = which == 'starter' ? ['-|', '+|'] : ['+|', '-|'];
  return e.src.split('\n').filter(l => !l.startsWith(drop)).map(l => l.startsWith(keep) ? l.slice(2) : l == '//////' ? '\n\n' + LINE : l).join('\n').trim();
}

export const chapterFile = (dir, n) => path.join(dir, two(n) + '.md');
export const slug = (s, by = '-') => s.toLowerCase().replace(/['’]/g, '').replace(/[^a-z0-9]+/g, by).replace(new RegExp(`^${by}|${by}$`, 'g'), '');
