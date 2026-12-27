import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 51
export const figures = {
  same_failure_51: fig(
    720,
    300,
    'Three versions of one account number go into the version that failed. The real one, 0048213, loses its zeros and becomes 48213. The account is not found, so the test fails, as the customer saw. The placeholder, <ACCOUNT>, goes through unchanged. The account is found, and the test passes. The stand-in, 0049934, becomes 49934. It is not found, and the test fails again.',
    'All three rows run the version that failed the customer. In the middle row, taking out the number took out the failure as well.',
    `${T(20, 26, 'The test asks about', 'strong')}${T(262, 26, 'The tool looks for', 'strong')}${T(486, 26, 'So the old version', 'strong')}
${box(20, 44, 196, 62, '0048213|the customer’s own', '')}${arrow('M220 75H256')}${box(262, 44, 180, 62, '48213|the zeros are gone', '')}${arrow('M446 75H480')}${box(486, 44, 214, 62, 'fails|as it did that day', 'pool')}
${box(20, 126, 196, 62, '<ACCOUNT>|a placeholder', 'start')}${arrow('M220 157H256')}${box(262, 126, 180, 62, '<ACCOUNT>|nothing to lose', 'start')}${arrow('M446 157H480')}${box(486, 126, 214, 62, 'passes|and proves nothing', 'start')}
${box(20, 208, 196, 62, '0049934|a number of that shape', 'pool')}${arrow('M220 239H256')}${box(262, 208, 180, 62, '49934|the zeros are gone', 'pool')}${arrow('M446 239H480')}${box(486, 208, 214, 62, 'fails|so it’s a test', 'pool')}`
  ),

  flywheel_51: fig(
    720,
    330,
    'A loop. 10,000 conversations a week. 80 that were flagged and 40 picked at random go to be read. About 40 failures become tests, without the customer’s details. Each test has to fail on the old version. The fix has to pass it, and every release after that. The release goes back to the 10,000 conversations. A test that never failed leaves the loop and goes to an engineer.',
    'One week of the loop. The step that’s easiest to leave out is the orange one, and nothing breaks when you do.',
    `${box(20, 24, 190, 72, '10,000 conversations|a week')}${arrow('M214 60H258')}
${box(264, 24, 190, 72, 'Read 120|80 flagged, 40 at random')}${arrow('M458 60H502')}
${box(508, 24, 192, 72, 'About 40 tests|no customer in them')}${arrow('M604 100V144')}
${box(508, 150, 192, 72, 'Does it fail?|on the version that failed', 'start')}${arrow('M504 186H460')}
${box(264, 150, 190, 72, 'Fix it|and now it passes', 'pool')}${arrow('M260 186H216')}
${box(20, 150, 190, 72, 'Release|if every test passes', 'pool')}${arrow('M115 146V102')}
${arrow('M604 226V256')}${box(508, 262, 192, 56, 'It never failed|an engineer looks', '')}`
  ),
};
