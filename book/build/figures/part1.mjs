import { T, box, arrow, fig } from './helpers.mjs';

export const part1Figures = {
  sampling: fig(
    720,
    270,
    'The next-token loop: the context goes into the model, which produces raw scores called logits for every token in the vocabulary. Dividing by temperature and running softmax turns those scores into probabilities. Sampling picks one token, appends it to the context, and repeats.',
    'Every new token is sampled from probabilities and appended to the context for the next step.',
    `${T(20, 28, 'Context so far', 'strong')}${T(225, 28, 'Scores (logits)', 'strong')}${T(415, 28, 'Probabilities', 'strong')}${T(595, 28, 'Picked', 'strong')}
${box(20, 46, 165, 136, 'Prompt + reply|"The refund|goes to your"', 'pool')}
${arrow('M190 114H219')}
<rect x="225" y="46" width="150" height="136" rx="10" class="box"/>
${T(241, 80, 'card', 'code')}${T(359, 80, '4.2', 'small', 'end')}<path class="divide" d="M241 94H359"/>
${T(241, 120, 'bank', 'code')}${T(359, 120, '2.8', 'small', 'end')}<path class="divide" d="M241 134H359"/>
${T(241, 160, 'dog', 'code')}${T(359, 160, '-1.1', 'small', 'end')}
${arrow('M380 114H409')}${T(394, 102, '÷ T', 'small', 'middle')}
<rect x="415" y="46" width="145" height="136" rx="10" class="box"/>
${T(431, 80, 'card', 'code')}${T(544, 80, '0.799', 'small', 'end')}<path class="divide" d="M431 94H544"/>
${T(431, 120, 'bank', 'code')}${T(544, 120, '0.197', 'small', 'end')}<path class="divide" d="M431 134H544"/>
${T(431, 160, 'dog', 'code')}${T(544, 160, '0.004', 'small', 'end')}
${arrow('M565 114H590')}${T(577, 102, 'pick', 'small', 'middle')}
${box(595, 74, 105, 80, '"card"|new token', 'start')}
<path class="arrow thick" d="M648 158v50q0 12-12 12H114q-12 0-12-12v-18" marker-end="url(#tip)"/>
${T(375, 248, 'appended to context, then the whole thing runs again', 'small', 'middle')}`
  ),

  embeddings: fig(
    720,
    290,
    'Left: a vector plot from an origin pointing towards "Refund policy", nearly parallel to the query "get my money back" with cosine similarity 0.96, while "Opening hours" points almost sideways with cosine similarity 0.12. Right: nearest-neighbour search ranks "Refund policy" first even though it shares no words with the query.',
    'Cosine similarity measures the angle between vectors, not shared words.',
    `<rect x="20" y="20" width="320" height="250" rx="12" class="box"/>
<path class="divide" d="M58 46V236H316"/>
${arrow('M58 236L252 68')}${T(202, 58, '"Refund policy"', 'small', 'middle')}
<path class="arrow thick" d="M58 236L282 104" marker-end="url(#tip)"/>${T(238, 158, '"get my money back"', 'strong', 'middle')}
${arrow('M58 236L294 212')}${T(250, 200, '"Opening hours"', 'small', 'middle')}
${T(152, 194, 'cos = 0.96', 'small', 'middle')}
${box(370, 28, 330, 62, 'Query: "get my money back"|embedded to coordinates', 'start')}
${arrow('M535 94V116')}
${box(370, 122, 330, 68, '1. "Refund policy"|cosine 0.96 — nearest match', 'pool')}
${box(370, 204, 330, 66, '2. "Opening hours"|cosine 0.12 — unrelated')}`
  ),

  attention: fig(
    720,
    290,
    'Left: a 4 by 4 causal attention grid for "The server crashed it". Each row only attends to itself and earlier columns; future columns above the diagonal are masked out. Right: the KV cache stores keys and values for tokens 1 to 3 in teal so a newly decoded token only computes one new query vector against the cache.',
    'A causal mask hides future tokens, and the KV cache saves earlier keys and values so decode steps stay fast.',
    `${T(20, 26, 'Causal mask (4 tokens)', 'strong')}${T(370, 26, 'Prefill vs decode', 'strong')}
${['The', 'server', 'crash', 'it'].map((w, j) => T(116 + j * 48, 50, w, 'code', 'middle')).join('')}
${['The', 'server', 'crash', 'it'].map((w, i) => {
  const y = 62 + i * 48;
  return `${T(86, y + 28, w, 'code', 'end')}${[0, 1, 2, 3].map(j => {
    const x = 94 + j * 48;
    if (j > i) return `<rect x="${x}" y="${y}" width="44" height="44" rx="6" class="divide" fill="none"/>${T(x + 22, y + 27, '—', 'small', 'middle')}`;
    const cls = i === 3 ? 'box start' : 'box pool';
    const label = i === 3 && j === 1 ? '0.81' : i === 3 && j === 2 ? '0.06' : 'ok';
    return `<rect x="${x}" y="${y}" width="44" height="44" rx="6" class="${cls}"/>${T(x + 22, y + 27, label, 'small', 'middle')}`;
  }).join('')}`;
}).join('')}
${box(370, 62, 330, 74, 'KV cache (tokens 1 to 3)|keys and values saved in memory', 'pool')}
${box(370, 178, 330, 74, 'New token: "it"|1 query reads cached keys & values', 'start')}
${arrow('M535 174V142')}${T(548, 162, 'attends to cache', 'small')}`
  ),

  validate: fig(
    720,
    270,
    'An untrusted model dictionary with quantity -2 and deliver_on "soon" enters the validation gate at the door. Every field is checked together: bad inputs are rejected with all errors listed so the caller can repair or stop; valid inputs become a trusted frozen Order object for internal code.',
    'Parse untrusted data once at the door, then trust the typed record inside.',
    `${box(20, 86, 224, 88, 'Untrusted dict|qty: -2, deliver_on: "soon"', 'start')}
${arrow('M248 130H282')}
${box(288, 86, 160, 88, 'Validate at door|check all fields')}
<path class="arrow thick" d="M448 112C470 112 474 68 498 68" marker-end="url(#tip)"/>
<path class="arrow" d="M448 148C470 148 474 192 498 192" marker-end="url(#tip)"/>
${box(504, 24, 196, 86, 'Refused (2 errors)|qty >= 1, valid date', 'start')}
${box(504, 150, 196, 86, 'Trusted Order|used safely inside', 'pool')}
${T(360, 258, 'internal functions accept Order, never raw dicts', 'small', 'middle')}`
  ),

  coroutines: fig(
    720,
    270,
    'Two timelines for three concurrent requests. Above, calling blocking time.sleep in request 1 freezes the event loop so requests 2 and 3 stall behind it. Below, await yields control back to the event loop so requests 2 and 3 make progress while request 1 waits.',
    'Blocking sleep freezes the whole event loop; await hands the loop to the next waiting coroutine.',
    `${T(20, 26, 'Blocking call on the event loop', 'strong')}
${box(20, 42, 138, 60, 'Req 1|starts')}
${arrow('M162 72H176')}
${box(182, 42, 196, 60, 'time.sleep(1)|event loop frozen', 'start')}
${arrow('M382 72H396')}
${box(402, 42, 142, 60, 'Req 2|stalled', 'start')}
${arrow('M548 72H562')}
${box(568, 42, 132, 60, 'Req 3..200|stalled', 'start')}
${T(20, 138, 'Coroutine yields at await', 'strong')}
${box(20, 154, 138, 60, 'Req 1|await sleep', 'pool')}
${arrow('M162 184H176')}
${box(182, 154, 156, 60, 'Req 2 runs|while 1 waits', 'pool')}
${arrow('M342 184H356')}
${box(362, 154, 156, 60, 'Req 3 runs|while 1 & 2 wait', 'pool')}
${arrow('M522 184H536')}
${box(542, 154, 158, 60, 'Req 1 resumes|timer ready', 'pool')}
${T(360, 250, 'one event loop interleaves waiting work without threads', 'small', 'middle')}`
  ),
};
