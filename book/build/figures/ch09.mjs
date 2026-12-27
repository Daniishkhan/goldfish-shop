import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 9
export const figures = {
  made_up: fig(
    720,
    300,
    'Three calls about one invoice that has no order number on it. The first answer is N/A, which is true, and the check refuses it. The second is PO-4471, which is made up, and the check refuses it because it has only four digits. The third is PO-447100, which is made up as well, and the check accepts it. It goes to the payment system.',
    'The only true answer is the first one, and it’s refused. Each message after it teaches the model what a passing answer looks like.',
    `${T(20, 34, 'The page: no order number', 'strong')}
${box(20, 60, 190, 66, '“N/A”|true')}
${box(265, 60, 190, 66, '“PO-4471”|made up', 'start')}
${box(510, 60, 190, 66, '“PO-447100”|made up', 'start')}
${arrow('M115 130V178')}
${arrow('M360 130V178')}
${arrow('M605 130V178')}
${box(20, 184, 190, 66, 'refused|not PO- and six digits')}
${box(265, 184, 190, 66, 'refused|not six digits')}
${box(510, 184, 190, 66, 'accepted|on its way to be paid', 'pool')}
${arrow('M214 206C246 200 232 104 259 96')}
${arrow('M459 206C491 200 477 104 504 96')}
${T(20, 284, 'call 1', 'small')}
${T(265, 284, 'call 2', 'small')}
${T(510, 284, 'call 3', 'small')}`
  ),

  ways_out: fig(
    720,
    340,
    'The model answers, and your checks look at the answer: its shape, its rules and the page. If all is well, it is done, and an empty order number goes to the buying team. If the model slipped, it is asked again, with what was wrong. If it gives the same answer twice, or has had two repairs, it goes to a person. If the answer was cut off or refused, it goes to an engineer, who looks at the call.',
    'One way back, and three ways out. The way back is only for mistakes that the model can put right by looking again.',
    `${box(20, 130, 140, 66, 'Model|reads the page', 'start')}
${box(250, 130, 150, 66, 'Your checks|rules, and the page')}
${arrow('M164 152H244')}
${T(204, 143, 'answer', 'small', 'middle')}
${arrow('M325 200C318 262 98 262 90 202')}
${T(207, 274, 'a slip: ask again,', 'small', 'middle')}
${T(207, 293, 'and say what’s wrong', 'small', 'middle')}
${box(530, 24, 170, 66, 'done|null goes to buying', 'pool')}
${box(530, 130, 170, 66, 'review|a person looks')}
${box(530, 236, 170, 66, 'cut off|look at the call')}
${arrow('M404 146L524 68')}
${T(444, 92, 'all fits', 'small', 'middle')}
${arrow('M404 163H524')}
${T(464, 154, 'same twice', 'small', 'middle')}
${arrow('M404 180L524 258')}
${T(440, 240, 'no whole', 'small', 'middle')}
${T(440, 258, 'answer', 'small', 'middle')}`
  ),
};
