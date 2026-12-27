import { T, box, arrow, fig } from './helpers.mjs';

// One request as a bar: its blocks side by side
const bar = (y, parts) => { let x = 20; return parts.map(([w, words, c]) => { const b = box(x, y, w, 40, words, c); x += w + 4; return b; }).join('\n'); };

// Chapter 17
export const figures = {
  still_prefix: fig(
    720,
    388,
    'Three requests of one run, drawn twice. At the top the prefix is still. In the first request everything is written to the cache. In the second, the rules and tools are read, and only step 1 is written. In the third, the rules, the tools and step 1 are read, and only step 2 is written. At the bottom, each request starts with the time, so all three are written from beginning to end.',
    'Teal is read from the cache. Orange is written, at more than twelve times the price. With the time in front, all of it is orange, every time.',
    `${T(20, 26, 'The start stays the same', 'strong')}
${bar(40, [[250, 'rules and tools', 'start']])}
${bar(88, [[250, 'rules and tools', 'pool'], [90, 'step 1', 'start']])}
${bar(136, [[250, 'rules and tools', 'pool'], [90, 'step 1', 'pool'], [90, 'step 2', 'start']])}
<path class="divide" d="M20 198H700"/>
${T(20, 230, 'The time is on line 1', 'strong')}
${bar(244, [[70, '09:00', 'start'], [250, 'rules and tools', 'start']])}
${bar(292, [[70, '09:01', 'start'], [250, 'rules and tools', 'start'], [90, 'step 1', 'start']])}
${bar(340, [[70, '09:02', 'start'], [250, 'rules and tools', 'start'], [90, 'step 1', 'start'], [90, 'step 2', 'start']])}
${T(474, 65, 'request 1', 'small')}
${T(474, 113, 'request 2', 'small')}
${T(474, 161, 'request 3', 'small')}`
  ),

  stale_history: fig(
    720,
    250,
    'A timeline from Monday to Thursday. On Monday a tool says that there are 2 days left, and the run starts to wait for a lawyer. Wednesday is the last day to cancel. On Thursday the approval comes and the run goes on. The history still says that there are 2 days left.',
    'What the tool said on Monday was true on Monday. The history can’t be edited, so it’s still there on Thursday.',
    `${T(20, 71, 'The run', 'strong')}
${T(20, 165, 'The history', 'strong')}
${box(126, 36, 130, 60, 'asks the tool|“2 days left”', 'pool')}
${box(264, 36, 296, 60, 'waits for a lawyer')}
${box(568, 36, 132, 60, 'goes on|and reads this', 'start')}
${box(126, 130, 434, 60, '“2 days left”|not true any more after Wednesday', 'start')}
${arrow('M568 160H634V104')}
${T(126, 226, 'Monday', 'small')}
${T(450, 226, 'Wednesday: the last day', 'small', 'middle')}
${T(634, 226, 'Thursday', 'small', 'middle')}`
  ),
};
