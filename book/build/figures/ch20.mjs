import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 20
const line = (x, y, w, c = '') => `<rect x="${x}" y="${y}" width="${w}" height="34" rx="6" class="box ${c}"/>`;
const row = (x, y, w, text, c) => line(x, y, w, c) + T(x + 12, y + 22, text, 'small');

export const figures = {
  where_to_cut: fig(
    720,
    300,
    'The same policy, cut in two ways. At the top it is cut every 10 words. The first piece ends with: Refunds are available within 30 days. The second piece begins with: except for annual plans. At the bottom it is cut at paragraphs. The whole sentence, with its exception, is one piece, and it carries its headings, Refund policy and Money back.',
    'Above, the cut falls where the 10th word is. Below, it falls where the writer began a new paragraph, and the piece says what it’s about.',
    `${T(20, 28, 'Every 10 words', 'strong')}
${row(20, 44, 330, '… Refunds are available within 30 days,', 'start')}
${row(366, 44, 334, 'except for annual plans. We pay within …', 'start')}
<path class="divide" d="M358 34V92"/>
${T(20, 108, 'The first piece is a promise with no limits.', 'small')}
<path class="divide" d="M20 134H700"/>
${T(20, 168, 'At paragraphs', 'strong')}
${T(20, 196, 'Refund policy > Money back', 'small')}
${row(20, 206, 500, 'Refunds are available within 30 days, except for annual plans.', 'pool')}
${T(20, 270, 'Refund policy > Money back', 'small')}
${T(232, 270, '…and then the next paragraph, as a piece of its own', 'small')}`
  ),

  read_around: fig(
    720,
    330,
    'On the left, the section Money back of the refund policy, with its four paragraphs. The search found the first one: a refund within 30 days. The fourth says that none of this applies to plans that are paid once a year, and no search found it. A frame around all four goes to the model, on the right.',
    'The search finds one paragraph. The model gets everything under the same heading.',
    `${T(20, 28, 'Refund policy > Money back', 'strong')}
<rect x="12" y="42" width="408" height="216" rx="12" class="box pool"/>
${row(24, 56, 384, 'You can get a refund within 30 days …', 'start')}
${row(24, 104, 384, 'We pay it to the card that was charged.')}
${row(24, 152, 384, 'If you paid with a gift card …')}
${row(24, 200, 384, 'None of this applies to plans paid once a year.')}
${arrow('M560 73H414')}
${T(568, 70, 'the search', 'strong')}
${T(568, 90, 'finds this one', 'small')}
${arrow('M424 217H554')}
${box(560, 182, 140, 70, 'the model|reads all four', 'pool')}
${T(20, 292, 'Searching wants small pieces. Answering wants large ones.', 'small')}`
  ),
};
