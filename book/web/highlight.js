// Colours Python. The build uses it for the pages, and the page uses it while you type.
const escapeHtml = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const KEYWORDS = new Set('False None True and as assert async await break class continue def del elif else except finally for from global if import in is lambda match case nonlocal not or pass raise return try while with yield'.split(' '));
const TYPES = new Set('int float str bool bytes list dict set tuple object type'.split(' '));
// A query inside a string is still a query, so its own words and its comments get their colours too.
const SQL = /--[^\n]*|\b(?:SELECT|INSERT|INTO|VALUES|UPDATE|SET|DELETE|FROM|WHERE|AND|OR|NOT|NULL|IN|AS|ON|JOIN|ORDER|GROUP|BY|LIMIT|RETURNING|CREATE|TABLE|INDEX|PRIMARY|KEY|DEFAULT|INTEGER|TEXT|CASE|WHEN|THEN|ELSE|END|FOR|SKIP|LOCKED)\b/g;
const colourString = s => `<i class="s">${/\b(?:SELECT|INSERT|UPDATE|DELETE|CREATE|WHERE|CASE)\b/.test(s) ? escapeHtml(s).replace(SQL, w => `</i><i class="${w[0] == '-' ? 'c' : 't'}">${w}</i><i class="s">`) : escapeHtml(s)}</i>`;
function highlight(src) {
  const token = /(#[^\n]*)|([rRbBfFuUtT]{0,2}(?:"""[\s\S]*?(?:"""|(?![\s\S]))|'''[\s\S]*?(?:'''|(?![\s\S]))|"(?:\\.|[^"\\\n])*"?|'(?:\\.|[^'\\\n])*'?))|(^[ \t]*@[\w.]+)|(\b\d[\d_]*(?:\.\d+)?(?:[eE][+-]?\d+)?\b)|(\b[A-Za-z_]\w*)|([<>&])/gm;
  return src.replace(token, (all, comment, string, decorator, number, word) => {
    const mark = k => `<i class="${k}">${escapeHtml(all)}</i>`;
    if (comment) return mark('c');
    if (string) return colourString(all);
    if (decorator) return mark('a');
    if (number) return mark('n');
    if (word) return KEYWORDS.has(word) ? mark('k') : TYPES.has(word) || /^[A-Z]/.test(word) ? mark('t') : word;
    return escapeHtml(all);
  });
}
