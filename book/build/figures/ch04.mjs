import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 4
const words = ['tenant', 'paid', 'late', 'so', 'it', 'owes'];
const cell = (r, c) => `<rect x="${112 + c * 46}" y="${50 + r * 40}" width="40" height="34" rx="6" class="box ${c > r ? '' : r == 5 ? 'start' : 'pool'}"/>`;

export const figures = {
  look_back: fig(
    720,
    330,
    'Five words in a row: tenant, paid, late, so, it. Each has a label. The word it asks for a party. The label of tenant fits, so it takes 97% from tenant and 1% from each of the others, itself included. What it takes away is the content of tenant: a party.',
    '“It” asks for a party. “Tenant” has the label that fits, so nearly everything comes from there.',
    `${box(20, 104, 124, 66, 'tenant|label: party', 'pool')}
${box(160, 104, 124, 66, 'paid|label: action')}
${box(300, 104, 124, 66, 'late|label: action')}
${box(440, 104, 124, 66, 'so|no label')}
${box(580, 104, 124, 66, 'it|asks: a party?', 'start')}
${arrow('M642 98C600 28 140 28 88 98', 'thick')}
${T(250, 34, '“it” looks back at every label', 'small', 'middle')}
${T(82, 196, '97%', 'strong', 'middle')}
${T(222, 196, '1%', 'small', 'middle')}
${T(362, 196, '1%', 'small', 'middle')}
${T(502, 196, '1%', 'small', 'middle')}
${T(642, 196, '1%', 'small', 'middle')}
${arrow('M82 206V242')}
${box(20, 248, 264, 62, 'what “it” takes away|97% tenant, 3% the rest', 'start')}
${T(304, 284, 'and that is added to what “it” was before', 'small')}`
  ),

  notes_grid: fig(
    720,
    322,
    'A grid with a row and a column for each of the words tenant, paid, late, so, it, owes. Each row is filled up to its own word and empty after it. The first five rows are teal: they were worked out while the model read. The last row, for owes, is orange: it is the only one that has to be worked out for the new word.',
    'Each row is a word, looking at the words before it. A new word adds one row, and the rows above it never change. That’s why notes can be kept.',
    `${words.map((w, r) => T(100, 73 + r * 40, w, r == 5 ? 'strong' : '', 'end')).join('')}
${words.map((w, c) => T(132 + c * 46, 36, w, 'small', 'middle')).join('')}
${words.map((_, r) => words.map((_, c) => cell(r, c)).join('')).join('')}
${T(410, 120, 'Reading the prompt', 'strong')}
${T(410, 142, 'all these rows at once', 'small')}
${T(410, 264, 'Writing one more word', 'strong')}
${T(410, 286, 'one new row', 'small')}
${T(112, 312, 'The empty ones are hidden: no word sees what comes after it.', 'small')}`
  ),

  one_layer: fig(
    720,
    250,
    'One layer of the model. Words come in, look back at the ones before them with 32 heads, and what they found is added to what they were. Then each word is worked on by itself, and the result is added too. That happens 32 times, in 32 layers. At the end, the last word is turned into a score for each possible next token.',
    'Only the first box lets words see each other. Everything else happens to each word by itself.',
    `${box(20, 82, 170, 76, 'look back|attention, 32 heads', 'start')}
${box(238, 82, 170, 76, 'think alone|feed-forward')}
${box(520, 82, 180, 76, 'score every token|from the last word')}
${arrow('M194 120H232')}
${arrow('M412 120H514')}
${T(214, 60, 'what it finds is added to what the word already was', 'small', 'middle')}
<path class="divide" d="M20 184H408"/>
${T(214, 208, 'one layer, and there are 32 of them', 'strong', 'middle')}
${T(214, 230, 'each with numbers of its own', 'small', 'middle')}
${T(463, 108, 'after 32', 'small', 'middle')}`
  ),
};
