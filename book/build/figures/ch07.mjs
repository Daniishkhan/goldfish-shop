import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 7
export const figures = {
  wire_pieces: fig(
    720,
    270,
    'The model sends two events. The network delivers the same bytes in three pieces, and the pieces end in the wrong places. The first piece ends halfway through the euro sign in the first event. The second holds the rest of the first event and the beginning of the second. The third holds the rest.',
    'The network keeps the order of the bytes, and nothing else. An event is whole when its blank line has arrived.',
    `${T(20, 28, 'What was sent: two events', 'strong')}
${box(20, 42, 400, 56, 'event 1|The fee is €4,100', 'pool')}
${box(428, 42, 272, 56, 'event 2|a month.', 'pool')}
${T(20, 158, 'What arrived: three pieces', 'strong')}
${box(20, 172, 240, 56, 'piece 1|ends inside the €', 'start')}
${box(268, 172, 256, 56, 'piece 2|two halves', 'start')}
${box(532, 172, 168, 56, 'piece 3|the rest', 'start')}
<path class="divide" d="M264 100V166"/>
<path class="divide" d="M424 100V166"/>
<path class="divide" d="M528 100V166"/>
${T(20, 258, 'So keep what has arrived, and only read up to the last blank line.', 'small')}`
  ),

  stop_comes_last: fig(
    720,
    300,
    'A timeline of one streamed summary. The answer starts with status 200 at the beginning. The first words arrive at 0.6 seconds, and the lawyer starts to read. The stop reason arrives at 16.6 seconds. Between the two, everything on the screen is a draft. Only after the stop reason may the email go out.',
    'The 200 comes first and the stop reason comes last. Everything in between is a draft.',
    `${T(20, 71, 'The API', 'strong')}
${T(20, 173, 'The lawyer', 'strong')}
${T(20, 263, 'The email', 'strong')}
${box(120, 36, 76, 60, '200|OK')}
${box(204, 36, 356, 60, 'words, words, words')}
${box(568, 36, 132, 60, 'end_turn|at 16.6s', 'pool')}
${box(204, 138, 356, 60, 'reads a draft|from 0.6s', 'start')}
${box(568, 138, 132, 60, 'has a summary', 'pool')}
${box(568, 228, 132, 60, 'goes out', 'pool')}
${arrow('M382 100V132')}
${arrow('M634 100V132')}
${arrow('M634 202V222')}
${T(204, 263, 'waits for the stop reason', 'small')}
<path class="divide" d="M392 258H556"/>`
  ),
};
