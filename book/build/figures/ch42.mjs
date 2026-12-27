import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 42
export const figures = {
  overtaken: fig(
    720,
    330,
    'A timeline with three rows: the helper with the question, another helper, and the page. The first helper gets number 14 and spends 50 milliseconds saving the draft. Meanwhile the other helper gets number 15 and commits at once. The page asks for everything after 13 and gets 15. Then 14 commits. The page asks for everything after 15 and gets nothing.',
    '14 is given out first and can be seen last. By then the page has moved on.',
    `${T(20, 66, 'Question', 'strong')}
${T(20, 164, 'A step', 'strong')}
${T(20, 270, 'The page', 'strong')}
${box(112, 36, 390, 52, '14|saving the draft, and nobody can see it yet', 'start')}
${box(512, 36, 116, 52, 'commits|14 is there', 'pool')}
${box(180, 134, 60, 52, '15')}
${box(250, 134, 116, 52, 'commits|15 is there', 'pool')}
${arrow('M308 190V234')}
${box(238, 240, 140, 58, 'after 13?|gets 15')}
${arrow('M570 92V234')}
${box(500, 240, 140, 58, 'after 15?|gets nothing', 'start')}
${T(112, 22, '0 ms', 'small')}
${T(512, 22, '50 ms', 'small')}
<path class="divide" d="M384 269H494"/>`
  ),

  event_road: fig(
    720,
    300,
    'Helpers save to a database in one transaction. It holds two tables: the events, numbered 881 to 2,880, and the run, which says waiting for question 14 and last number 2,880. The server reads both. The page says after 40. The server answers with the state at 2,880, and then with every event after that. A dotted line from the helpers to the server is the bell, which only says look again.',
    'Everything that the page shows comes out of the two tables. The bell only makes it quicker.',
    `${box(20, 106, 104, 62, 'helpers|save, then ring')}
${arrow('M128 126H176')}
${box(182, 40, 164, 76, 'events|881 to 2,880|what happened', 'pool')}
${box(182, 146, 164, 76, 'the run|waiting, last 2,880|how it stands', 'pool')}
${arrow('M350 78L414 118')}
${arrow('M350 184L414 152')}
${box(420, 104, 104, 62, 'server|holds nothing')}
${box(598, 104, 104, 62, 'the page|seen: 40', 'start')}
${arrow('M594 122H530')}
${T(562, 94, 'after 40?', 'small', 'middle')}
${arrow('M528 150H592')}
${T(562, 188, 'the state,', 'small', 'middle')}
${T(562, 206, 'as of 2,880', 'small', 'middle')}
<path class="divide" d="M72 172V262H472V172"/>
${T(272, 282, 'the bell: “look again”', 'small', 'middle')}`
  ),
};
