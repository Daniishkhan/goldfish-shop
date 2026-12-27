import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 11
export const figures = {
  lanes: fig(
    720,
    330,
    'A question goes to the router. If its kind is on the list, it goes to the fast lane: a small model that does not think. Everything else goes to the slow lane: a big model that thinks. The fast lane\'s answer is checked. If it decides about cover, the question goes to the slow lane as well. Otherwise the answer goes to the customer. The slow lane\'s answer goes to the customer, and if there is none in time, a person takes over.',
    'Only what’s on the list may skip the thinking. Whatever the router doesn’t know goes to the slow lane.',
    `${box(20, 134, 116, 62, 'router|names the kind')}
${box(232, 40, 150, 62, 'fast lane|small, no thinking')}
${box(232, 228, 150, 62, 'slow lane|big, thinks first', 'start')}
${arrow('M100 130C120 76 170 71 226 71')}
${T(128, 56, 'on the list', 'small', 'middle')}
${arrow('M100 200C120 252 170 259 226 259', 'thick')}
${T(112, 286, 'everything else', 'small', 'middle')}
${box(462, 40, 104, 62, 'check|any verdict?')}
${arrow('M386 71H456')}
${arrow('M514 106C514 170 400 160 338 222')}
${T(478, 164, 'yes: think after all', 'small')}
${box(610, 40, 98, 62, 'customer', 'pool')}
${arrow('M570 71H604')}
${arrow('M386 248C560 240 659 210 659 108')}
${box(560, 254, 148, 58, 'a person|if time runs out')}
${arrow('M386 278H554')}`
  ),

  cut_off: fig(
    720,
    300,
    'Two timelines for one question that needs 4,000 tokens of thinking. With a limit of 20 seconds, the model thinks for 20 seconds and is cut off, three times over. At 60 seconds there is still no answer. Without the limit, it thinks for 50 seconds, writes the answer, and is finished at 52.',
    'Orange is thinking that’s thrown away. Each new try starts from nothing, so the first word is never written.',
    `${T(20, 34, 'A limit of 20 seconds, and three tries', 'strong')}
${box(20, 50, 196, 58, 'thinks|cut off at 20s', 'start')}
${box(222, 50, 196, 58, 'thinks again|cut off at 40s', 'start')}
${box(424, 50, 196, 58, 'and again|cut off at 60s', 'start')}
${T(632, 84, 'no answer', 'strong')}
<path class="divide" d="M20 142H700"/>
${T(20, 178, 'No limit', 'strong')}
${box(20, 194, 500, 58, 'thinks for 50 seconds')}
<rect x="522" y="194" width="22" height="58" rx="6" class="box pool"/>
${T(554, 228, 'answers at 52s', 'strong')}
${T(20, 286, '0s', 'small')}
${T(220, 286, '20s', 'small', 'middle')}
${T(421, 286, '40s', 'small', 'middle')}
${T(622, 286, '60s', 'small', 'middle')}`
  ),
};
