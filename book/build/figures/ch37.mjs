import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 37
export const figures = {
  first_answer_37: fig(
    720,
    330,
    'Two timelines of transfer 812, which is six weeks old when the fix goes out. In the first, the patch has one name. The replay asks for it in week 1, finds an old step there, and gets the answer no. In week 7, which is new, it gets the same no, and the member is not asked. In the second, each week has a name of its own. Weeks 1 to 6 get a no. Week 7 is asked under a new name, at the end of the history, and gets a yes, so the member is asked.',
    'The old weeks answer no in both. Only a new name gets a new answer in week 7.',
    `${T(20, 32, 'One name for the whole job', 'strong')}
${box(20, 48, 270, 62, 'weeks 1 to 6|already in the history', 'pool')}
${box(356, 48, 200, 62, 'week 7|the old way', 'start')}
${T(20, 136, '“still-wanted”? No, there’s an old step here.', 'small')}
${arrow('M294 79H350')}
${T(322, 68, 'no', 'strong', 'middle')}
${T(356, 136, 'The same answer. Nothing asks.', 'small')}
<path class="divide" d="M20 164H700"/>
${T(20, 198, 'A new name each week', 'strong')}
${box(20, 214, 270, 62, 'weeks 1 to 6|already in the history', 'pool')}
${box(356, 214, 200, 62, 'week 7|asks the member', 'pool')}
${T(20, 302, '“still-wanted-1” to “-6”? No.', 'small')}
${T(356, 302, '“still-wanted-7”? Yes, nothing’s here yet.', 'small')}`
  ),

  new_history_37: fig(
    720,
    300,
    'Job 812 has two runs. Run 1 has a history that is full, and it closes. What it knows goes to run 2 as a small state: the letters sent, the reference and the notes. Run 2 starts with an empty history. A member’s message that arrives while run 1 is closing is addressed to the job, so it waits and run 2 reads it.',
    'The state goes over by hand, so what isn’t in it is gone. The message is addressed to the job, so it’s still there.',
    `${T(20, 30, 'Job 812', 'strong')}
${box(20, 46, 190, 84, 'run 1|a full history|closed', 'pool')}
${box(290, 46, 150, 84, 'the state|letters, reference|and notes', 'start')}
${box(520, 46, 180, 84, 'run 2|an empty history', 'pool')}
${arrow('M214 88H284')}
${arrow('M444 88H514')}
${box(20, 206, 420, 62, '“only move half of it”|arrives while run 1 is closing')}
${arrow('M444 237H610V136')}
${T(456, 226, 'waits for the job', 'small')}`
  ),
};
