import { T, box, arrow, fig } from './helpers.mjs';

// Part 6: many jobs at once
export const figures = {
  sql_leases: fig(
    720,
    366,
    'A timeline with three rows: worker A, the job in the table, and worker B. At 0 seconds, A claims the job and gets token 1. A freezes, and at 30 seconds its lease runs out. B claims the job straight away and gets token 2. At 40 seconds, A wakes up and tries to save with token 1. The table has token 2, so it refuses.',
    'The row remembers the newest token. A comes back with an old one, and is refused.',
    `${T(20, 71, 'Worker A', 'strong')}
${T(20, 185, 'Job 812', 'strong')}
${T(20, 299, 'Worker B', 'strong')}
${box(112, 36, 126, 60, 'claims|gets token 1')}
<path class="divide" d="M246 66H556"/>
${T(401, 56, 'frozen', 'small', 'middle')}
${box(564, 36, 136, 60, 'wakes up|shows token 1', 'start')}
${box(112, 150, 270, 60, 'token 1|A has it, until 30s', 'pool')}
${box(420, 150, 280, 60, 'token 2|B has it', 'pool')}
${box(420, 264, 126, 60, 'claims|gets token 2')}
${arrow('M175 100V144')}
${arrow('M483 260V216')}
${arrow('M632 100V144', 'thick')}
${T(644, 127, 'refused', 'strong')}
${T(112, 354, '0s', 'small')}
${T(420, 354, '30s', 'small')}
${T(564, 354, '40s', 'small')}`
  ),

  job_states: fig(
    720,
    322,
    'The states of a job. Queued goes to running when a worker claims it. Running goes to done when the answer is saved, to review when the check fails, and to dead after the third try or when the file will never open. Review goes to done when a person decides. Running goes back to queued when a worker hands the file back. When a lease runs out, the file stays in running, and the next worker claims it.',
    'Only done is an end. In every other box the file is waiting: for a worker, for the model, for a person or for an engineer.',
    `${box(20, 130, 132, 62, 'queued|waiting')}
${box(286, 130, 140, 62, 'running|lent to a worker', 'start')}
${box(566, 24, 134, 62, 'done|answer saved', 'pool')}
${box(566, 130, 134, 62, 'review|for a person', 'pool')}
${box(566, 236, 134, 62, 'dead|for an engineer', 'pool')}
${arrow('M156 150H280')}
${T(218, 141, 'claim', 'small', 'middle')}
${arrow('M300 196C290 246 100 246 88 198')}
${T(194, 256, 'handed back', 'small', 'middle')}
${arrow('M330 126C322 68 392 68 384 124')}
${T(357, 56, 'the lease runs out,', 'small', 'middle')}
${T(357, 74, 'and the next worker claims it', 'small', 'middle')}
${arrow('M430 148L560 66')}
${arrow('M430 161H560')}
${T(495, 152, 'check failed', 'small', 'middle')}
${arrow('M430 174L560 256')}
${T(452, 240, 'third try, or it', 'small', 'middle')}
${T(452, 257, 'will never open', 'small', 'middle')}
${arrow('M633 126V92')}
${T(624, 113, 'a person decides', 'small', 'end')}`
  ),
};
