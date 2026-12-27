import { T, box, arrow, fig } from './helpers.mjs';

const part = (x, w, minutes, name, what, c) => `${box(x, 62, w, 62, `${name}|${minutes} min`, c)}${what.map((line, i) => T(x + 4, 154 + i * 20, line, 'small')).join('')}`;

// Chapter 56
export const figures = {
  round_board_56: fig(
    720,
    392,
    'A whiteboard. In the corner at the top left are the four agreed numbers, each with what the design takes: 24 of 30 seconds, 7 of 10 queries at once, 2 of 3 million tokens a minute, and $276,000 of $400,000 a year. Beside it is what version one leaves out: charts, why, writing. Below it are four steps in a row that carry one question: understand, find the tables, write the query, write the answer. Between the third and the fourth, the query goes down to the warehouse and the result comes back. Under it is written: with the rights of the person who asks.',
    'The corner stays on the board until the end. Everything else is there because of a line in it.',
    `${box(20, 20, 330, 152, '', 'start')}
${T(38, 48, 'The corner', 'strong')}
${T(38, 76, '30 seconds', 'small')}${T(334, 76, 'takes 24', 'small', 'end')}
${T(38, 100, '10 queries at once', 'small')}${T(334, 100, 'takes 7', 'small', 'end')}
${T(38, 124, '3 million tokens a minute', 'small')}${T(334, 124, 'takes 2', 'small', 'end')}
${T(38, 148, '$400,000 a year', 'small')}${T(334, 148, 'takes $276,000', 'small', 'end')}
${T(390, 48, 'Not in version one', 'strong')}
${T(390, 76, 'charts', 'small')}
${T(390, 100, '“why did sales fall?”', 'small')}
${T(390, 124, 'anything that writes', 'small')}
${box(20, 208, 142, 62, 'understand|what’s being asked')}
${box(198, 208, 142, 62, 'find the tables|among 40,000')}
${box(376, 208, 142, 62, 'write a query|for a few of them')}
${box(554, 208, 146, 62, 'write the answer|one sentence')}
${arrow('M166 239H192')}
${arrow('M344 239H370')}
${box(376, 318, 142, 58, 'the warehouse|8 seconds', 'pool')}
${arrow('M447 274V312')}
${arrow('M522 347H627V276')}
${T(362, 342, 'with the rights of the', 'small', 'end')}
${T(362, 360, 'person who asks', 'small', 'end')}`
  ),

  round_clock_56: fig(
    720,
    222,
    'A timeline of 45 minutes in six parts. Needs and the sum, 8 minutes: four numbers in the corner. Primitives, 8 minutes: one job from beginning to end. Failures, 12 minutes: slow, dead, twice, wrong. Evals, 7 minutes: who marks what, and when. Cost, 5 minutes: read the corner again. Theirs, 5 minutes: whatever they want to ask. An arrow runs under all of it with the words: each new box goes into the sum.',
    'Failures get the most time. The running sum has no part of its own, because it goes on through all of them.',
    `${T(20, 40, '45 minutes', 'strong')}
${part(20, 118, 8, 'Needs', ['four numbers', 'in the corner'], 'start')}
${part(144, 118, 8, 'Primitives', ['one job, from', 'start to finish'])}
${part(268, 170, 12, 'Failures', ['slow, dead,', 'twice, wrong'])}
${part(444, 100, 7, 'Evals', ['who marks', 'what, when'])}
${part(550, 72, 5, 'Cost', ['read the', 'corner'], 'start')}
${part(628, 72, 5, 'Theirs', ['what they', 'ask'])}
${arrow('M20 196H700', 'thick')}
${T(20, 216, 'every new box goes into the sum', 'small')}`
  ),
};
