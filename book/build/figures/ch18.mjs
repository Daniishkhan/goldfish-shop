import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 18
export const figures = {
  what_stays: fig(
    720,
    330,
    'A long conversation on the left, with four kinds of text in it, and what becomes of each on the right. What people typed is pinned, word for word. Old results go to files, and leave a note. Old steps become a summary. The last three steps stay as they are.',
    'Only the old steps are written again by a model. Everything else is kept, or kept somewhere else.',
    `${T(20, 28, 'In the conversation', 'strong')}
${T(400, 28, 'What the next request has', 'strong')}
${box(20, 44, 250, 58, 'what people typed|“Leave the audit tables alone”')}
${box(20, 114, 250, 58, 'old results|logs, rows, tables')}
${box(20, 184, 250, 58, 'old steps|what it did, and why')}
${box(20, 254, 250, 58, 'the last three steps|what it’s in the middle of')}
${arrow('M276 73H392')}
${arrow('M276 143H392')}
${arrow('M276 213H392')}
${arrow('M276 283H392')}
${T(334, 64, 'pinned', 'small', 'middle')}
${T(334, 134, 'saved', 'small', 'middle')}
${T(334, 204, 'summarised', 'small', 'middle')}
${T(334, 274, 'kept', 'small', 'middle')}
${box(400, 44, 300, 58, 'the same words|every time', 'pool')}
${box(400, 114, 300, 58, 'a note|and the name of the file', 'pool')}
${box(400, 184, 300, 58, 'a summary|with something missing', 'start')}
${box(400, 254, 300, 58, 'the same words|until they’re old', 'pool')}`
  ),

  two_doors: fig(
    720,
    300,
    'Two rules on their way through the job. The rule about audit tables was typed by a person. It is pinned at the first summary, and it is in the request at step 1,200. The rule about legal hold was read from the runbook at step 2. At step 24 that result is cleared, and only a pointer is left. Later, the summary says that the agent has read the runbook. At step 1,200 the rule is not in the request.',
    'The pins only catch what comes in through one door. The second rule came in through the other.',
    `${T(20, 28, 'Typed by a person: the audit tables', 'strong')}
${box(20, 42, 150, 62, 'in the chat|from step 1')}
${arrow('M176 73H204')}
${box(210, 42, 230, 62, 'pinned|word for word', 'pool')}
${arrow('M446 73H474')}
${box(480, 42, 220, 62, 'still there|at step 1,200', 'pool')}
<path class="divide" d="M20 134H700"/>
${T(20, 170, 'Read from a file: the legal hold', 'strong')}
${box(20, 184, 150, 62, 'in a result|from step 3')}
${arrow('M176 215H204')}
${box(210, 184, 110, 62, 'cleared|at step 24')}
${arrow('M326 215H354')}
${box(360, 184, 160, 62, 'summarised|“Read the runbook”')}
${arrow('M526 215H554')}
${box(560, 184, 140, 62, 'gone|and no error', 'start')}
${T(20, 282, 'Every step on this line was right, and the rule is gone.', 'small')}`
  ),
};
