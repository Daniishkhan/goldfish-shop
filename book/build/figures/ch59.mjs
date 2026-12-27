import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 59. In the two rounds, a minute is 17 wide.
const at = minute => 20 + minute * 17;
const part = (y, from, to, words, c) => box(at(from) + 1, y, (to - from) * 17 - 2, 62, words, c);
const dots = (x, y) => Array.from({ length: 10 }, (_, i) => `<circle cx="${x + (i % 2) * 14}" cy="${y + (i >> 1) * 14}" r="5" class="box start"/>`).join('');

export const figures = {
  two_rounds_59: fig(
    720,
    290,
    'Two rounds of 40 minutes. In the lost one: 2 minutes of questions, 19 of writing the whole thing, 8 for a bug, 6 of tidying, and 5 left for two servers. In the other: 5 minutes of questions, 8 for a small version, 3 to run it, and 24 for breaking and mending.',
    'The same 40 minutes. Orange is the time that’s left for what goes wrong, in the round that was lost. Teal is the same time in the other one.',
    `${T(20, 28, 'The round that was lost', 'strong')}
${part(42, 0, 2, '')}
${part(42, 2, 21, 'write all of it|19 minutes')}
${part(42, 21, 29, 'find the bug|8')}
${part(42, 29, 35, 'tidy up|6')}
${part(42, 35, 40, 'break it|5', 'start')}
${T(20, 124, 'questions: 2', 'small')}
${T(20, 170, 'The other way', 'strong')}
${part(184, 0, 5, 'ask|5')}
${part(184, 5, 13, 'small version|8')}
${part(184, 13, 16, 'run|3')}
${part(184, 16, 40, 'break it, mend it, break it again|24 minutes', 'pool')}
${T(20, 276, '0', 'small')}
${T(at(16), 276, '16', 'small', 'middle')}
${T(at(35), 276, '35', 'small', 'middle')}
${T(700, 276, '40 minutes', 'small', 'end')}`
  ),

  window_edge_59: fig(
    720,
    236,
    'A line of time from 0 to 120 seconds, with the full minute at 60. Ten requests come at 59 seconds and ten at 61. The counter for the first minute has 10, and the counter for the second has 10, so all 20 get in. A window of 60 seconds that ends at 61 has all 20 in it.',
    'Each minute has ten, as promised. The 60 seconds that end at 61 have 20.',
    `${box(20, 24, 232, 56, 'first minute|10, so it’s fine')}
${box(262, 24, 232, 56, 'second minute|10, so it’s fine')}
${dots(228, 98)}
${dots(272, 98)}
<path class="divide" d="M20 170H494"/>
${T(20, 192, '0s', 'small')}
${T(257, 192, '60s', 'small', 'middle')}
${T(494, 192, '120s', 'small', 'end')}
${T(216, 136, '10 at 59s', 'small', 'end')}
${T(302, 136, '10 at 61s', 'small')}
<path class="arrow" d="M28 212H292m0 -6v12m-264 -12v12"/>
${T(306, 218, 'any 60 seconds: 20 in here', 'strong')}`
  ),
};
