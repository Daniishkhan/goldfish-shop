// Every drawing in the book, by its name. Each chapter has a file of its own, figures/ch39.mjs for
// chapter 39, that exports "figures". A new file is picked up by itself.
import fs from 'node:fs';
import path from 'node:path';

export { symbols, icon } from './figures/helpers.mjs';
export const figures = {};

for (const file of fs.readdirSync(path.join(import.meta.dirname, 'figures')).filter(f => /^ch\d\d\.mjs$/.test(f)).sort()) {
  for (const [name, svg] of Object.entries((await import(`./figures/${file}`)).figures)) {
    if (Object.hasOwn(figures, name)) throw Error(`figures/${file}: there's already a drawing called "${name}"`);
    figures[name] = svg;
  }
}
