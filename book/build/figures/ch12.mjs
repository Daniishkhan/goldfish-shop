import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 12
const wide = tokens => Math.round(tokens / 1000 * 9);
const steps = [[1, 0, 10], [2, 10, 1], [10, 18, 1], [20, 28, 1], [30, 38, 1], [40, 48, 1], [50, 58, 1]];
export const figures = {
  sent_again: fig(
    720,
    336,
    'One bar for each of seven steps, showing how many tokens the request has. Step 1 sends 10,000 tokens, all of them new. Step 2 sends 11,000, of which 1,000 are new. Step 10 sends 19,000, step 20 sends 29,000, step 30 sends 39,000, step 40 sends 49,000 and step 50 sends 59,000. In each of them only the last 1,000 are new.',
    'Orange is new. Teal was sent before, and without a cache you pay the full price for it every time.',
    steps.map(([step, old, fresh], i) => {
      const y = 20 + i * 44, x = 92, a = wide(old * 1000), b = wide(fresh * 1000);
      return `${T(20, y + 20, `Step ${step}`, 'strong')}${a ? `<rect x="${x}" y="${y}" width="${a}" height="28" class="box pool"/>` : ''}<rect x="${x + a}" y="${y}" width="${b}" height="28" class="box start"/>${T(x + a + b + 10, y + 20, `${old + fresh},000`, 'small')}`;
    }).join('\n')
  ),

  night: fig(
    720,
    306,
    'Two timelines. With ordinary calls, step 1 writes the history to the cache, and step 2 comes 10 seconds later, while the entry is still kept, so it reads the history. By batch, step 1 writes the history to the cache as well. The entry is gone after 5 minutes. Step 2 comes after 10 minutes, finds nothing, and writes the whole history again.',
    'A batch comes back after the entry has gone. So you pay to store the history, and never read it.',
    `${T(20, 28, 'Ordinary calls', 'strong')}
${box(20, 44, 100, 58, 'step 1|writes it')}
${box(134, 44, 100, 58, 'step 2|reads it', 'pool')}
${box(248, 44, 100, 58, 'step 3|reads it', 'pool')}
${T(364, 78, 'and so on, seconds apart', 'small')}
<path class="divide" d="M20 134H700"/>
${T(20, 168, 'By batch', 'strong')}
${box(20, 184, 100, 58, 'step 1|writes it')}
${box(126, 194, 90, 38, 'still kept', 'pool')}
<path class="divide" d="M222 213H298"/>
${T(260, 203, 'gone', 'small', 'middle')}
${box(306, 184, 170, 58, 'step 2|writes it all again', 'start')}
${arrow('M216 268V240')}
${T(20, 290, '0', 'small')}
${T(216, 290, '5 minutes', 'small', 'middle')}
${T(306, 290, '10 minutes', 'small')}`
  ),
};
