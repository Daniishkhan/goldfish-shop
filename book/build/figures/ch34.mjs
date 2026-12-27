import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 34
const hour = h => 96 + h * 92;
const run = (h, name) => `<rect x="${hour(h)}" y="52" width="95" height="40" rx="8" class="box pool"/>${T(hour(h) + 47, 77, name, 'small', 'middle')}`;
const mail = (h, lost) => box(hour(h) + 2, 176, 88, 58, lost ? 'never|read' : 'read', lost ? 'start' : 'pool');
export const figures = {
  two_notes: fig(
    720,
    300,
    'A timeline from day 0 to day 30. At the top are the processes: five short boxes, each ended by a deploy, on days 0, 3, 7, 10 and so on, and one on day 30. Below them are two long boxes that last the whole time. The history says: asked, sleep ends on day 30. The row says: wake claim 812 on day 30. On day 30 the row wakes the newest process, and the history tells it where to go on.',
    'Processes come and go. The two notes stay, and any process can pick them up.',
    `${T(20, 57, 'Processes', 'strong')}
${[[112, 'day 0'], [186, 'day 3'], [260, 'day 7'], [334, 'day 10']].map(([x, d]) => box(x, 28, 66, 50, d)).join('')}
${T(438, 58, '…', 'strong', 'middle')}
${box(476, 28, 104, 50, 'day 30', 'start')}
${T(20, 157, 'History', 'strong')}
${box(112, 126, 348, 56, 'asked. The sleep ends on day 30|so the function is on line 2', 'pool')}
${T(20, 245, 'Row', 'strong')}
${box(112, 214, 348, 56, 'claim 812 is due on day 30|so there’s something to wake', 'pool')}
${arrow('M464 242C540 242 552 150 552 84', 'thick')}
${arrow('M464 154C500 154 510 130 510 84')}
${T(566, 196, '1. wake up', 'small')}
${T(596, 112, '2. go on after', 'small')}
${T(596, 130, 'the sleep', 'small')}`
  ),

  every_second_hour: fig(
    720,
    290,
    'Hours from 1:00 to 7:00. A run starts at 1:00 and ends at 2:02, so the run at 2:00 is skipped. The next starts at 3:00 and ends at 4:02, so 4:00 is skipped, and so on. Below, the mail of each hour: 0:00 to 1:00 is read by the run at 1:00. 1:00 to 2:00 is never read. 2:00 to 3:00 is read by the run at 3:00. 3:00 to 4:00 is never read, and so on.',
    'A run is two minutes too long, and an hour of mail is lost.',
    `${T(12, 77, 'Runs', 'strong')}
${T(12, 210, 'Mail', 'strong')}
${[1, 3, 5].map(h => run(h, '62 minutes')).join('')}
${[0, 1, 2, 3, 4, 5, 6].map(h => `<path class="divide" d="M${hour(h)} 34V250"/>${T(hour(h), 272, `${h}:00`, 'small', 'middle')}`).join('')}
${[2, 4, 6].map(h => T(hour(h), 26, 'skipped', 'small', 'middle')).join('')}
${[0, 1, 2, 3, 4, 5].map(h => mail(h, h % 2 == 1)).join('')}
${[1, 3, 5].map(h => arrow(`M${hour(h) + 14} 96C${hour(h) + 10} 130 ${hour(h) - 30} 130 ${hour(h) - 40} 170`)).join('')}
${T(hour(1) + 40, 132, 'reads the hour', 'small')}
${T(hour(1) + 40, 150, 'before it', 'small')}`
  ),
};
