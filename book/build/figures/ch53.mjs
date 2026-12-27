import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 53
export const figures = {
  lora_53: fig(
    720,
    306,
    'A large square stands for the model’s own weights: 4,096 by 4,096, or 16.8 million numbers, frozen. To the right of a plus sign are a tall thin strip, 4,096 by 8, that starts as zeros, and a wide thin strip, 8 by 4,096, that starts as small noise. Together the strips are 65,536 numbers, and they are the only ones that are trained.',
    'Only the two strips are trained. They’re drawn far too thick: at the same scale as the square, you couldn’t see them.',
    `${box(20, 36, 210, 210, 'the model’s own|4,096 × 4,096|frozen', 'pool')}
${T(125, 278, '16.8 million numbers', 'strong', 'middle')}
${T(262, 150, '+', 'strong', 'middle')}
<rect x="296" y="36" width="20" height="210" rx="6" class="box start"/>
<rect x="336" y="36" width="210" height="20" rx="6" class="box start"/>
${T(336, 88, 'wide: 8 × 4,096', 'strong')}
${T(336, 109, 'starts as small noise', 'small')}
${T(336, 160, 'tall: 4,096 × 8', 'strong')}
${T(336, 181, 'starts as zeros', 'small')}
${T(296, 278, 'the adapter: 65,536 numbers', 'strong')}`
  ),

  two_ways_53: fig(
    720,
    300,
    'Two ways to an answer. At the top, the prompt has today’s price, $16, and the model can read it from there. At the bottom, the training left June’s price, $14, in the model’s weights, and the model can remember it. Both lead to the answer. In June both say $14, so a test can’t see which one was used.',
    'As long as both ways give the same price, no test can tell which one the model took.',
    `${box(20, 30, 190, 66, 'the prompt|today: $16', 'pool')}
${box(20, 196, 190, 66, 'the weights|trained in June: $14', 'start')}
${box(420, 113, 150, 66, 'the answer|$16 or $14?')}
${arrow('M216 63C330 63 380 90 416 128')}
${arrow('M216 229C330 229 380 202 416 164', 'thick')}
${T(262, 50, 'it reads', 'strong')}
${T(262, 258, 'it remembers', 'strong')}
${T(20, 152, 'In June both say $14', 'small')}`
  ),
};
