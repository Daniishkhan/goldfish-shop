import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 58
export const figures = {
  freeze_58: fig(
    720,
    372,
    'Two halves, each with a room for four sandboxes. In the upper half, all four belong to agents that have finished. Each keeps its own and asks for a clean one, and the room is full, so all four wait for each other. In the lower half, the four agents have saved their changes to branches and given their sandboxes back. Two of the sandboxes run tests, and two run new tickets.',
    'Above, each one waits for a place that another one is keeping. Below, the finished changes are on branches, and the places are free.',
    `${T(20, 30, 'Each keeps its own and asks for a second', 'strong')}
${box(20, 46, 122, 60, 'ticket 1|finished', 'start')}
${box(154, 46, 122, 60, 'ticket 2|finished', 'start')}
${box(288, 46, 122, 60, 'ticket 3|finished', 'start')}
${box(422, 46, 122, 60, 'ticket 4|finished', 'start')}
${arrow('M81 142V112')}
${arrow('M215 142V112')}
${arrow('M349 142V112')}
${arrow('M483 142V112')}
${T(20, 162, '“Is one of these free?” All four ask, and none can give an answer.', 'small')}
${T(562, 72, 'room for four,', 'small')}
${T(562, 90, 'and all four taken', 'small')}
<path class="divide" d="M20 184H700"/>
${T(20, 214, 'Each saves its change and lets go', 'strong')}
${box(20, 230, 122, 60, 'clean|tests ticket 1')}
${box(154, 230, 122, 60, 'clean|tests ticket 2')}
${box(288, 230, 122, 60, 'ticket 5|at work')}
${box(422, 230, 122, 60, 'ticket 6|at work')}
${box(20, 318, 256, 40, 'tickets 1 to 4, on branches', 'pool')}
${arrow('M81 314V296')}
${arrow('M215 314V296')}
${T(288, 343, '3 and 4 are next in line', 'small')}
${T(562, 256, 'the same four,', 'small')}
${T(562, 274, 'and all at work', 'small')}`
  ),

  runtime_58: fig(
    720,
    392,
    'The runtime for coding agents. In the middle is the table of jobs, with what each one waits for. On the left, tickets come in, and developers answer questions and review changes. On the right is the room of 200 sandboxes, where agents work and tests run. Below are the branches, where a change is saved each time before a sandbox is given back, and main, which a change reaches only after its tests have passed on the main of that minute.',
    'Everything that has to last is teal. A sandbox is orange, because it’s scarce and because nothing in it may be the only copy.',
    `${box(20, 30, 150, 60, 'tickets|800 a day')}
${box(20, 160, 150, 60, 'developers|answer and review')}
${box(262, 88, 172, 78, 'jobs|what each waits for,|and until when', 'pool')}
${box(540, 30, 160, 60, 'agent at work|40 minutes', 'start')}
${box(540, 160, 160, 60, 'clean tests|10 minutes', 'start')}
${T(620, 128, 'one room for 200', 'small', 'middle')}
${box(262, 300, 172, 60, 'branches|every saved change', 'pool')}
${box(540, 300, 160, 60, 'main|what’s running', 'pool')}
${arrow('M174 66L256 104')}
${T(196, 62, '1', 'strong')}
${arrow('M438 110L534 68')}
${T(478, 74, '2', 'strong')}
${arrow('M548 94C516 140 512 250 440 316')}
${T(498, 270, '3', 'strong')}
${arrow('M256 140L176 176')}
${T(206, 180, '4', 'strong')}
${arrow('M438 146L534 184')}
${T(470, 184, '5', 'strong')}
${arrow('M620 224V294')}
${T(632, 264, '6', 'strong')}`
  ),
};
