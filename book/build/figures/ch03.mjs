import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 3
export const figures = {
  meaning_map: fig(
    720,
    330,
    'Four arrows from one corner. To the right means about money coming back, and up means about cards. The question, get my money back, points nearly straight to the right. The refund policy points almost the same way. Lost or stolen card points nearly straight up. Terms and conditions points halfway between them, and its arrow is much longer than the others.',
    'The longest arrow has the biggest dot product. The refund policy has the smallest angle, and cosine similarity only looks at that.',
    `<path class="divide" d="M60 290H470M60 290V24"/>
${T(470, 316, 'about money coming back', 'small', 'end')}
${T(72, 34, 'about cards', 'small')}
${arrow('M60 290L226 250', 'thick')}
${T(234, 246, 'get my money back', 'strong')}
${arrow('M60 290L250 278')}
${T(258, 283, 'Refund policy', 'small')}
${arrow('M60 290L92 122')}
${T(84, 108, 'Lost or stolen card', 'small')}
${arrow('M60 290L330 46')}
${T(342, 48, 'Terms and conditions', 'small')}
${T(342, 68, 'some of everything, so it’s long', 'small')}`
  ),

  two_indexes: fig(
    720,
    340,
    'Two ways to change the model. At the top, one set of vectors: 4,000 from the new model and 396,000 from the old one, in the same place. A question from the new model can only match the 4,000. At the bottom, two sets side by side: 400,000 vectors from the old model and 400,000 from the new one. A setting called live says which of them searches use.',
    'Above, new vectors replace old ones a few at a time. Below, they’re made beside them, and one setting moves every search at once.',
    `${T(20, 28, 'Written over', 'strong')}
${box(20, 44, 124, 62, '4,000|new model', 'start')}
${box(150, 44, 330, 62, '396,000|old model', 'pool')}
${T(496, 70, 'a new question can only', 'small')}
${T(496, 90, 'match the first box', 'small')}
<path class="divide" d="M20 134H700"/>
${T(20, 168, 'Side by side', 'strong')}
${box(20, 184, 330, 56, '400,000|old model', 'pool')}
${box(20, 262, 330, 56, '400,000|new model', 'start')}
${box(490, 220, 200, 62, 'live|which one to search')}
${arrow('M484 243L356 214')}
${arrow('M484 260L356 288')}
${T(424, 210, 'today', 'small', 'middle')}
${T(424, 306, 'after the switch', 'small', 'middle')}`
  ),
};
