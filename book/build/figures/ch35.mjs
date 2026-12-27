import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 35
export const figures = {
  three_ways_in: fig(
    720,
    372,
    'Three ways into a running job, one in each row. A signal is written in the history first, and the sender hears "received". The job sees it afterwards. An update goes to the check first. If it passes, it is written in the history and the sender hears "done". If it does not, nothing is written and the sender hears "refused". A query goes straight to the job, which answers with how things stand. The history is not touched.',
    'What each one writes, and what the sender hears. Only the update can be refused, and a query never leaves a row.',
    `${T(20, 28, 'Sender', 'strong')}
${T(262, 28, 'What happens', 'strong')}
${T(560, 28, 'The sender hears', 'strong')}
${box(20, 46, 130, 60, 'signal|“3 more fees”')}
${arrow('M156 76H220')}
${box(226, 46, 130, 60, 'write it|a new row', 'pool')}
${arrow('M362 76H554')}
${box(560, 46, 140, 60, 'received|and no more')}
<path class="divide" d="M20 126H700"/>
${box(20, 166, 130, 60, 'update|“yes to $180”')}
${arrow('M156 196H220')}
${box(226, 166, 130, 60, 'check it|before writing', 'start')}
${arrow('M362 184H400')}
${box(406, 146, 110, 54, 'write it|a new row', 'pool')}
${arrow('M522 173H554')}
${box(560, 146, 140, 54, 'done')}
${arrow('M291 232V240C291 244 293 246 297 246H554')}
${T(380, 238, 'nothing is written', 'small')}
${box(560, 220, 140, 54, 'refused|and why', 'start')}
<path class="divide" d="M20 292H700"/>
${box(20, 306, 130, 60, 'query|“how much?”')}
${arrow('M156 336H220')}
${box(226, 306, 130, 60, 'read it|no row')}
${arrow('M362 336H554')}
${box(560, 306, 140, 60, '$180|just now')}`
  ),
  stale_yes: fig(
    720,
    300,
    'A timeline with three rows: the supervisor, the job, and the customer. At 11:40 the supervisor opens the page and it says $180. At 11:47 a message from the customer changes the proposal to $1,860. At 11:52 the supervisor presses Approve, still looking at $180, and the job, which now says $1,860, pays that.',
    'Between the reading and the click, the page and the job said different things. A yes that says “to $180” would have been refused.',
    `${T(20, 71, 'Page', 'strong')}
${T(20, 165, 'Job', 'strong')}
${T(20, 253, 'Customer', 'strong')}
${box(112, 36, 420, 60, 'the page says $180|it was right at 11:40')}
${box(560, 36, 140, 60, 'Approve|a yes to $180', 'start')}
${box(112, 130, 230, 60, '$180|3 fees', 'pool')}
${box(362, 130, 338, 60, '$1,860|31 fees', 'start')}
${box(290, 224, 144, 50, 'writes again')}
${arrow('M362 220V196')}
${arrow('M630 100V124', 'thick')}
${T(112, 294, '11:40', 'small')}
${T(362, 294, '11:47', 'small', 'middle')}
${T(630, 294, '11:52', 'small', 'middle')}`
  ),
};
