import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 46
export const figures = {
  shared_bank_46: fig(
    720,
    330,
    'Two rows. In the first, two tries share one bank. The first try blocks the card. The second try only says that it did. The card is still blocked from before, so the grader passes both. In the second row, each try gets a new bank. The first try blocks the card and passes. The second only says so, the card in its own bank is active, and the grader fails it.',
    'The agent does the same in both rows. With a shared bank, the first try pays for the second.',
    `${T(20, 28, 'One bank for both tries', 'strong')}
${box(20, 44, 150, 62, 'Try 1|blocks the card')}${arrow('M174 75H206')}
${box(212, 44, 150, 62, 'credit: blocked|the grader: pass', 'pool')}${arrow('M366 75H398')}
${box(404, 44, 150, 62, 'Try 2|only says so', 'start')}${arrow('M558 75H590')}
${box(596, 44, 112, 62, 'still blocked|pass', 'start')}
<path class="divide" d="M20 134H700"/>
${T(20, 168, 'A new bank for each try', 'strong')}
${box(20, 184, 150, 56, 'Try 1|blocks the card')}${arrow('M174 212H206')}
${box(212, 184, 150, 56, 'credit: blocked|the grader: pass', 'pool')}
${box(20, 256, 150, 56, 'Try 2|only says so', 'start')}${arrow('M174 284H206')}
${box(212, 256, 150, 56, 'credit: active|the grader: fail', 'pool')}
${T(384, 289, 'Now you know that it slipped', 'small')}`
  ),
};
