import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 43
const bar = (row, from, to, name, cost = '', c = 'pool') => {
  const x = 200 + from * 15, y = 48 + row * 40, w = (to - from) * 15;
  return `${T(20, y + 19, name, row ? 'small' : 'strong')}<rect x="${x}" y="${y}" width="${w}" height="26" rx="5" class="box ${c}"/>${T(x + w + 8, y + 19, `${to - from}s${cost}`, 'small')}`;
};
export const figures = {
  waterfall_43: fig(
    720,
    256,
    'The trace of declaration 5512, drawn as bars along a time line of 30 seconds. The run takes all 30. Inside it, one after another: reading the papers takes 3 seconds, the model choosing codes 9 seconds and 4 cents, the model filling in the form 12 seconds and 6 cents, and sending it to customs 6 seconds.',
    'The same rows as bars. The widest one is where to look first, and here that’s the model filling in the form.',
    `${T(20, 26, 'Declaration 5512', 'strong')}
${bar(0, 0, 30, 'run')}
${bar(1, 0, 3, 'read the papers')}
${bar(2, 3, 12, 'model: choose codes', ', 4c')}
${bar(3, 12, 24, 'model: fill in form', ', 6c', 'start')}
${bar(4, 24, 30, 'send it to customs')}`
  ),

  where_43: fig(
    720,
    330,
    'Where a day with the new model goes. 2,000 declarations go to the agent, which runs up to three times for each and costs 244 dollars. 1,854 of them are accepted by customs, and the dashboard counts those. The other 146 go to a clerk, 15 minutes each, which costs 1,095 dollars, and the dashboard sees neither the clerks nor their cost.',
    'The dashboard watches the upper half. Four fifths of the money are in the lower one.',
    `${box(20, 62, 150, 72, '2,000|declarations a day')}
${arrow('M176 98H232')}
${box(240, 62, 180, 72, 'the agent|3 tries at most, $244', 'pool')}
${arrow('M426 98H512')}
${box(520, 62, 180, 72, '1,854 accepted|13.1c each', 'pool')}
${T(20, 34, 'On the dashboard', 'strong')}
<path class="divide" d="M20 178H700"/>
${T(20, 214, 'Not on it', 'strong')}
${arrow('M330 140V230')}
${T(344, 168, '146 refused three times', 'small')}
${box(240, 238, 180, 72, 'five clerks|15 minutes each', 'start')}
${arrow('M426 274H512')}
${box(520, 238, 180, 72, '146 finished|$1,095, or $7.50 each', 'start')}`
  ),
};
