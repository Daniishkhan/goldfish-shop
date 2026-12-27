import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 24
export const figures = {
  limit_edge: fig(
    720,
    330,
    'The graph of the letters. Write leads to review. An approved letter goes from review to send. A refused letter goes back to write. After five drafts, the bank’s version also leads to send, by the same arrow as an approved letter. The fixed version has a third arrow from review, to a person.',
    'Three things can come out of a review, and the first version had only two arrows. The third one has to lead to a person, and not to the post.',
    `${box(20, 40, 130, 62, 'write|the next draft')}
${box(266, 40, 130, 62, 'review|yes or no')}
${box(566, 40, 134, 62, 'send|in the post', 'pool')}
${box(266, 236, 130, 62, 'person|with the notes', 'pool')}
${arrow('M154 60H260')}
${arrow('M262 84H156')}
${T(208, 50, 'draft', 'small', 'middle')}
${T(208, 106, 'refused', 'small', 'middle')}
${arrow('M400 62H560')}
${T(480, 52, 'approved', 'small', 'middle')}
${arrow('M376 106C400 176 560 176 606 108', 'thick')}
${T(488, 188, 'refused five times: the bank’s version', 'strong', 'middle')}
${arrow('M318 106V230')}
${T(308, 160, 'refused five times:', 'strong', 'end')}
${T(308, 180, 'where it should go', 'small', 'end')}`
  ),

  old_verdict: fig(
    720,
    300,
    'A table with two laps. On lap 1 the draft says $410, facts writes yes, and policy writes no, so it goes back. On lap 2 the draft says $4,100. Facts times out and writes nothing, so its field still holds the yes from lap 1. Policy writes yes. Two times yes, so the letter is sent.',
    'On the second lap, facts wrote nothing. The edge read the yes that belonged to the first draft.',
    `${T(190, 30, 'draft', 'strong', 'middle')}
${T(380, 30, 'facts_ok', 'strong', 'middle')}
${T(570, 30, 'policy_ok', 'strong', 'middle')}
${T(20, 86, 'Lap 1', 'strong')}
${T(20, 196, 'Lap 2', 'strong')}
${box(110, 50, 160, 62, '$410|and a silly promise')}
${box(300, 50, 160, 62, 'yes|it matches', 'pool')}
${box(490, 50, 160, 62, 'no|so it goes back')}
${box(110, 160, 160, 62, '$4,100|the promise is gone')}
${box(300, 160, 160, 62, 'yes|timed out: still lap 1’s', 'start')}
${box(490, 160, 160, 62, 'yes|no promises in it', 'pool')}
${arrow('M380 116V154', 'thick')}
${T(110, 270, 'Two times yes, so $4,100 goes in the post.', 'strong')}`
  ),
};
