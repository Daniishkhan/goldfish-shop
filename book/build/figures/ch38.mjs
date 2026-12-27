import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 38
export const figures = {
  two_records: fig(
    720,
    340,
    'Claim 118 over time, in two records. On the top line, the event history: work_out is ready for claim 118, on Tuesday the manager says yes to claim 118, and on Wednesday the bank is told to pay claim 118. On the bottom line, the saved notes: at 50 minutes the second try saves 1,850 dollars as step 100. Half a minute later the first try, which was never stopped, saves 8,140 dollars as step 100. The manager was shown 1,850. The bank reads 8,140.',
    'The history never says an amount. It only says which claim, and what’s behind that name has changed.',
    `${T(20, 28, 'The event history', 'strong')}
${box(20, 42, 150, 62, 'ready|claim 118', 'pool')}
${box(200, 42, 150, 62, 'approved|claim 118', 'pool')}
${box(540, 42, 160, 62, 'paid|claim 118', 'pool')}
${arrow('M176 73H194')}
${arrow('M356 73H534')}
${T(300, 128, 'Tuesday', 'small', 'middle')}
${T(652, 128, 'Wednesday', 'small', 'middle')}
<path class="divide" d="M20 148H700"/>
${T(20, 330, 'The saved notes: step 100', 'strong')}
${box(20, 238, 150, 62, '$1,850|second try')}
${box(370, 238, 150, 62, '$8,140|first try, late', 'start')}
${arrow('M176 269H364')}
${T(270, 292, 'replaced', 'small', 'middle')}
${arrow('M160 232L236 110')}
${arrow('M510 232L586 110')}
${T(214, 200, 'the manager sees', 'small')}
${T(562, 200, 'the bank gets', 'small')}`
  ),

  who_keeps: fig(
    720,
    322,
    'Two boxes, one above the other. The outer one is the engine, with four events in its history: work_out gave 1,850 dollars at step 40, approve gave yes, wait until Monday, and pay gave sent. Below work_out is the agent, inside one activity, with its 40 saved steps in a table. After a crash in the agent it goes on from the last saved step. After a crash in the workflow it is replayed from the history.',
    'The engine writes down what was decided. The table holds the work, and only the agent reads it.',
    `${T(20, 28, 'The engine: days, people and money', 'strong')}
${box(20, 44, 160, 62, 'work_out|$1,850')}
${box(200, 44, 150, 62, 'approve|$1,850: yes')}
${box(370, 44, 150, 62, 'a timer|until Monday')}
${box(540, 44, 160, 62, 'pay|$1,850', 'start')}
${arrow('M100 112V166')}
${T(116, 144, 'one activity, a few minutes', 'small')}
<path class="divide" d="M340 140H700"/>
${T(20, 192, 'The agent: 40 steps, each one saved', 'strong')}
${box(20, 208, 110, 58, 'step 1|saved', 'pool')}
${box(142, 208, 110, 58, 'step 2|saved', 'pool')}
${T(280, 242, '…', 'strong', 'middle')}
${box(308, 208, 110, 58, 'step 39|saved', 'pool')}
${box(430, 208, 130, 58, 'step 40|a crash here', 'start')}
${T(20, 298, 'The next try starts at step 40, and not at step 1.', 'small')}`
  ),
};
