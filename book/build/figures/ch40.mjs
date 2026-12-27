import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 40
const seven = [['Alder', 14], ['Corvo', 17], ['Elstree', 12], ['Garrow', 19], ['Ironbridge', 15], ['Kestrel', 11], ['Norland', 16]];

export const figures = {
  helper_run: fig(
    720,
    312,
    'Two conversations side by side. On the left, the agent’s own: a question, then a report of 500 tokens, then room for the next one. On the right, a helper’s: the brief, a credit file of 10,000 tokens, and the report. An arrow carries the brief from left to right, and another carries the report from right to left. The credit file has no arrow. It stays on the right, and is thrown away.',
    'Two things cross the gap: a brief and a report. The file never does.',
    `${T(20, 28, 'The agent’s conversation', 'strong')}
${T(430, 28, 'A helper’s conversation', 'strong')}
${box(20, 44, 240, 58, 'the question|who depends on whom?')}
${box(20, 220, 240, 58, 'a report|500 tokens', 'pool')}
${box(430, 44, 270, 58, 'the brief|all that it knows')}
${box(430, 114, 270, 94, 'the credit file|10,000 tokens', 'start')}
${box(430, 220, 270, 58, 'a report|500 tokens', 'pool')}
${arrow('M266 73H424')}
${T(345, 62, 'a brief', 'small', 'middle')}
${arrow('M424 249H266')}
${T(345, 238, 'a report', 'small', 'middle')}
${T(140, 156, 'the next helper’s report', 'small', 'middle')}
${T(140, 174, 'goes under this one', 'small', 'middle')}
${T(565, 302, 'thrown away when the helper is done', 'small', 'middle')}`
  ),

  seven_lines: fig(
    720,
    300,
    `Seven borrowers in a row, each with the share of its sales that goes to Halden Motors: ${seven.map(([n, s]) => `${n} ${s}%`).join(', ')}. Below them, two boxes. On the left is what the committee reads: no customer above 20%. On the right is what the seven files say together: 210 of 500 million dollars, or 42% of the loans.`,
    'Every helper saw one box of the top row. The number on the right was in none of them.',
    `${T(20, 26, 'Sales to Halden Motors, as each helper saw them', 'strong')}
${seven.map(([name, share], i) => box(20 + i * 98, 42, 92, 60, `${share}%|${name}`)).join('\n')}
${arrow('M170 108V188')}
${T(182, 142, 'each is under 20%,', 'small')}
${T(182, 160, 'so it’s left out', 'small')}
${arrow('M550 108V188')}
${T(562, 142, 'every line is kept,', 'small')}
${T(562, 160, 'and code adds up', 'small')}
${box(20, 194, 320, 66, 'no customer above 20%|what the committee reads', 'start')}
${box(400, 194, 300, 66, '$210M of $500M|42% behind one name', 'pool')}`
  ),
};
