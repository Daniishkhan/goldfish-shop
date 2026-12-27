import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 8
export const figures = {
  what_goes_where: fig(
    720,
    300,
    'Three columns. The system prompt is the same for every passenger, and holds the job, the rules with their reasons, the examples, and what to do when no rule fits. This request is different each time, and holds the facts from the booking and the message, marked as the customer’s. Your code holds the limits and payments, the check that no fact is missing, and the version that is saved with the answer.',
    'Three places, and each line belongs in one of them. If it has to hold every time, it belongs in the third.',
    `${T(125, 26, 'The system prompt', 'strong', 'middle')}
${T(125, 46, 'the same for every passenger', 'small', 'middle')}
${box(20, 62, 210, 48, 'the job')}
${box(20, 120, 210, 48, 'rules|with their reasons', 'pool')}
${box(20, 178, 210, 48, 'examples', 'pool')}
${box(20, 236, 210, 48, 'when nothing fits', 'pool')}
${T(360, 26, 'This request', 'strong', 'middle')}
${T(360, 46, 'different each time', 'small', 'middle')}
${box(255, 62, 210, 77, 'facts|from the booking')}
${box(255, 149, 210, 77, 'the message|marked as the customer’s', 'start')}
${T(595, 26, 'Your code', 'strong', 'middle')}
${T(595, 46, 'holds even if the model is wrong', 'small', 'middle')}
${box(490, 62, 210, 77, 'limits and payments', 'pool')}
${box(490, 149, 210, 77, 'is a fact missing?|then it isn’t sent', 'pool')}
${box(490, 236, 210, 48, 'the version, saved', 'pool')}`
  ),

  one_corner: fig(
    720,
    300,
    'A grid of two by two. Across the top: the agent paid, and the agent refused. Down the side: the money was not owed, and the money was owed. Not owed and paid is the wrong yes: finance sees it in the accounts. Owed and refused is the wrong no: the passenger goes away, and the team hears nothing. The other two are right. An arrow leads from the wrong yes to the ten examples and the 40 test cases, and nothing leads there from the wrong no.',
    'The examples and the test all came out of one corner. The other mistake is in the opposite one.',
    `${T(214, 24, 'The agent paid', 'strong', 'middle')}
${T(414, 24, 'It refused', 'strong', 'middle')}
${T(14, 84, 'Money', 'strong')}
${T(14, 104, 'not owed', 'strong')}
${T(14, 224, 'Money', 'strong')}
${T(14, 244, 'owed', 'strong')}
${box(120, 40, 188, 110, 'a wrong yes|finance finds it|in the accounts', 'start')}
${box(320, 40, 188, 110, 'right')}
${box(120, 180, 188, 110, 'right')}
${box(320, 180, 188, 110, 'a wrong no|the passenger|goes away', 'start')}
<path class="divide" d="M214 154V166H530V154"/>
${arrow('M530 166V95H556', 'thick')}
${box(562, 40, 144, 110, '10 examples|40 test cases|all of them “no”', 'pool')}
${T(524, 231, 'no example and', 'small')}
${T(524, 251, 'no case from here', 'small')}`
  ),
};
