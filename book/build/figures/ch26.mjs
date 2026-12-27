import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 26
export const figures = {
  save_gap: fig(
    720,
    212,
    'One step on a line of time: load the last checkpoint, do the work of step 61, save checkpoint 61. A crash is marked between the work and the save. An arrow leads from the crash back to the start of the work. After the crash, the last checkpoint in the table is still number 60, so step 61 runs again.',
    'A crash in the gap: the work is done and paid for, and the table still says 60.',
    `${box(20, 92, 142, 66, 'checkpoint 60|in the table', 'pool')}
${box(204, 92, 164, 66, 'the work|fetch filing 61')}
${box(520, 92, 178, 66, 'checkpoint 61|never written')}
${arrow('M166 125H198')}
<path class="divide" d="M374 125H514"/>
${T(444, 112, 'the server dies', 'strong', 'middle')}
${arrow('M444 88C444 26 286 26 286 84', 'thick')}
${T(365, 28, 'so step 61 runs again', 'small', 'middle')}
${T(20, 196, 'Before the crash', 'small')}
${T(520, 196, 'It didn’t get this far', 'small')}`
  ),

  two_servers: fig(
    720,
    330,
    'Two servers and a database. Server 1, before 2 o’clock, saved 60 files on its own disk and a checkpoint with 60 names in the database. Server 2, after 2 o’clock, loads the checkpoint and gets the 60 names. Its own disk has no files. The files on server 1 are gone with it.',
    'The names came across and the files didn’t. Only what’s in the middle survives a restart.',
    `${T(20, 28, 'Server 1, until 2 o’clock', 'strong')}
${T(496, 28, 'Server 2, after it', 'strong')}
${box(20, 48, 204, 70, 'the agent|step 60')}
${box(20, 226, 204, 74, 'its disk|60 files, gone at 2', 'start')}
${box(278, 48, 164, 70, 'the database|60 names', 'pool')}
${box(496, 48, 204, 70, 'the agent|carries on at step 61')}
${box(496, 226, 204, 74, 'its disk|no files', 'start')}
${arrow('M228 83H272')}
${arrow('M446 83H490')}
${arrow('M122 122V220')}
${T(134, 178, 'the text', 'small')}
${arrow('M598 122V220')}
${T(610, 178, 'search', 'small')}
<path class="divide" d="M228 263H490"/>
${T(359, 252, 'no way across', 'small', 'middle')}`
  ),
};
