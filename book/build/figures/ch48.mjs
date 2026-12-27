import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 48
export const figures = {
  judge_counts: fig(
    720,
    276,
    'Two hundred answers in four boxes. The experts called 180 of them right. The judge passed 174 of those and failed 6. The experts called 20 wrong. The judge passed 6 of those and failed 14.',
    'They agree on two of the boxes: 174 and 14. The other two hold different mistakes, and only one of those reaches a customer.',
    `${T(286, 26, '180 right answers', 'strong', 'middle')}${T(570, 26, '20 wrong answers', 'strong', 'middle')}
${T(20, 82, 'The judge', 'strong')}${T(20, 102, 'passed 180', 'small')}
${T(20, 190, 'The judge', 'strong')}${T(20, 210, 'failed 20', 'small')}
${box(150, 44, 272, 96, '174|they agree', 'pool')}
${box(434, 44, 272, 96, '6|wrong, and the customer gets it', 'start')}
${box(150, 152, 272, 96, '6|right, and an expert reads it for nothing', 'start')}
${box(434, 152, 272, 96, '14|they agree', 'pool')}`
  ),

  judge_same_page: fig(
    720,
    286,
    'The search finds a page in the 2026 booklet. The assistant reads that page and answers: yes, you are covered. The judge reads the same page and says: yes, the passage says that. The customer has the 2023 booklet. Only an expert opens that one, and says: no, a washing machine is not covered.',
    'The assistant and the judge read the same page, so they make the same mistake.',
    `${box(20, 46, 216, 72, 'The 2026 booklet|what the search found', 'start')}
${arrow('M240 68L304 50')}${arrow('M240 96L304 114')}
${box(310, 20, 390, 56, 'The assistant reads it|“Yes, you’re covered.”', 'start')}
${box(310, 88, 390, 56, 'The judge reads it too|“Yes, that’s what the passage says.”', 'start')}
<line x1="20" y1="168" x2="700" y2="168" class="divide"/>
${box(20, 192, 216, 72, 'The 2023 booklet|what the customer has', 'pool')}
${arrow('M240 228H304')}
${box(310, 192, 390, 72, 'Only an expert opens this one|“No. A washing machine isn’t covered.”', 'pool')}`
  ),
};
