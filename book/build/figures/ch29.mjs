import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 29
const block = (x, y, n, cls) => Array.from({ length: n }, (_, i) => `<rect x="${x}" y="${y - i * 20}" width="44" height="16" rx="3" class="box ${i == n - 1 ? 'start' : cls}"/>`).join('');
const row = (y, sizes) => sizes.map((n, i) => block(196 + i * 62, y, n, 'pool')).join('');

export const figures = {
  what_is_saved: fig(
    720,
    424,
    'What is in the database after five steps, drawn as stacks of notes. Your runner has one row with five notes in it, because it writes over the old one. LangGraph has five rows: one note, then two, three, four and five, which is fifteen notes. With DeltaChannel there are five rows with one note each.',
    'Orange is the note that each step added. After 5 steps LangGraph has saved 15 notes. After 200 it’s 20,100.',
    `${T(20, 84, 'Your runner', 'strong')}
${T(20, 105, 'one row, written over', 'small')}
${block(196, 108, 5, 'pool')}
${T(262, 84, '5 notes', 'strong')}
<path class="divide" d="M20 144H700"/>
${T(20, 236, 'LangGraph', 'strong')}
${T(20, 257, 'every step, in full', 'small')}
${row(260, [1, 2, 3, 4, 5])}
${T(520, 236, '15 notes', 'strong')}
${T(520, 257, 'and it keeps them all', 'small')}
<path class="divide" d="M20 296H700"/>
${T(20, 346, 'DeltaChannel', 'strong')}
${T(20, 367, 'only what’s new', 'small')}
${row(356, [1, 1, 1, 1, 1])}
${T(520, 346, '5 notes', 'strong')}
${T(520, 367, 'and a full copy now and then', 'small')}
${T(196, 408, 'step 1', 'small')}
${T(444, 408, 'step 5', 'small')}`
  ),

  save_gap_29: fig(
    720,
    326,
    'Two timelines. With async, the step that pays ends, and the letter starts at once, while the payment is still being saved. A worker that dies in that gap leaves no trace of the payment. With sync, the payment is saved first, and only then does the letter start.',
    'If the worker dies in the gap, the next one doesn’t know about the payment, and pays again.',
    `${T(20, 34, 'async, unless you say otherwise', 'strong')}
${box(20, 50, 130, 50, 'pays $800')}
${box(156, 50, 250, 50, 'writes the letter')}
${box(156, 108, 180, 42, 'saving the payment', 'start')}
${T(350, 134, 'a crash here pays twice', 'small')}
<path class="divide" d="M20 176H700"/>
${T(20, 212, 'sync', 'strong')}
${box(20, 228, 130, 50, 'pays $800')}
${box(156, 228, 180, 50, 'saving the payment', 'pool')}
${box(342, 228, 250, 50, 'writes the letter')}
${arrow('M20 296H700')}
${T(20, 316, 'time', 'small')}`
  ),
};
