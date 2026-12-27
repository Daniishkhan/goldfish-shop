import { symbols, icon } from './figures/helpers.mjs';
import { pilotFigures } from './figures/pilot.mjs';
import { part1Figures } from './figures/part1.mjs';
import { part2Figures } from './figures/part2.mjs';
import { part3Figures } from './figures/part3.mjs';
import { part4Figures } from './figures/part4.mjs';
import { part5Figures } from './figures/part5.mjs';
import { part6Figures } from './figures/part6.mjs';
import { part7Figures } from './figures/part7.mjs';
import { part8Figures } from './figures/part8.mjs';
import { part9Figures } from './figures/part9.mjs';

function mergeFigures(...groups) {
  const merged = {};
  for (const group of groups) {
    for (const [name, svg] of Object.entries(group)) {
      if (Object.hasOwn(merged, name)) {
        throw new Error(`Duplicate figure name: "${name}"`);
      }
      merged[name] = svg;
    }
  }
  return merged;
}

const figures = mergeFigures(
  pilotFigures,
  part1Figures,
  part2Figures,
  part3Figures,
  part4Figures,
  part5Figures,
  part6Figures,
  part7Figures,
  part8Figures,
  part9Figures,
);

export { symbols, icon, figures };
