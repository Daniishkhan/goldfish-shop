import { T, box, fig } from './helpers.mjs';

// Chapter 47
const x = points => 250 + points * 17; // 0 points is at 250
const row = (y, name, how, low, high, kind) => `${T(20, y - 8, name, 'strong')}${T(20, y + 12, how, 'small')}
<rect x="${x(low)}" y="${y - 13}" width="${x(high) - x(low)}" height="26" rx="6" class="box ${kind}"/>
<path class="arrow" style="marker-end:none" d="M${x(4)} ${y - 13}V${y + 13}"/>
${T(x(low), y + 36, (low > 0 ? '+' : '') + String(low).replace('-', '−'), 'small', 'middle')}${T(x(high), y + 36, `+${high}`, 'small', 'middle')}`;

export const figures = {
  same_tasks_47: fig(
    720,
    220,
    'The 100 tasks in four boxes. Both prompts got 71 right, and both got 7 wrong. The new prompt fixed 13 that the old one got wrong, and it broke 9 that the old one got right.',
    'The old prompt’s 80 is 71 and 9. The new one’s 84 is 71 and 13. Only the 22 tasks in orange tell them apart.',
    `${box(20, 20, 210, 84, '13 fixed|only the new one is right', 'start')}
${box(20, 116, 210, 84, '9 broken|only the old one is right', 'start')}
${box(246, 20, 454, 84, '71 right with both|they say nothing about which is better')}
${box(246, 116, 454, 84, '7 wrong with both|and neither do these')}`
  ),

  intervals_47: fig(
    720,
    290,
    'Three ranges for the same difference of 4 points. With one try each it runs from minus 5.2 to plus 13.2. With ten tries counted as 1,000 it runs from plus 0.6 to plus 7.4, and leaves out 0. With ten tries counted as 100 tasks it runs from minus 1.6 to plus 9.6.',
    'The second and the third are the same 2,000 runs. Only the counting is different, and only the second one leaves 0 out. That’s the one that’s wrong.',
    `<line x1="${x(0)}" y1="34" x2="${x(0)}" y2="282" class="divide"/>${T(x(0), 24, 'no difference', 'small', 'middle')}
${row(72, 'One try each', '100 tasks', -5.2, 13.2, '')}
${row(156, 'Ten tries', 'counted as 1,000', 0.6, 7.4, 'start')}
${row(240, 'Ten tries', 'counted as 100', -1.6, 9.6, 'pool')}`
  ),
};
