import { T, box, arrow, fig } from './helpers.mjs';

export const part2Figures = {
  stop_reasons: fig(
    720,
    316,
    'A request with a max_tokens limit goes to the model, which stops for one of four reasons: end_turn means finished naturally, tool_use means run a tool, max_tokens means cut off mid-reply, and refusal means stopped by policy.',
    'An HTTP 200 response can still be unfinished; always branch on the stop reason.',
    `${box(20, 118, 148, 80, 'Request|max_tokens: 400')}${arrow('M172 158H214')}${box(220, 118, 140, 80, 'Model|emits tokens')}
${arrow('M364 134C392 134 396 49 424 49')}${arrow('M364 148C392 148 396 121 424 121')}${arrow('M364 168C392 168 396 193 424 193', 'thick')}${arrow('M364 182C392 182 396 265 424 265', 'thick')}
${box(430, 20, 270, 58, 'end_turn|finished naturally -> ship it', 'pool')}
${box(430, 92, 270, 58, 'tool_use|wants a tool -> run and reply')}
${box(430, 164, 270, 58, 'max_tokens|cut off mid-reply -> do not ship', 'start')}
${box(430, 236, 270, 58, 'refusal|stopped by policy -> fallback', 'start')}`
  ),

  prompt_spec: fig(
    720,
    292,
    'A prompt specification has five parts—role, facts, rules with reasons, few-shot examples, and output shape—backed by a prompt version and eval tests that must pass before release.',
    'A prompt that does real work is a versioned specification, not a wish.',
    `${T(20, 28, 'Prompt specification (v2.4)', 'strong')}${T(700, 28, 'checked before release', 'small', 'end')}
${box(20, 44, 212, 68, '1. Role|support specialist')}${box(254, 44, 212, 68, '2. Facts|order status and policy')}${box(488, 44, 212, 68, '3. Rules + reasons|why refunds are refused')}
${box(20, 132, 330, 68, '4. Few-shot examples|borderline cases shown')}${box(370, 132, 330, 68, '5. Output shape|fields and stop rules')}
${arrow('M185 204V222')}${arrow('M535 204V222')}
${box(20, 226, 680, 52, 'Versioned prompt + tests|non-refundable ticket -> refused (passes in CI)', 'pool')}`
  ),

  repair_loop: fig(
    720,
    264,
    'The model answers under a JSON schema, the harness parses JSON and checks domain rules, and if either fails within the retry limit, it sends the exact error back for repair.',
    'Valid JSON is only the syntax check; domain rules catch the rest and feed a bounded repair loop.',
    `${box(20, 36, 136, 68, 'Ask model|with schema')}${arrow('M160 70H194')}${box(200, 36, 136, 68, 'Parse JSON|syntax + types')}${arrow('M340 70H374')}${box(380, 36, 144, 68, 'Domain check|end > start?')}${arrow('M528 70H564')}${box(570, 36, 130, 68, 'Accept|valid answer', 'pool')}
<path class="arrow thick" d="M268 108V160H360"/><path class="arrow thick" d="M452 108V160H360"/>
${box(196, 164, 328, 66, 'Send exact error back|retry while repairs < max_repairs', 'start')}
<path class="arrow thick" d="M192 197H88V110"/>
${T(88, 250, 'repairs exhausted -> fail explicitly', 'small')}`
  ),

  tool_cycle: fig(
    720,
    236,
    'Four steps of a tool call: the model asks for a tool by name and id, the harness checks the arguments, your code runs the function, and the tool result goes back under that same id.',
    'The model only asks; your harness checks, acts, and ties the result back to the call id.',
    `${box(20, 34, 150, 74, '1. Model asks|call_7: cancel(...)')}${arrow('M174 71H204')}${box(210, 34, 154, 74, '2. Harness checks|name + arguments')}${arrow('M368 71H398')}${box(404, 34, 146, 74, '3. Your code acts|runs the function', 'start')}${arrow('M554 71H584')}${box(590, 34, 110, 74, '4. Result|id: call_7', 'pool')}
<path class="arrow" d="M645 112V172H95V114"/>
${T(370, 198, 'append tool_result under id call_7, then ask the model again', 'small', 'middle')}`
  ),

  effort_route: fig(
    720,
    256,
    'An incoming job and remaining budget enter a router. Simple lookups take the low-effort fast path with sub-second response; hard reasoning jobs take the high-effort path that can wait 50 seconds.',
    'Save thinking tokens for hard problems; a lookup should not wait fifty seconds.',
    `${box(20, 90, 140, 76, 'Incoming job|query + budget')}${arrow('M164 128H204')}${box(210, 90, 150, 76, 'Router|hard? budget left?')}
${arrow('M364 112C398 112 404 66 442 66')}${arrow('M364 144C398 144 404 190 442 190', 'thick')}
${box(448, 28, 252, 74, 'Low effort / fast model|sub-second start, low cost', 'pool')}
${box(448, 152, 252, 74, 'High effort / reasoning|4,000 thinking tokens -> 50s', 'start')}`
  ),

  token_bill: fig(
    720,
    284,
    'Over fifty steps with 300 output tokens each and no cache, input tokens re-sent at every step make up $3.45 (96%) of the bill, while output is $0.15 (4%). Prompt caching cuts the stable prefix to a tenth.',
    'Even when output costs five times as much per token, re-sent input dominates a multi-step bill.',
    `${T(20, 28, '50 steps, no cache ($2/M input, $10/M output)', 'strong')}
${box(20, 44, 652, 64, 'Input sent 50 times: 1,725,000 tokens -> $3.45 (96% of bill)', 'start')}
${box(20, 122, 168, 56, 'Output: $0.15 (4%)')}
${T(20, 210, 'With a prompt cache on the unchanged prefix', 'strong')}
${box(20, 224, 480, 50, 'Cached prefix: read at 0.1x (or 0.025x)', 'pool')}${box(510, 224, 190, 50, 'New tokens: 1.0x', 'start')}`
  ),
};
