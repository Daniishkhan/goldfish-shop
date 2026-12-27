import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 60. The scores are the ones that the chapter's program prints
const scores = [35, 34, 37, 33, 35, 34, 36, 36, 32, 32, 38, 36, 34, 31, 33];
const x = right => 60 + (right - 31) * 56;
const seen = {};
const dots = scores
  .map((s, i) => {
    seen[s] = (seen[s] || 0) + 1;
    const y = 196 - (seen[s] - 1) * 34, won = s == 38;
    return `<circle cx="${x(s)}" cy="${y}" r="14" fill="none" stroke="var(--${won ? 'orange' : 'teal'})" stroke-width="${won ? 3 : 2}"/>
${T(x(s), y + 5, String(i + 1), 'small', 'middle')}`;
  })
  .join('\n');

export const figures = {
  best_of_60: fig(
    720,
    290,
    'Fifteen circles, one for each prompt, placed by how many of 40 questions it got right. They pile up around 34: one at 31, two at 32, two at 33, three at 34, two at 35, three at 36, one at 37. Prompt 11 is alone at 38, in orange. An arrow leads from it back to 34, which is what it scored when it was run again.',
    'Fifteen prompts that are equally good. The README shows the orange one, and the interviewer gets an ordinary run.',
    `${dots}
<path class="divide" d="M30 218H480"/>
${[31, 32, 33, 34, 35, 36, 37, 38].map(n => T(x(n), 240, String(n), 'small', 'middle')).join('\n')}
${T(30, 272, 'questions right, out of 40', 'small')}
${arrow('M448 174C436 60 300 50 236 100', 'thick')}
${T(330, 44, 'run again: 34', 'strong', 'middle')}
${T(480, 192, 'v11, in the README', 'strong')}
${T(480, 212, 'the best of 15', 'small')}`
  ),

  two_minutes_60: fig(
    720,
    250,
    'Four boxes from left to right. The line: 13 of 15 on questions kept back. The command: it prints the same 13, without a key. The failures: two of them, and why. What is missing: permissions, and what comes next. Under each box is the doubt that leads to the next one: says who, is that all of it, and did you know.',
    'Each thing that they open answers the doubt that the one before it left. A stranger can get to the end in about two minutes.',
    `${box(20, 60, 148, 76, 'the line|13 of 15,|kept back', 'start')}
${box(200, 60, 148, 76, 'the command|the same 13,|without a key', 'pool')}
${box(380, 60, 148, 76, 'the failures|two of them,|and why', 'pool')}
${box(560, 60, 140, 76, 'what’s missing|permissions,|and it’s next', 'pool')}
${arrow('M172 98H195')}
${arrow('M352 98H375')}
${arrow('M532 98H555')}
${T(184, 176, '“Says who?”', 'strong', 'middle')}
${T(364, 176, '“Which ones fail?”', 'strong', 'middle')}
${T(544, 176, '“Did you know?”', 'strong', 'middle')}
${T(20, 226, 'What they’re thinking, between one box and the next', 'small')}`
  ),
};
