import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 21
export const figures = {
  pushed_out: fig(
    720,
    330,
    'Three ranked lists, each from left to right. By words: passage E-4012 is first, and 49 others come after it. By meaning: 50 passages, and E-4012 is not among them. Joined: places 1 to 10 are passages that both searches found, and the assistant reads those. Places 11 to 16 are also passages that both found. E-4012 is at place 17, after the cut.',
    'All 16 passages that both searches found come before the one that only one of them found, however good it was there.',
    `${T(20, 71, 'By words', 'strong')}
${T(20, 171, 'By meaning', 'strong')}
${T(20, 271, 'Joined', 'strong')}
${box(126, 36, 100, 60, 'E-4012|1st', 'start')}
${box(236, 36, 464, 60, '49 others|2nd to 50th')}
${box(126, 136, 574, 60, '50 passages, and E-4012 isn’t one|1st to 50th')}
${box(126, 236, 214, 60, 'found by both|1st to 10th', 'pool')}
${box(364, 236, 110, 60, 'by both|11 to 16')}
${box(484, 236, 100, 60, 'E-4012|17th', 'start')}
${box(594, 236, 106, 60, 'the rest|from 18th')}
<path class="divide" d="M352 218V316"/>
${T(340, 320, 'the assistant reads these', 'small', 'end')}
${T(364, 320, 'and never sees these', 'small')}`
  ),

  stages: fig(
    720,
    330,
    'The path of a question. Two searches, by words and by meaning, each give their top 20. Together that is 37 passages, and the right one is among them for 480 of 500 questions. A reranker reads the 37 and keeps the best ten, with a seat for the word search’s first result, and the right one is there for 459 of 500. Then the model writes an answer from those ten.',
    'A stage can’t bring back what the one before it dropped. So measure after each of them.',
    `${box(20, 30, 150, 62, 'by words|top 20')}
${box(20, 128, 150, 62, 'by meaning|top 20')}
${box(222, 79, 130, 62, '37 to read|both tops', 'pool')}
${box(404, 79, 130, 62, 'reranker|ten, one seat', 'start')}
${box(586, 79, 114, 62, 'model|answers')}
${arrow('M174 61C196 64 204 82 216 96')}
${arrow('M174 159C196 156 204 138 216 124')}
${arrow('M356 110H398')}
${arrow('M538 110H580')}
<path class="divide" d="M20 216H700"/>
${T(20, 248, 'The right one', 'small')}
${T(20, 268, 'is still there', 'small')}
${T(287, 252, '480', 'strong', 'middle')}
${T(287, 274, 'of 500', 'small', 'middle')}
${T(469, 252, '459', 'strong', 'middle')}
${T(469, 274, 'of 500', 'small', 'middle')}
${T(643, 252, 'is it right?', 'strong', 'middle')}
${T(643, 274, 'a separate test', 'small', 'middle')}
${T(287, 310, '20 lost by searching', 'small', 'middle')}
${T(469, 310, '21 lost by sorting', 'small', 'middle')}`
  ),
};
