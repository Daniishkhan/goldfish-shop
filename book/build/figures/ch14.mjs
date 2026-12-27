import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 14
export const figures = {
  verify_loop: fig(
    720,
    300,
    'The loop as a drawing. The model hands its work to the check. If the check says failed, the first failure goes back to the model, three tries at most. If it says passed, the work gets a tick. If the check could not run, the job goes to whoever looks after the runner. After the third failure, the job goes to a person.',
    'Only one arrow leads to a tick. The other two ways out say in words that there isn’t one.',
    `${box(20, 112, 132, 66, 'the model|does the work')}
${box(262, 112, 140, 66, 'the check|your code, your tests', 'start')}
${box(560, 20, 140, 62, 'passed|a green tick', 'pool')}
${box(560, 114, 140, 62, 'a person|with the last failure')}
${box(560, 208, 140, 62, 'the runner|needs mending')}
${arrow('M156 132H256')}
${T(206, 122, 'job.py', 'small', 'middle')}
${arrow('M330 182C322 250 96 250 88 184')}
${T(209, 258, 'the first failure,', 'small', 'middle')}
${T(209, 276, 'three tries at most', 'small', 'middle')}
${arrow('M406 130L554 56')}
${T(452, 76, 'passed', 'small', 'middle')}
${arrow('M406 145H554')}
${T(480, 137, 'no tries left', 'small', 'middle')}
${arrow('M406 162L554 236')}
${T(448, 226, 'couldn’t check', 'small', 'middle')}`
  ),
};
