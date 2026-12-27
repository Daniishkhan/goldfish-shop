import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 15
const calls = [[0, '$200'], [1, '$200'], [2, '$80']];
export const figures = {
  three_parts: fig(
    720,
    250,
    'An error message for a model, in three parts. First, what happened: nothing was refunded. Second, what is true: 7731 is an order, sent as 7731-A and 7731-B. Third, what to do next: call refund again with one of those. Under each part is what it is for: the first is what the model may tell the customer, the second is what it could not see, and the third is what it will probably do.',
    'The first part is for the customer, and the second is news to the model. The third is the one that it acts on.',
    `${box(20, 48, 206, 96, 'Nothing was refunded.', 'pool')}
${box(257, 48, 206, 96, '7731 is an order.|It was sent as 7731-A|and 7731-B.', 'pool')}
${box(494, 48, 206, 96, 'Call refund again|with one of those.', 'start')}
${T(123, 30, 'What happened', 'strong', 'middle')}
${T(360, 30, 'What’s true', 'strong', 'middle')}
${T(597, 30, 'What’s next', 'strong', 'middle')}
${arrow('M123 150V178')}
${arrow('M360 150V178')}
${arrow('M597 150V178')}
${T(123, 202, 'what it may tell', 'small', 'middle')}
${T(123, 222, 'the customer', 'small', 'middle')}
${T(360, 202, 'what it couldn’t see', 'small', 'middle')}
${T(360, 222, 'from its own call', 'small', 'middle')}
${T(597, 202, 'what it will', 'small', 'middle')}
${T(597, 222, 'probably do', 'small', 'middle')}`
  ),

  split_refund: fig(
    720,
    330,
    'Two views of the same refund. In the upper half, the tool looks at each call: $200, $200 and $80, each at or under a limit line at $200, so all three pass. In the lower half, the same three amounts are stacked end to end for order 8102. Together they are $480, and they run far past the limit line at $200.',
    'The same $480, seen by the call and seen by the order. Only the second view shows that the limit was passed.',
    `${T(20, 30, 'What the tool checks: each call', 'strong')}
${calls.map(([i, t]) => { const w = i < 2 ? 200 : 80; return `<rect x="110" y="${46 + i * 38}" width="${w}" height="28" rx="6" class="box pool"/>${T(20, 66 + i * 38, `Call ${i + 1}`, 'small')}${T(110 + w / 2, 66 + i * 38, t, 'small', 'middle')}`; }).join('')}
<path class="divide" d="M310 40V160"/>
${T(322, 66, 'limit: $200, and every call is within it', 'small')}
<path class="divide" d="M20 182H700"/>
${T(20, 214, 'What the rule is about: the order', 'strong')}
<rect x="110" y="234" width="200" height="40" rx="6" class="box pool"/>${T(210, 260, '$200', 'small', 'middle')}
<rect x="310" y="234" width="200" height="40" rx="6" class="box start"/>${T(410, 260, '$200', 'small', 'middle')}
<rect x="510" y="234" width="80" height="40" rx="6" class="box start"/>${T(550, 260, '$80', 'small', 'middle')}
${T(20, 260, 'Order 8102', 'small')}
<path class="divide" d="M310 226V292"/>
${T(310, 312, 'limit: $200', 'small', 'middle')}
${T(604, 260, '$480', 'strong')}`
  ),
};
