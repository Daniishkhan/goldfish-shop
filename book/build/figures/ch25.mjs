import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 25
const bar = (y, w, name) => `<rect x="172" y="${y}" width="${w}" height="38" rx="8" class="box pool"/>${T(184, y + 25, name, 'strong')}${w < 268 ? `${T(172 + w + 10, y + 25, 'waits', 'small')}` : ''}`;
export const figures = {
  superstep: fig(
    720,
    300,
    'One super-step, from left to right. The state is copied for three branches: Acme, Cobalt and Delta. They start together and take different times. Delta is the longest. Acme and Cobalt have finished and wait. A line marks the moment when all three are in. Only then are their updates merged, in the order Acme, Cobalt, Delta, into a new state.',
    'Out go copies, and back come updates. Nothing is merged until the last branch is in.',
    `${box(16, 112, 100, 62, 'state|before')}
${arrow('M120 130C146 122 138 69 166 69')}
${arrow('M120 143H166')}
${arrow('M120 156C146 164 138 217 166 217')}
${bar(50, 150, 'Acme')}
${bar(124, 100, 'Cobalt')}
${bar(198, 268, 'Delta, the slowest')}
<path class="divide" d="M454 34V252"/>
${T(454, 24, 'all three are in', 'small', 'middle')}
${box(480, 112, 96, 62, 'merge|in order', 'start')}
${arrow('M580 143H602')}
${box(608, 112, 96, 62, 'state|after')}
${T(306, 284, 'side by side: one super-step', 'small', 'middle')}`
  ),
  uneven: fig(
    720,
    300,
    'Two branches of different lengths, over three rounds. In round 1, accounts and courts run. In round 2, read_case runs after courts, and write already runs for the first time, because accounts is done. In round 3, write runs a second time, after read_case. The first report was written without the case.',
    'The short branch reaches write one round early, so the first report goes out without the lawsuit.',
    `${T(98, 28, 'Round 1', 'small', 'middle')}
${T(292, 28, 'Round 2', 'small', 'middle')}
${T(520, 28, 'Round 3', 'small', 'middle')}
<path class="divide" d="M190 40V286"/>
<path class="divide" d="M406 40V286"/>
${box(28, 62, 140, 62, 'accounts|done')}
${box(28, 196, 140, 62, 'courts|finds a lawsuit')}
${box(216, 62, 168, 62, 'write|without the lawsuit', 'start')}
${box(216, 196, 168, 62, 'read_case|reads it')}
${box(436, 196, 168, 62, 'write|again, with it', 'start')}
${arrow('M172 93H210')}
${arrow('M172 227H210')}
${arrow('M388 227H430')}`
  ),
};
