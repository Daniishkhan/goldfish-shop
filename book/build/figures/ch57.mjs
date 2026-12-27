import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 57
export const figures = {
  support_57: fig(
    720,
    250,
    'The support assistant in version one. A message goes to a step called settle, which finds out who is asking, which parcel it is about and what kind of question it is. It gets facts from the company’s own systems. If this kind of question is open, the model puts the facts into words and the reply goes out. If it is closed, a person gets the message together with the same facts.',
    'Version one. The orange box is ordinary code, and it does its work before the model reads a word.',
    `${box(16, 36, 126, 64, 'message|from a customer')}
${box(182, 36, 156, 64, 'settle|who, what, may it?', 'start')}
${box(398, 36, 136, 64, 'model|finds the words')}
${box(576, 36, 128, 64, 'reply|with the facts', 'pool')}
${box(182, 172, 156, 64, 'own systems|parcels, rules, rates', 'pool')}
${box(398, 172, 136, 64, 'a person|with the same facts', 'pool')}
${arrow('M146 68H176')}
${arrow('M342 68H392')}
${arrow('M538 68H570')}
${arrow('M260 168V106')}
${T(272, 142, 'facts', 'small')}
${arrow('M340 104L394 168', 'thick')}
${T(384, 142, 'this kind is closed', 'small')}`
  ),

  docs_57: fig(
    720,
    306,
    'The document assistant in version one. Above a line is loading: the library’s documents are cut up and go into an index, where each passage carries a copy of who may open it. Below the line is asking: a question goes to the search, which only looks at what this person may open, then to a step called settle, which asks the library which revision is in force and whether this person may open it now, then to the model, which has to quote, and then to a check on the quote.',
    'Version one. The search goes by a copy, so that it’s quick. Settle asks the library itself, about eight documents and not ten million.',
    `${T(16, 26, 'Loading', 'strong')}
${box(152, 14, 126, 64, 'index|with who may open', 'pool')}
${box(300, 14, 140, 64, 'the library|10 million documents')}
${arrow('M296 46H284')}
<path class="divide" d="M16 118H704"/>
${T(16, 150, 'Asking', 'strong')}
${box(16, 172, 112, 64, 'question|and who asks')}
${box(152, 172, 126, 64, 'search|only what’s theirs')}
${box(300, 172, 140, 64, 'settle|in force? still theirs?', 'start')}
${box(462, 172, 110, 64, 'model|has to quote')}
${box(594, 172, 110, 64, 'check|is it in there?', 'pool')}
${arrow('M131 204H147')}
${arrow('M281 204H295')}
${arrow('M443 204H457')}
${arrow('M575 204H589')}
${arrow('M215 82V166')}
${arrow('M370 82V166', 'thick')}
${arrow('M370 240V272H458')}
${T(466, 277, 'or: “ask Track Standards”', 'small')}`
  ),

  order_57: fig(
    720,
    262,
    'Two rows, for a contractor who asks about document T-114. In the first row the permission comes first: revision 7 is taken out, the newest one left is revision 6, and the answer is 180, from a withdrawn document. In the second row the register comes first: revision 7 is in force, this person may not open it, and the answer is to ask Track Standards.',
    'The same two rules in two orders. In the first row, “newest” has quietly become “newest that you can see”.',
    `${T(16, 26, 'Permission first', 'strong')}
${box(16, 40, 200, 66, 'may they open it?|rev 6 yes, rev 7 no')}
${box(262, 40, 200, 66, 'which is the newest?|rev 6, of what’s left', 'start')}
${box(508, 40, 196, 66, '“180 Nm”|withdrawn in March', 'start')}
${arrow('M220 73H256')}
${arrow('M466 73H502', 'thick')}
<path class="divide" d="M16 128H704"/>
${T(16, 160, 'Revision first', 'strong')}
${box(16, 174, 200, 66, 'which is in force?|rev 7, for everyone', 'pool')}
${box(262, 174, 200, 66, 'may they open it?|rev 7 no')}
${box(508, 174, 196, 66, '“ask Track Standards”|and no old text', 'pool')}
${arrow('M220 207H256')}
${arrow('M466 207H502')}`
  ),
};
