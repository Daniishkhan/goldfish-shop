// Runs the book's Python on this machine, and writes the exercise files.
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import crypto from 'node:crypto';
import { spawn, execFileSync } from 'node:child_process';
import { LINE, shown } from './source.mjs';

const hash = s => crypto.createHash('sha256').update(s).digest('hex').slice(0, 16);

export function sharedCode(dir) {
  return Object.fromEntries(fs.readdirSync(dir).filter(f => f.endsWith('.py')).map(f => [f.slice(0, -3), fs.readFileSync(path.join(dir, f), 'utf8')]));
}
// Which of the book's own modules a program imports
export const uses = (code, modules) => Object.keys(modules).filter(m => m != 'check' && new RegExp(`^\\s*(from ${m} import|import ${m}\\b)`, 'm').test(code));

// The versions in pyproject.toml, so that a page can't claim a different one
export function pins(root) {
  return Object.fromEntries([...fs.readFileSync(path.join(root, 'pyproject.toml'), 'utf8').matchAll(/"([\w-]+)==([\w.]+)"/g)].map(m => [m[1], m[2]]));
}

function wrap(text, width = 88) {
  const out = [''];
  for (const w of text.replace(/\*(\S[^*]*?)\*/g, '$1').replace(/\s+/g, ' ').split(' ')) (out.at(-1) + ' ' + w).length > width && out.at(-1) ? out.push(w) : out[out.length - 1] += (out.at(-1) ? ' ' : '') + w;
  return out.map(l => '# ' + l).join('\n');
}
// A deep exercise has a longer story, so it keeps its paragraphs and its "- " lists
const story = e => !e.mins ? wrap(e.story) : e.story.split(/\n\s*\n/).map(p => /^- /.test(p) ? p.split(/\n(?=- )/).map(l => wrap(l, 86).replace(/\n# /g, '\n#   ')).join('\n') : wrap(p)).join('\n#\n');
// A complete file: the story, the program, and `check` copied in, so that it runs by itself
export function fullFile(e, which, modules) {
  const [top, checks] = shown(e, which).split(LINE);
  return `# Exercise ${e.id}: ${e.title}${e.mins ? ` (about ${e.mins} minutes)` : ''}\n#\n${story(e)}\n\n${/^(def|class|async|@)/.test(top) ? '\n' : ''}${top.trimEnd()}\n\n\n${LINE}\n${modules.check.trimEnd()}\n\n\n${checks.trim()}\n`;
}

let python;
export function findPython(root, frameworks) {
  if (!python) {
    execFileSync('uv', ['sync', '--quiet', '--inexact', ...(frameworks ? ['--group', 'frameworks'] : [])], { cwd: root, stdio: ['ignore', 'inherit', 'inherit'] });
    python = path.join(root, '.venv/bin/python');
  }
  return python;
}

// Runs a list of { name, code, uses } a few at a time, and gives each a { out, err, status }
export async function runAll(jobs, modules, root, frameworks) {
  if (!jobs.length) return;
  const py = findPython(root, frameworks), dir = fs.mkdtempSync(path.join(os.tmpdir(), 'goldfish-'));
  const queue = jobs.map((job, i) => ({ job, i }));
  const one = async ({ job, i }) => {
    const home = path.join(dir, String(i)); fs.mkdirSync(home);
    for (const m of job.uses) fs.writeFileSync(path.join(home, m + '.py'), modules[m]);
    fs.writeFileSync(path.join(home, 'program.py'), job.code);
    await new Promise(done => {
      const p = spawn(py, ['program.py'], { cwd: home, env: { ...process.env, PYTHONDONTWRITEBYTECODE: '1', PYTHONIOENCODING: 'utf-8' }, timeout: 60000 });
      job.out = job.err = '';
      p.stdout.on('data', d => job.out += d); p.stderr.on('data', d => job.err += d);
      p.on('error', x => { job.err += x; job.status = -1; done(); });
      p.on('close', (status, signal) => { job.status = signal ? 'stopped after a minute' : status; done(); });
    });
  };
  try { await Promise.all(Array.from({ length: Math.min(6, Math.ceil(os.availableParallelism() / 2)) }, async () => { let q; while (q = queue.shift()) await one(q); })); }
  finally { fs.rmSync(dir, { recursive: true, force: true }); }
}

// Writes exercises/, solutions/ and runner/list.json. A file that somebody has worked in is never written over.
export function writeExercises(repo, all, chapters, modules, fresh) {
  const listFile = path.join(repo, 'runner/list.json'), kept = [];
  const before = new Map((fs.existsSync(listFile) ? JSON.parse(fs.readFileSync(listFile, 'utf8')) : []).map(e => [e.file, e]));
  const put = (f, text) => { fs.mkdirSync(path.dirname(path.join(repo, f)), { recursive: true }); fs.writeFileSync(path.join(repo, f), text); };
  const list = all.map(e => {
    const title = chapters.find(c => c.n == e.ch).title, file = e.file, name = file.replace('exercises/', ''), folder = path.dirname(name);
    const starter = fullFile(e, 'starter', modules), at = path.join(repo, file), made = hash(starter);
    const now = fs.existsSync(at) ? fs.readFileSync(at, 'utf8') : null;
    if (now == null || fresh || hash(now) == before.get(file)?.made || hash(now) == made) put(file, starter); else kept.push(file);
    put('solutions/' + name, fullFile(e, 'solution', modules));
    for (const m of uses(e.src, modules)) for (const d of ['exercises/', 'solutions/']) put(`${d}${folder}/${m}.py`, modules[m]);
    const bare = s => s.replace(/(^|[^*])\*(\S[^*]*?)\*/g, '$1$2');
    return { id: e.id, chapter: `${e.ch}. ${title}`, title: bare(e.title), kind: e.kind, local: e.local, file, solution: 'solutions/' + name, hint: bare(e.hint), done: bare(e.done), made };
  });
  // Files from an exercise that has since been renamed or removed
  for (const [file, e] of before) if (!list.some(x => x.file == file)) {
    const at = path.join(repo, file);
    if (fs.existsSync(at)) hash(fs.readFileSync(at, 'utf8')) == e.made ? fs.rmSync(at) : kept.push(file + ' (no longer in the book)');
    if (!list.some(x => x.solution == e.solution)) fs.rmSync(path.join(repo, e.solution), { force: true });
  }
  put('runner/list.json', JSON.stringify(list, null, 2) + '\n');
  return kept;
}
