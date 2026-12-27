import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 23
export const figures = {
  update_apply: fig(
    720,
    300,
    'On the left, the state with no findings. Two readers, accounts and court, both get it. Each hands back an update with its one finding. One function, apply, joins both updates to the old state, and the result is a new state with two findings. The old state is still there, unchanged.',
    'The readers never write to the state. They hand back what they found, and one function makes the next state.',
    `${box(20, 110, 128, 70, 'state 1|no findings', 'pool')}
${box(196, 30, 128, 62, 'accounts|reads')}
${box(196, 198, 128, 62, 'court|reads')}
${arrow('M134 106C138 70 156 60 190 60')}
${arrow('M134 184C138 220 156 230 190 230')}
${box(366, 30, 148, 62, 'update|"owes $41 million"', 'start')}
${box(366, 198, 148, 62, 'update|"sued in March"', 'start')}
${arrow('M328 61H360')}
${arrow('M328 229H360')}
${box(396, 122, 88, 46, 'apply')}
${arrow('M440 96V117')}
${arrow('M440 194V173')}
${arrow('M152 145H390')}
${box(560, 110, 140, 70, 'state 2|both findings', 'pool')}
${arrow('M488 145H554')}
${T(20, 204, 'stays as it was', 'small')}`
  ),

  five_of_five: fig(
    720,
    282,
    'A timeline of one review. Four readers finish: accounts, owners, news and contracts. The news reader is run twice, so the counter goes up five times: accounts makes one, owners two, news three, news again four, contracts five. At five the summary is written. The court reader is still reading at that moment, and it finishes afterwards, when the counter goes to six.',
    'The counter reaches five while the court is still being read.',
    `${T(20, 32, 'What the counter gets', 'strong')}
${box(20, 48, 88, 58, '1|accounts', 'pool')}
${box(118, 48, 88, 58, '2|owners', 'pool')}
${box(216, 48, 88, 58, '3|news', 'pool')}
${box(314, 48, 88, 58, '4|news again', 'start')}
${box(412, 48, 88, 58, '5|contracts', 'pool')}
${box(612, 48, 88, 58, '6|court')}
<path class="divide" d="M506 34V262"/>
${T(518, 140, 'The summary', 'strong')}
${T(518, 160, 'goes out here', 'small')}
${T(20, 188, 'The court reader', 'strong')}
${box(20, 204, 676, 46, 'still reading, because it has the most to read')}
${arrow('M656 200V112')}`
  ),
};
