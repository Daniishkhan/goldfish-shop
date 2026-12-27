import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 55
export const figures = {
  rounds_map_55: fig(
    720,
    300,
    'Ten asks on the left, and the rounds that they come up in on the right. Two asks have no story that is ready: evals, and a failure in production. Both of them come up with the hiring manager, so that round has 0 of 2. The other eight asks have a story each, and they are spread over the other four rounds, which have 8 of 8.',
    'Eight asks out of ten are ready. The two that aren’t belong to the same round.',
    `${T(20, 26, 'What the posting asks for', 'strong')}${T(300, 26, 'Where it comes up', 'strong')}${T(560, 26, 'Ready', 'strong')}
${box(20, 44, 220, 56, 'Evals|a story without a number', 'start')}
${box(20, 110, 220, 56, 'A failure in production|no story', 'start')}
${arrow('M244 72L294 96')}${arrow('M244 138L294 114')}
${box(300, 74, 220, 62, 'Hiring manager|an hour, and nothing to say', 'start')}
${box(560, 74, 140, 62, '0 of 2|this one ends it', 'start')}
<path class="divide" d="M20 186H700"/>
${box(20, 208, 220, 68, 'Eight other asks|a story for each', 'pool')}
${arrow('M244 242H294')}
${box(300, 208, 220, 68, 'Four other rounds|recruiter, coding, design, values', 'pool')}
${box(560, 208, 140, 68, '8 of 8|all ready', 'pool')}`
  ),
};
