import { T, box, arrow, fig } from './helpers.mjs';

export const part3Figures = {
  agent_loop: fig(
    720,
    330,
    'A cycle of five steps: look, ask the model, act with a tool, record what happened, and decide whether to continue. An exit branch at the bottom lists seven stopping values: finished, out of steps, out of money, out of time, going in circles, cancelled, and broken.',
    'Every agent loop needs an explicit exit, and every exit is a value your code handles.',
    `${box(20, 44, 118, 66, 'Look|read state')}
${arrow('M142 77H172')}
${box(176, 44, 144, 66, 'Ask model|next step or answer', 'start')}
${arrow('M324 77H354')}
${box(358, 44, 130, 66, 'Act|run the tool')}
${arrow('M492 77H522')}
${box(526, 44, 174, 66, 'Record|add to history', 'pool')}
<path class="arrow" d="M613 114v44H79V116" marker-end="url(#tip)"/>
${T(346, 148, 'decide: keep going', 'small', 'middle')}
${arrow('M248 114v86', 'thick')}
${T(260, 186, 'stop', 'small')}
${box(20, 206, 680, 102, 'Endings as values|finished · out of steps · out of money · out of time|going in circles · cancelled · broken', 'pool')}`
  ),

  verifier_loop: fig(
    720,
    310,
    'A model proposes a change and sends it through four ordered checks from cheap to expensive: parse, types, locked tests, and dry run. If any check fails, only the first failure goes back to the model for another try. If all four pass, the change is accepted.',
    'Run the cheapest checks first, lock the tests against edits, and send back only the first failure.',
    `${box(20, 56, 132, 72, 'Attempt|model edits', 'start')}
${arrow('M156 92H186')}
<rect x="190" y="28" width="400" height="128" rx="14" class="box pool"/>
${T(208, 52, 'Ordered verifier (cheap to dear)', 'strong')}
${box(204, 72, 82, 64, 'Parse|syntax')}
${arrow('M288 104H302')}
${box(304, 72, 82, 64, 'Types|lint')}
${arrow('M388 104H402')}
${box(404, 72, 84, 64, 'Tests|locked')}
${arrow('M490 104H504')}
${box(506, 72, 72, 64, 'Dry run|diff')}
${arrow('M594 92H620')}
${box(624, 56, 76, 72, 'Done|passed', 'pool')}
<path class="arrow thick" d="M390 160v58H86v-84" marker-end="url(#tip)"/>
${T(238, 246, 'first failure only -> try again (up to the retry limit)', 'small', 'middle')}
${T(390, 278, 'missing 1 mistake in 5 over 3 tries: 91% right, 8% ship wrong with a green tick', 'small', 'middle')}`
  ),

  tool_errors: fig(
    720,
    300,
    'Two rows compare an opaque error with an error that teaches. On top, Error 400 leaves the model guessing with 30% recovery per try, or 51% after two retries. Below, a clear message stating the expected date format gives 80% recovery per try, or 96% after two retries.',
    'An error meant for a model says what failed, what format is valid, and what to try next.',
    `${T(20, 30, 'Opaque API error', 'strong')}
${box(20, 44, 168, 66, 'book_room|date="03/14/27"')}
${arrow('M192 77H226')}
${box(230, 44, 236, 66, 'Error 400|bad request', 'start')}
${arrow('M470 77H504')}
${box(508, 44, 192, 66, '51% after 2 retries|30% chance each try', 'start')}
${T(20, 164, 'Error that teaches', 'strong')}
${box(20, 178, 168, 66, 'book_room|date="03/14/27"')}
${arrow('M192 211H226')}
${box(230, 178, 236, 66, 'Bad date "03/14/27"|use YYYY-MM-DD (2027-03-14)', 'pool')}
${arrow('M470 211H504')}
${box(508, 178, 192, 66, '96% after 2 retries|80% chance each try', 'pool')}
${T(360, 280, 'keep tool outputs short too, and say plainly how much was cut', 'small', 'middle')}`
  ),

  tool_search: fig(
    720,
    316,
    'Top row shows 60 tool schemas sent on every one of 40 turns, costing 840,000 schema tokens and colliding on duplicate names. Bottom row uses find_tool to search a namespaced catalogue across four MCP servers and load only five schemas into context, using 70,000 tokens.',
    'Namespace tools per server and load only the few schemas the current job needs.',
    `${T(20, 28, 'All 60 schemas sent on all 40 turns', 'strong')}
${box(20, 42, 430, 64, '60 schemas x 350 tokens|two tools named "search" collide', 'start')}
${arrow('M454 74H496', 'thick')}
${box(500, 42, 200, 64, '840,000 tokens|model picks worse', 'start')}
${T(20, 162, 'Stateless MCP + find_tool (deferred loading)', 'strong')}
${box(20, 178, 152, 68, 'find_tool|query: "refund"', 'pool')}
${arrow('M176 212H208')}
${box(212, 178, 240, 68, '4 servers, namespaced|billing__search, docs__search', 'pool')}
${arrow('M456 212H488')}
${box(492, 178, 208, 68, 'Load 5 schemas|70,000 tokens over 40 turns', 'pool')}
${T(360, 288, 'stateless requests carry a time to live on each tool list', 'small', 'middle')}`
  ),

  compaction: fig(
    720,
    324,
    'On the left, a 150,000-token context mixes the goal with ten 15,000-token build logs, burying instructions in the middle. Arrows compact and offload it into a small context on the right holding the pinned goal, short file pointers, a summary of old steps, and the last three steps intact, while full logs live on disk.',
    'Offload big results to files, pin key facts, summarise older turns, and keep recent steps intact.',
    `${T(20, 28, 'Before: 150,000 tokens carried', 'strong')}
${box(20, 42, 246, 52, 'Goal and rules|buried at the top', 'pool')}
${box(20, 102, 246, 102, '10 x 15,000-token logs|4.5M tokens over 30 steps', 'start')}
${box(20, 212, 246, 52, 'Last 3 steps')}
${arrow('M272 153H356', 'thick')}
${T(314, 139, 'compact', 'small', 'middle')}
${T(362, 28, 'After: 60,000 tokens carried', 'strong')}
${box(362, 42, 338, 52, 'Pinned goal and open questions|never summarised', 'pool')}
${box(362, 102, 338, 52, '10 x 200-token notes|pointers to files on disk', 'pool')}
${box(362, 162, 338, 54, 'Summary + last 3 steps|older turns compressed', 'pool')}
${box(362, 232, 338, 58, 'Files on disk|full 150k logs kept outside the prompt', 'shelf')}`
  ),

  memory_tiers: fig(
    720,
    336,
    'Three columns compare memory tiers: working memory for this step, thread state for this job, and a tenant-isolated long-term store for next month. Notes carry who wrote them and when, because one stale note in twenty breaks 40 percent of jobs that read ten.',
    'Separate step, job, and cross-job memory, isolate by customer, and date every note.',
    `${box(20, 42, 204, 162, 'This step|messages in flight||cleared when the|call finishes')}
${arrow('M228 123H258')}
${box(262, 42, 204, 162, 'This job|job log and checkpoints||lives until the|job is done')}
${arrow('M470 123H500')}
${box(504, 42, 196, 162, 'Next month|customer store||author, updated_at,|and forget()', 'pool')}
${box(20, 228, 680, 86, 'Staleness check|1 in 20 notes out of date -> 40% of 10-note jobs start wrong|unless checked or expired by age', 'start')}`
  ),

  bm25_chunks: fig(
    720,
    310,
    'Top shows a fixed 200-word cut splitting a sentence right before "except for annual plans", which cuts 9.5 percent of 20-word sentences. Bottom shows structure-aware splitting at headings and sentences feeding an inverted index and BM25 scoring.',
    'Split documents along their natural joints before indexing, then score with rare words up and long pages down.',
    `${T(20, 28, 'Fixed 200-word split (9.5% of 20-word sentences cut)', 'strong')}
${box(20, 42, 326, 64, 'Chunk 1|"...within 30 days,"', 'start')}
<path class="cross" d="M356 36V112"/>
${box(366, 42, 334, 64, 'Chunk 2|"except for annual plans."', 'start')}
${T(20, 158, 'Structure-aware chunks + BM25', 'strong')}
${box(20, 174, 210, 70, 'Split at joints|headings and sentences', 'pool')}
${arrow('M234 209H268')}
${box(272, 174, 196, 70, 'Inverted index|word -> matching chunks', 'pool')}
${arrow('M472 209H506')}
${box(510, 174, 190, 70, 'BM25 score|IDF weight / length norm', 'pool')}
${T(360, 284, 'rare terms like E-4012 count most; long pages cannot win by word count alone', 'small', 'middle')}`
  ),

  hybrid_rrf: fig(
    720,
    320,
    'Two search lists sit on the left: BM25 for exact codes and vectors for meaning. Reciprocal rank fusion adds 1 over 60 plus rank, giving Policy A in third place on both lists 0.0317, beating Cancel guide in first place on one list at 0.0164. Top candidates then pass to a reranker.',
    'Two moderate rankings joined by 1 / (60 + rank) beat one strong ranking alone.',
    `${box(20, 34, 206, 94, 'BM25 (exact words)|1. Code E-4012|3. Policy A')}
${box(20, 152, 206, 94, 'Vectors (meaning)|1. Cancel guide|3. Policy A')}
${arrow('M230 81L294 128')}
${arrow('M230 199L294 154')}
${box(298, 92, 212, 98, 'RRF: 1 / (60 + rank)|Policy A: 2/63 = 0.0317|Cancel guide: 1/61 = 0.0164', 'pool')}
${arrow('M514 141H548')}
${box(552, 92, 148, 98, 'Reranker|scores top K|more closely', 'pool')}
${box(20, 266, 680, 40, 'Measure retrieval separately: Recall@k, Precision@k, MRR, and NDCG')}`
  ),

  permission_gate: fig(
    720,
    356,
    'Untrusted input enters on the left, where a 1 percent injection rate across 500 pages a day gives a 99.3 percent chance of a hit. Tool calls proposed by the model pass through a deterministic permission gate in ordinary code with three tiers: read-only allows, reversible checks workspace paths and logs, irreversible asks a human, and path escapes are refused. Every decision writes to an audit log.',
    'Put the permission gate and workspace check in ordinary code outside the model.',
    `${box(20, 60, 158, 96, 'Untrusted text|500 pages/day|99.3% hit chance', 'start')}
${arrow('M182 108H212', 'thick')}
${box(216, 60, 134, 96, 'Model asks|for a tool call')}
${arrow('M354 108H384')}
<rect x="388" y="20" width="312" height="228" rx="14" class="box"/>
${T(404, 44, 'Permission gate (ordinary code)', 'strong')}
${box(404, 58, 280, 52, 'Tier 1: read-only|allow', 'pool')}
${box(404, 118, 280, 54, 'Tier 2: reversible|safe path -> allow', 'pool')}
${box(404, 180, 280, 54, 'Tier 3: irreversible|ask human; ../ -> refuse', 'start')}
${arrow('M544 250v22')}
${box(20, 276, 680, 58, 'Audit log|every allow, ask, and refuse recorded with actor, tool, path, and reason', 'pool')}`
  ),
};
