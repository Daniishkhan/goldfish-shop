import { T, box, arrow, fig } from './helpers.mjs';

export const part5Figures = {
  determinism: fig(
    720,
    290,
    'Top row: a morning run checks the wall clock at 10:00, takes the stock-check branch and sends a refund. Bottom row: an afternoon replay checks the wall clock at 15:00, takes the email-only branch and collides with check_stock in the history.',
    'If the workflow reads the wall clock directly, afternoon replay asks for a different step than the history recorded.',
    `${T(20, 28, 'Morning run (10:00)', 'strong')}
${box(20, 44, 175, 62, 'Clock says 10:00|< 12, branch A', 'pool')}
${arrow('M198 75H246')}
${box(252, 44, 175, 62, 'check_stock|saved in history', 'pool')}
${arrow('M430 75H478')}
${box(484, 44, 175, 62, 'send_refund|saved in history', 'pool')}
${T(20, 154, 'Afternoon replay (15:00)', 'strong')}
${box(20, 170, 175, 62, 'Clock says 15:00|>= 12, branch B', 'start')}
${arrow('M198 201H246', 'thick')}
${box(252, 170, 175, 62, 'Code asks:|email_only', 'start')}
<path class="cross" d="M339 112V164"/><path class="cross" d="M327 126L351 150M351 126L327 150"/>
${box(462, 170, 238, 62, 'History has check_stock|Determinism mismatch', 'start')}
${arrow('M430 201H456', 'thick')}
${T(360, 268, 'Fix: record the first clock reading in the history and replay that value.', 'small', 'middle')}`
  ),

  idempotency: fig(
    720,
    316,
    'A caller times out in three different cases that look identical from outside: the request never arrived, the server crashed before charging, or the charge succeeded and the reply was lost. Sending the same idempotency key on retry lets the server return the saved receipt instead of charging twice.',
    'From the caller, a lost reply looks identical to a lost request. Only the server ledger can tell them apart.',
    `${T(20, 28, 'Caller', 'strong')}${T(236, 28, 'What really happened', 'strong')}${T(500, 28, 'Payment server', 'strong')}
${box(20, 62, 156, 114, 'Timeout!|Retry with key|pay_812', 'start')}
${arrow('M180 86C208 86 208 66 228 66')}
${arrow('M180 119H228')}
${arrow('M180 152C208 152 208 172 228 172', 'thick')}
${box(234, 42, 212, 48, '1. Request lost on wire')}
${box(234, 98, 212, 48, '2. Server crashed early')}
${box(234, 154, 212, 48, '3. Charged, reply lost', 'start')}
${arrow('M450 178H494', 'thick')}
${box(500, 42, 200, 160, 'Ledger|pay_812 -> rcpt_91|1 charge stored', 'pool')}
${box(140, 232, 440, 60, 'Retry sends pay_812 -> server returns saved rcpt_91', 'pool')}
${arrow('M600 206V262H586')}${T(360, 310, 'At-least-once delivery plus an idempotency key gives one effect.', 'small', 'middle')}`
  ),

  four_timeouts: fig(
    720,
    290,
    'A timeline across two attempts of an activity showing schedule-to-start in the queue, start-to-close on each attempt, heartbeats stopping mid-way through attempt 1 and triggering an early retry, and schedule-to-close spanning the whole run.',
    'Heartbeats catch a hung worker in seconds instead of waiting for start-to-close.',
    `${T(360, 24, 'schedule-to-close (whole run cap)', 'small', 'middle')}
<path class="arrow" d="M20 36H700"/>
${box(20, 68, 118, 66, 'Queued|waiting')}
${T(79, 156, 'schedule-to-start', 'small', 'middle')}
${arrow('M140 101H164')}
<rect x="170" y="54" width="224" height="128" rx="10" class="box start"/>
${T(282, 78, 'Attempt 1 (hangs at 1 min)', 'strong', 'middle')}
${T(192, 112, 'hb', 'code')}${T(228, 112, 'hb', 'code')}${T(264, 112, 'hb', 'code')}${T(336, 112, 'silent 30s', 'small', 'middle')}
<path class="divide" d="M292 94V136"/>
${T(282, 158, 'heartbeat timeout fires', 'small', 'middle')}
${arrow('M398 101H432', 'thick')}
<rect x="438" y="54" width="262" height="128" rx="10" class="box pool"/>
${T(569, 78, 'Attempt 2 (succeeds)', 'strong', 'middle')}
${T(462, 112, 'hb', 'code')}${T(504, 112, 'hb', 'code')}${T(546, 112, 'hb', 'code')}${T(588, 112, 'hb', 'code')}${T(646, 112, 'done', 'strong', 'middle')}
${T(569, 158, 'within start-to-close', 'small', 'middle')}
${T(360, 232, 'Without a heartbeat timeout, attempt 1 sits stuck until start-to-close expires.', 'small', 'middle')}`
  ),

  durable_timers: fig(
    720,
    290,
    'Top: 10,000 workflows sleeping in memory hold 10 GB of RAM and vanish on deploy. Bottom: 10,000 timer rows in storage take 2 MB, and a worker wakes only the rows whose due timestamp has passed.',
    'A durable timer is a row in a table, not a thread holding memory.',
    `${T(20, 28, 'In-process sleep', 'strong')}
${box(20, 44, 680, 58, '10,000 processes calling sleep(30 days) -> 10 GB RAM, lost on deploy', 'start')}
${T(20, 144, 'Durable timer table', 'strong')}
<rect x="20" y="160" width="330" height="106" rx="10" class="box pool"/>
${T(38, 186, 'Timers (2 MB on disk)', 'strong')}
${T(38, 214, 'job-41   due Thu 09:00   pending', 'code')}
${T(38, 240, 'job-88   due next month  pending', 'code')}
${arrow('M354 213H424')}
${T(389, 198, 'due', 'small', 'middle')}
${box(430, 160, 270, 106, 'Ticker wakes job-41|appends TimerFired|replays from history', 'pool')}`
  ),

  signals_queries: fig(
    720,
    280,
    'A running workflow sits in the centre with three external entry points: a signal writes an event into the history without waiting for a reply, a query reads current state without touching the history, and an update validates input, writes to the history and returns a result.',
    'Signals change state asynchronously, queries only read it, and updates change state and reply.',
    `${box(246, 52, 228, 174, 'Running workflow|currency: EUR|approved: False', 'pool')}
${box(20, 44, 152, 62, 'Signal|set_currency', 'start')}
${arrow('M176 75H240', 'thick')}
${T(208, 63, 'writes', 'small', 'middle')}
${box(20, 164, 152, 62, 'Update|approve()', 'start')}
${arrow('M176 186H240', 'thick')}${arrow('M240 206H176')}
${T(208, 176, 'validates', 'small', 'middle')}
${T(208, 226, 'replies', 'small', 'middle')}
${box(548, 108, 152, 62, 'Query|status()')}
${arrow('M544 128H480')}${arrow('M480 148H544')}
${T(512, 118, 'read', 'small', 'middle')}${T(512, 168, 'state', 'small', 'middle')}
${T(360, 260, 'Only signals and updates go into the event history. Queries never replay.', 'small', 'middle')}`
  ),

  saga_undo: fig(
    720,
    280,
    'Forward execution books a flight and registers cancel flight, then books a hotel and registers cancel hotel, then fails on book car. Execution unwinds backwards, cancelling the hotel first and the flight second.',
    'Record each undo before the step runs, then run those undos in reverse.',
    `${T(20, 28, 'Forward', 'strong')}
${box(20, 46, 186, 62, '1. Book flight|undo: cancel_flight', 'pool')}
${arrow('M210 77H254')}
${box(260, 46, 186, 62, '2. Book hotel|undo: cancel_hotel', 'pool')}
${arrow('M450 77H494')}
${box(500, 46, 190, 62, '3. Book car|sold out!', 'start')}
<path class="arrow thick" d="M595 112V198H452"/>
${T(535, 162, 'unwind', 'small', 'middle')}
${box(260, 168, 186, 62, 'Undo 2: cancel_hotel|done', 'pool')}
${arrow('M254 199H212', 'thick')}
${box(20, 168, 186, 62, 'Undo 1: cancel_flight|done', 'pool')}
${T(360, 264, 'An undo can fail too, so compensations must be safe to retry.', 'small', 'middle')}`
  ),

  version_patch: fig(
    720,
    294,
    'Two diagrams. Top: continue-as-new closes a long history before the 51,200-event limit and opens a fresh run with the summary state under the same id. Bottom: patching records a marker in new runs so old histories replay the old branch while new histories replay the new branch.',
    'Continue-as-new keeps histories short; worker versioning and patching keep old runs replaying.',
    `${T(20, 26, '1. Continue-as-new (before 51,200 events)', 'strong')}
${box(20, 40, 250, 58, 'Run #1: 10,000 events|closing with summary')}
${arrow('M274 69H316')}
${box(322, 40, 146, 58, 'Summary|cursor + state', 'pool')}
${arrow('M472 69H514')}
${box(520, 40, 180, 58, 'Run #2 (same id)|1 event so far', 'pool')}
${T(20, 148, '2. Patching in-flight histories', 'strong')}
${box(20, 164, 210, 66, 'Old history (no marker)|patched() is False', 'start')}
${box(255, 164, 210, 66, 'New run writes marker|patched() is True', 'pool')}
${arrow('M470 197H504')}
${box(510, 164, 190, 66, 'New history replays|patched() stays True', 'pool')}
${T(360, 268, 'Pin builds with Worker Versioning first; use patching for runs that outlive a deploy.', 'small', 'middle')}`
  ),

  hybrid_boundary: fig(
    720,
    300,
    'An outer Temporal workflow handles multi-day approvals, timers and billing with a handful of coarse events. Inside one activity, a fast agent loop or LangGraph graph runs dozens of model and tool calls over a few minutes and sends heartbeats.',
    'Put days and money in the workflow; put fast agent steps inside an activity.',
    `<rect x="20" y="28" width="680" height="248" rx="16" class="box pool"/>
${T(38, 56, 'Outer workflow (durable for days: signals, timers, billing)', 'strong')}
${box(44, 88, 136, 94, 'Fetch ticket|1 activity|~8 events')}
${arrow('M184 135H218')}
<rect x="224" y="76" width="276" height="148" rx="12" class="box start"/>
${T(362, 102, 'One activity (minutes)', 'strong', 'middle')}
${T(362, 130, 'Agent loop or LangGraph', 'small', 'middle')}
${T(362, 156, '20 model + tool calls', 'small', 'middle')}
${T(362, 182, 'heartbeats + retries inside', 'small', 'middle')}
${arrow('M504 135H538')}
${box(544, 88, 136, 94, 'Wait approval|durable timer|& refund')}
${T(360, 254, 'Too coarse loses work on crash; too fine hits the 51,200-event ceiling.', 'small', 'middle')}`
  ),
};
