import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 2
export const figures = {
  token_loop: fig(
    720,
    300,
    'The loop that writes an answer. The text so far, "We paid the builder $", goes into the model. The model gives scores for every token that it knows: 4 gets 60% and 41 gets 40%. Your settings and a roll of the dice pick one of them, 41. It is added to the end of the text, and the whole text goes into the model again.',
    'One round, one token. The model does the arithmetic, a few lines of ordinary code roll the dice, and what they pick can’t be taken back.',
    `${box(20, 30, 250, 74, 'the text so far|“We paid the builder $”', 'pool')}
${box(344, 30, 120, 74, 'the model|only arithmetic')}
${box(540, 30, 160, 74, 'a chance for each|“4” 60%, “41” 40%')}
${arrow('M274 67H338')}
${arrow('M468 67H534')}
${box(344, 190, 356, 74, 'pick one|temperature, top-p and a roll of the dice', 'start')}
${arrow('M620 108V184')}
${box(20, 190, 250, 74, '“41”|goes on the end of the text')}
${arrow('M340 227H276')}
${arrow('M145 186V110', 'thick')}
${T(158, 152, 'and round again,', 'small')}
${T(158, 170, 'with the whole text', 'small')}`
  ),

  three_readings: fig(
    720,
    330,
    'One torn file, read three times in two ways. At temperature 0 all three readings say $4,100, so the file is marked as checked, and the amount is wrong. With the dice left on, the readings say $4,100, $41,000 and $4,100, so they differ and the file goes to a person.',
    'The same file and the same doubt. Only the second row lets you see it.',
    `${T(20, 34, 'At temperature 0', 'strong')}
${box(20, 50, 112, 62, '$4,100|first')}
${box(144, 50, 112, 62, '$4,100|second')}
${box(268, 50, 112, 62, '$4,100|third')}
${arrow('M386 81H444')}
${box(450, 50, 250, 62, 'marked as checked|and it’s wrong', 'start')}
<path class="divide" d="M20 146H700"/>
${T(20, 190, 'With the dice left on', 'strong')}
${box(20, 206, 112, 62, '$4,100|first')}
${box(144, 206, 112, 62, '$41,000|second', 'pool')}
${box(268, 206, 112, 62, '$4,100|third')}
${arrow('M386 237H444')}
${box(450, 206, 250, 62, 'they differ|so a person looks', 'pool')}
${T(20, 306, 'The file has an estimate of $4,100 and a payment of $41,000, and the model gives them 60% and 40%.', 'small')}`
  ),
};
