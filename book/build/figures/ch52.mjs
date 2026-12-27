import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 52
const weeks = 12, x = w => 70 + w * 48, y = s => 40 + (94 - s) * 15;
const stairs = Array.from({ length: weeks }, (_, i) => `H${x(i + 1)}V${y(91 - i)}`).join('');
const row = (top, name, small, see, no, kind = '') => `${box(20, top, 196, 62, `${name}|${small}`, kind)}${T(240, top + 27, see, 'strong')}${T(240, top + 49, no, 'small')}`;

export const figures = {
  drift_52: fig(
    720,
    304,
    'A staircase that goes down from 92% in January to 80% in week 12, one point at a time. A dashed line runs across at 89%, three points below January. The staircase goes under it after week 3. Each single step is one point high, and the gate only blocks a step of three.',
    'The gate measures each step, and every step is small. A line that’s fixed to January is crossed in the fourth week.',
    `<path class="divide" d="M${x(0)} ${y(89)}H700"/>
<path d="M${x(0)} ${y(92)}${stairs}" style="fill:none;stroke:var(--teal);stroke-width:5"/>
<circle cx="${x(4)}" cy="${y(88)}" r="8" style="fill:var(--orange)"/>
${T(20, y(92) + 5, '92%', 'strong')}
${T(20, y(80) + 5, '80%', 'strong')}
${T(x(5) - 6, y(89) - 10, '3 points below January', 'small')}
${T(x(0), y(85) + 10, 'week 4: too far', 'strong')}
${arrow(`M${x(3) - 26} ${y(85) - 8}L${x(4) - 12} ${y(88) + 9}`)}
${T(x(0), y(80) + 32, 'January', 'small')}
${T(x(4), y(80) + 32, 'week 4', 'small', 'middle')}
${T(700, y(80) + 32, 'week 12', 'small', 'end')}`
  ),

  shadow_52: fig(
    720,
    300,
    'One message from a customer goes to two versions at the same moment. The old version uses the real tools, and its answer goes to the customer. The new version may look things up with the real tools. What it wants to change goes into a notebook, and so does its answer.',
    'Both get the same message. Only the old version can change anything, and only its answer goes out.',
    `${box(20, 116, 132, 66, 'A message|from a customer')}
${arrow('M156 136L212 78')}${arrow('M156 162L212 220')}
${box(218, 34, 150, 70, 'The old version|real tools', 'pool')}
${box(218, 194, 150, 70, 'The new version|shadow tools', 'start')}
${arrow('M372 58H436')}${arrow('M372 86L436 116')}
${box(442, 24, 258, 56, 'The customer|gets this answer', 'pool')}
${box(442, 100, 258, 66, 'Bills, meters, credits, emails|the real ones', 'pool')}
${arrow('M372 212L436 156')}
${T(442, 196, 'looks things up, and no more', 'small')}
${arrow('M372 242H436')}
${box(442, 216, 258, 62, 'A notebook|its answer, and what it wanted to do', 'start')}`
  ),

  steps_52: fig(
    720,
    356,
    'Four steps from a change to all customers. The smoke suite runs on every change and takes 75 seconds. It sees what is plainly broken. The big gate runs before a release and takes 50 minutes. It sees what got worse since last week or since January. The shadow run takes 500 real chats. It sees questions that are not in the suite. The A/B test takes two weeks and half of the customers. It sees what customers do next.',
    'Each step sees something that the one above it can’t, and takes longer to say so.',
    `${row(16, 'Smoke suite', 'every change, 75 seconds', 'What’s plainly broken', 'It misses a loss of a few points')}
${arrow('M118 82V96')}
${row(102, 'The big gate', 'a release, 50 minutes', 'What’s worse than last week, or January', 'It misses questions that aren’t in the suite')}
${arrow('M118 168V182')}
${row(188, 'Shadow run', '500 real chats, 3 hours', 'What it would do to real customers', 'It misses what they’d have said next', 'start')}
${arrow('M118 254V268')}
${row(274, 'A/B test', 'half of them, two weeks', 'What customers do with it', 'It misses a lie that they’re happy with', 'start')}`
  ),
};
