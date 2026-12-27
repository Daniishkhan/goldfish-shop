import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 30
const rows = [['choose', 'asks the model', '40'], ['pay', 'pays $40', 'null'], ['book', 'enters $40', 'null']];
export const figures = {
  history_replay: fig(
    720,
    372,
    'Three columns: the first server, the history, and the second server. The first server runs choose, pay and book, and each result goes into the history as line 1, 2 and 3. Then it dies before it can write the letter. The second server starts at the top. It is given lines 1, 2 and 3 from the history and does no work for them. Then it runs the letter itself and adds line 4.',
    'The second server runs the same code from the top. The first three answers are read, and only the fourth step is done.',
    `${T(105, 26, 'First server', 'strong', 'middle')}
${T(360, 26, 'The history', 'strong', 'middle')}
${T(615, 26, 'Second server', 'strong', 'middle')}
${rows.map(([name, does, result], i) => { const y = 42 + i * 78; return `${box(20, y, 170, 58, `${name}|${does}`)}
${arrow(`M194 ${y + 29}H264`)}
${box(270, y, 180, 58, `${i + 1} ${name}|answer: ${result}`, 'pool')}
${arrow(`M454 ${y + 29}H524`)}
${box(530, y, 170, 58, `${name}|${i ? 'told: it’s done' : 'told: 40'}`)}`; }).join('\n')}
${box(20, 276, 170, 58, 'write|the server dies', 'start')}
${box(270, 276, 180, 58, '4 write|answer: null', 'pool')}
${arrow('M526 305H456')}
${box(530, 276, 170, 58, 'write|sends the letter')}
${T(105, 362, 'does the work', 'small', 'middle')}
${T(615, 362, 'works only here', 'small', 'middle')}`
  ),

  decided_twice: fig(
    720,
    290,
    'Two tries of the same activity, one above the other, with three steps each. First try: the model chooses 40 dollars, the bank pays 40 dollars, and the books are down. Last try: the model chooses 25 dollars, the bank has seen the key and pays nothing, and the books take 25 dollars. So the bank has 40, and the books and the letter have 25.',
    'The key stops the second payment. It doesn’t stop the second choice, and that’s the one that’s written down.',
    `${T(20, 79, 'First try', 'strong')}
${T(20, 181, 'Last try', 'strong')}
${T(196, 28, 'The model', 'small', 'middle')}
${T(402, 28, 'The bank', 'small', 'middle')}
${T(608, 28, 'The books', 'small', 'middle')}
${box(116, 42, 160, 62, '$40|chosen')}
${arrow('M280 73H316')}
${box(322, 42, 160, 62, '$40|paid, key 7203-1', 'pool')}
${arrow('M486 73H522')}
${box(528, 42, 160, 62, 'down|so try it all again')}
${box(116, 144, 160, 62, '$25|chosen again', 'start')}
${arrow('M280 175H316')}
${box(322, 144, 160, 62, 'nothing|key 7203-1 is known')}
${arrow('M486 175H522')}
${box(528, 144, 160, 62, '$25|entered', 'start')}
${T(20, 254, 'At the end, the bank has paid $40.', '')}
${T(20, 278, 'The books and the letter say $25.', '')}`
  ),
};
