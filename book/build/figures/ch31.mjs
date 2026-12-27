import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 31
const at = h => 60 + (h - 8) * 38; // 8:00 is at 60, midnight at 668
const hour = (h, s) => `<path class="divide" d="M${at(h)} 58V176"/>${T(at(h), 48, s, 'small', 'middle')}`;
export const figures = {
  noon: fig(
    720,
    262,
    'The day of the 1,900 refunds on a line from 8:00 to midnight. From 8:00 to noon the payments go out and the history says pay today. At 14:00 the deploy restarts the workers, and nothing shows. At 18:00 the bank’s report comes, the jobs are replayed, and the code asks for pay tomorrow, so they stop. They are tried again and again until midnight, when the code asks for pay today again and the letters go out.',
    'The clock decides which way the code turns, and the history only fits one of the two.',
    `${hour(8, '8:00')}${hour(12, 'noon')}${hour(14, '14:00')}${hour(18, '18:00')}${hour(24, '0:00')}
${box(at(8), 70, at(12) - at(8), 44, 'pay_today', 'pool')}
${box(at(18), 70, at(24) - at(18), 44, 'stopped, tried again', 'start')}
${T(at(8), 146, 'The history says', 'small')}${T(at(8), 166, 'pay_today', 'code')}
${T(at(14) + 8, 146, 'Workers restart,', 'small')}${T(at(14) + 8, 166, 'and it doesn’t show', 'small')}
${T(at(18) + 8, 146, 'The code now asks for', 'small')}${T(at(18) + 8, 166, 'pay_tomorrow', 'code')}
<path class="divide" d="M${at(8)} 190H${at(24)}"/>
${T(at(8), 218, 'now() < 12', 'code')}
${T(at(10), 246, 'yes', 'strong', 'middle')}${T(at(18), 246, 'no', 'strong', 'middle')}${T(at(24), 246, 'yes', 'strong', 'middle')}
${arrow(`M${at(12) + 6} 240H${at(18) - 22}`)}${arrow(`M${at(18) + 22} 240H${at(24) - 24}`)}`
  ),

  two_replays: fig(
    720,
    300,
    'Two replays against the same history, pay today with 72 dollars. In the first one the wrong clock makes the code ask for pay tomorrow with 72 dollars. The names differ, so the job stops. In the second one the wrong fee makes the code ask for pay today with 68 dollars. The names agree, so the job goes on, and the letter says 68 dollars.',
    'The engine compares the names. The amount is there to be seen, and it doesn’t look.',
    `${T(20, 30, 'The history has', 'strong')}${T(250, 30, 'The code asks for', 'strong')}${T(510, 30, 'The engine', 'strong')}
${T(20, 68, 'With the wrong clock', 'small')}
${box(20, 80, 190, 62, 'pay_today|$72')}${box(250, 80, 200, 62, 'pay_tomorrow|$72', 'start')}${box(510, 80, 190, 62, 'stops|the names differ', 'pool')}
${arrow('M214 111H244')}${arrow('M454 111H504')}
<path class="divide" d="M20 166H700"/>
${T(20, 196, 'With the wrong fee', 'small')}
${box(20, 208, 190, 62, 'pay_today|$72')}${box(250, 208, 200, 62, 'pay_today|$68', 'start')}${box(510, 208, 190, 62, 'goes on|the letter says $68', 'start')}
${arrow('M214 239H244')}${arrow('M454 239H504')}`
  ),
};
