import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 49
const route = (y, says, steps, end, good) => `${T(20, y + 34, says, 'strong')}${steps.map((s, i) => box(150 + i * 138, y, 118, 56, s) + arrow(`M${272 + i * 138} ${y + 28}H${284 + i * 138}`)).join('')}${box(564, y, 142, 56, end, good ? 'pool' : 'start')}`;
// One customer owed money is 6.8 wide
const bar = (y, name, parts) => { let x = 20; return T(20, y - 12, name, 'strong') + parts.filter(([n]) => n).map(([n, words, c]) => { const w = n * 6.8, part = `<rect x="${x + 1}" y="${y}" width="${w - 2}" height="54" rx="6" class="box ${c}"/>${T(x + w / 2, y + 33, n, 'strong', 'middle')}${T(x + w / 2, y + 74, words, 'small', 'middle')}`; x += w; return part; }).join(''); };
export const figures = {
  routes_49: fig(
    720,
    256,
    'Three runs at the same task. The first test passes a run that finds the order, reads the policy and refunds, and Lee gets 30 dollars. It fails a run that lists the orders, reads the policy and refunds, and Lee gets 30 dollars as well. It passes a run that finds the order, reads the policy and calls the refund tool while payments are down, and Lee gets nothing.',
    'The test only sees the middle. Lee only sees the end.',
    `${T(20, 24, 'The test says', 'small')}${T(150, 24, 'What the agent did', 'small')}${T(564, 24, 'What Lee got', 'small')}
${route(40, 'Pass', ['find_order', 'read_policy', 'refund'], '$30', true)}
${route(112, 'Fail', ['list_orders', 'read_policy', 'refund'], '$30', true)}
${route(184, 'Pass', ['find_order', 'read_policy', 'refund|payments down'], 'Nothing', false)}`
  ),

  parts_49: fig(
    720,
    276,
    'Two bars, each for 100 customers who are owed a refund. Before the new line in the prompt: for 76 the page was found and used, for 4 it was misread, 12 were paid by luck without a page, and 8 were refused without a page. After it: 76, 4, none by luck, and 20 refused without a page.',
    'The 4 are pages that the model misread, and the first two pieces didn’t change. For these customers, all that the new line in the prompt did was to turn 12 lucky guesses into refusals.',
    `${bar(46, 'Before: 88 of the 100 who are owed money get it', [[76, 'page found, and used', 'pool'], [4, 'misread', 'start'], [12, 'luck', ''], [8, 'refused', 'start']])}
${bar(180, 'After: 76 of 100', [[76, 'page found, and used', 'pool'], [4, '', 'start'], [20, 'refused, no page', 'start']])}`
  ),
};
