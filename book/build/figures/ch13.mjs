import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 13
export const figures = {
  loop_exits: fig(
    720,
    392,
    'The loop and its ways out. Your code asks whether there may be another step. If yes, it asks the model, and if the model wants a tool, it runs the tool and goes back to the question. If the model wants no tool, the stop reason says whether the run is finished, cut off or refused. If your code says no, the run ends as cancelled, out of steps, money or time, or going in circles. All of those go to a person, with what the run found. Only a crash goes back to the queue.',
    'Two sides can end a run: the model on the right, and your code on the left. Only one of the endings is an answer, and it still has to be checked.',
    `${box(20, 24, 210, 62, 'another step?|your code decides', 'start')}
${box(330, 24, 160, 62, 'ask the model')}
${box(330, 158, 160, 62, 'run the tool|with a timeout')}
${arrow('M236 55H324')}
${T(280, 44, 'yes', 'small', 'middle')}
${arrow('M410 92V152')}
${T(400, 127, 'it wants a tool', 'small', 'end')}
${arrow('M324 189H200V92')}
${T(262, 210, 'the result', 'small', 'middle')}
${arrow('M60 92V262')}
${T(72, 140, 'no', 'small')}
${box(20, 268, 210, 84, 'stopped|out of steps, money or time|in circles, or cancelled', 'start')}
${arrow('M236 310H324')}
${box(330, 268, 160, 84, 'a person|gets what it found,|and why it stopped', 'pool')}
${arrow('M496 55H554')}
${box(560, 24, 140, 62, 'it stops asking|why?')}
${arrow('M630 92V152')}
${T(642, 127, 'finished', 'small')}
${box(560, 158, 140, 62, 'an answer|check the evidence', 'pool')}
${arrow('M570 92C528 150 528 240 496 280')}
${T(540, 262, 'cut off, refused,', 'small')}
${T(540, 280, 'or no evidence', 'small')}`
  ),
};
