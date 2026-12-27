// Drawings. Their colours come from the stylesheet, so they follow the light and dark themes.
// Orange is new, or costs you. Teal is saved.
export const symbols = `<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><marker id="tip" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="15" markerHeight="15" markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M0 1L9 5 0 9z" class="tip"/></marker></defs></svg>`;
// The book's mark: three events that are recorded, and one that's new
export const icon = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="22" fill="#14313b"/><g fill="#58b4bf"><rect x="20" y="20" width="60" height="12" rx="6"/><rect x="20" y="36" width="60" height="12" rx="6"/><rect x="20" y="52" width="60" height="12" rx="6"/></g><rect x="20" y="68" width="38" height="12" rx="6" fill="#ff9150"/></svg>`;
export const escXml = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
export const T = (x, y, s, c = '', a = '') => `<text x="${x}" y="${y}" class="${c}"${a ? ` text-anchor="${a}"` : ''}>${escXml(s)}</text>`;
export const box = (x, y, w, h, s, c = '') => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="10" class="box ${c}"/>${String(s).split('|').map((l, i, a) => T(x + w / 2, y + h / 2 + 6 + (i - (a.length - 1) / 2) * 20, l, i ? 'small' : 'strong', 'middle')).join('')}`;
export const arrow = (d, c = '') => `<path class="arrow ${c}" d="${d}" marker-end="url(#tip)"/>`;
export const fig = (w, h, alt, cap, body) => `<figure class="drawing"><div class="scroller"><svg viewBox="0 0 ${w} ${h}" role="img" aria-label="${escXml(alt)}" style="min-width:${Math.min(w, 520)}px">${body}</svg></div><figcaption>${cap}</figcaption></figure>`;
