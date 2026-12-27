import { T, box, arrow, fig } from './helpers.mjs';

export const part6Figures = {
  sql_leases: fig(
    720,
    366,
    'A timeline with three rows: worker A, the job in the table, and worker B. At 0 seconds, A claims the job and gets token 1. A freezes, and at 30 seconds its lease runs out. B claims the job straight away and gets token 2. At 40 seconds, A wakes up and tries to save with token 1. The table has token 2, so it refuses.',
    'The row remembers the newest token. A comes back with an old one, and is refused.',
    `${T(20, 71, 'Worker A', 'strong')}
${T(20, 185, 'Job 812', 'strong')}
${T(20, 299, 'Worker B', 'strong')}
${box(112, 36, 126, 60, 'claims|gets token 1')}
<path class="divide" d="M246 66H556"/>
${T(401, 56, 'frozen', 'small', 'middle')}
${box(564, 36, 136, 60, 'wakes up|shows token 1', 'start')}
${box(112, 150, 270, 60, 'token 1|A has it, until 30s', 'pool')}
${box(420, 150, 280, 60, 'token 2|B has it', 'pool')}
${box(420, 264, 126, 60, 'claims|gets token 2')}
${arrow('M175 100V144')}
${arrow('M483 260V216')}
${arrow('M632 100V144', 'thick')}
${T(644, 127, 'refused', 'strong')}
${T(112, 354, '0s', 'small')}
${T(420, 354, '30s', 'small')}
${T(564, 354, '40s', 'small')}`
  ),

  job_states: fig(
    720,
    322,
    'The states of a job. Queued goes to running when a worker claims it. Running goes to done when the answer is saved, to review when the check fails, and to dead after the third try or when the file will never open. Review goes to done when a person decides. Running goes back to queued when a worker hands the file back. When a lease runs out, the file stays in running, and the next worker claims it.',
    'Only done is an end. In every other box the file is waiting: for a worker, for the model, for a person or for an engineer.',
    `${box(20, 130, 132, 62, 'queued|waiting')}
${box(286, 130, 140, 62, 'running|lent to a worker', 'start')}
${box(566, 24, 134, 62, 'done|answer saved', 'pool')}
${box(566, 130, 134, 62, 'review|for a person', 'pool')}
${box(566, 236, 134, 62, 'dead|for an engineer', 'pool')}
${arrow('M156 150H280')}
${T(218, 141, 'claim', 'small', 'middle')}
${arrow('M300 196C290 246 100 246 88 198')}
${T(194, 256, 'handed back', 'small', 'middle')}
${arrow('M330 126C322 68 392 68 384 124')}
${T(357, 56, 'the lease runs out,', 'small', 'middle')}
${T(357, 74, 'and the next worker claims it', 'small', 'middle')}
${arrow('M430 148L560 66')}
${arrow('M430 161H560')}
${T(495, 152, 'check failed', 'small', 'middle')}
${arrow('M430 174L560 256')}
${T(452, 240, 'third try, or it', 'small', 'middle')}
${T(452, 257, 'will never open', 'small', 'middle')}
${arrow('M633 126V92')}
${T(624, 113, 'a person decides', 'small', 'end')}`
  ),

  helper_contexts: fig(
    720,
    330,
    'On the left, one agent reads 20 reports of 10,000 tokens each inside a single growing context, paying 2.1 million tokens and mixing up facts. On the right, an orchestrator hands each report to a helper with a fresh 10,000-token context and gets back only a 500-token summary, costing 210,000 tokens.',
    'Each helper reads one report in a clean context and sends only a short summary back.',
    `${T(20, 26, 'One context for everything (2.1M tokens)', 'strong')}
${box(20, 42, 136, 62, 'Report 1|10k tokens', 'start')}
${box(164, 42, 156, 62, 'Reports 1 + 2|20k tokens', 'start')}
${box(328, 42, 176, 62, 'Reports 1 .. 10|100k tokens', 'start')}
${box(512, 42, 188, 62, 'Reports 1 .. 20|200k · muddled', 'start')}
<path class="divide" d="M20 128H700"/>
${T(20, 154, 'Orchestrator + fresh helper contexts (210k tokens)', 'strong')}
${box(20, 206, 170, 74, 'Orchestrator|collects 20 summaries', 'pool')}
${arrow('M194 222L284 186')}
${arrow('M194 244H284')}
${arrow('M194 266L284 298')}
${box(290, 158, 188, 46, 'Helper 1: fresh 10k', 'pool')}
${box(290, 218, 188, 46, 'Helper 2: fresh 10k', 'pool')}
${box(290, 278, 188, 46, 'Helper 20: fresh 10k', 'pool')}
${arrow('M482 181H556')}
${arrow('M482 241H556')}
${arrow('M482 301H556')}
${box(562, 158, 138, 46, '500-tok brief')}
${box(562, 218, 138, 46, '500-tok brief')}
${box(562, 278, 138, 46, '500-tok brief')}`
  ),

  fair_buckets: fig(
    720,
    310,
    'Customer A has 1,000 queued jobs and Customer B has 1 queued job. A fair round-robin scheduler alternates A1, B1, A2, A3 instead of draining all 1,000 of A first. Each outgoing call must draw from both a requests-per-minute token bucket and a tokens-per-minute token bucket before reaching the model provider.',
    'Fair queuing stops one noisy tenant starving the rest, and dual token buckets protect provider limits.',
    `${box(20, 42, 194, 80, 'Customer A queue|1,000 jobs waiting', 'start')}
${box(20, 156, 194, 80, 'Customer B queue|1 job waiting', 'pool')}
${arrow('M218 82L280 120')}
${arrow('M218 196L280 158')}
${box(286, 86, 158, 108, 'Fair scheduler|A1, B1, A2, A3 ...|B goes second', 'pool')}
${arrow('M448 140H506')}
${box(512, 42, 188, 82, 'Request bucket|RPM cap + retry-after')}
${box(512, 154, 188, 82, 'Token bucket|TPM cap + back-pressure')}
${T(360, 278, 'Over limit? Reject early with 429 instead of letting queues grow unbounded.', 'small', 'middle')}`
  ),

  stream_resume: fig(
    720,
    300,
    'A durable run writes numbered events 10, 11, 12, 13 and 14 to an event buffer. The viewer drops at event 11 inside a tunnel, while events 12, 13 (an approval prompt) and 14 still land in the buffer. When the viewer reconnects, it sends Last-Event-ID 11 and receives events 12, 13 and 14 with zero duplicates or gaps.',
    'Numbered events stay in a buffer so a reconnecting client picks up from Last-Event-ID without gaps.',
    `${T(20, 26, 'Durable event buffer (server)', 'strong')}
${box(20, 42, 120, 64, 'Event 10|tool start', 'pool')}
${box(154, 42, 120, 64, 'Event 11|token chunk', 'pool')}
${box(288, 42, 120, 64, 'Event 12|tool 60%', 'pool')}
${box(422, 42, 132, 64, 'Event 13|needs approval', 'start')}
${box(568, 42, 132, 64, 'Event 14|waiting', 'pool')}
<path class="divide" d="M20 132H700"/>
${T(20, 158, 'Viewer stream (browser)', 'strong')}
${box(20, 174, 180, 68, 'Connected|saw events 10, 11', 'pool')}
${box(226, 174, 178, 68, 'Tunnel drop|offline for 12..14', 'start')}
${box(430, 174, 270, 68, 'Reconnect: Last-Event-ID = 11|receives 12, 13, 14 in order', 'pool')}
${arrow('M348 110V168')}
${arrow('M488 110V168')}
${arrow('M634 110V168')}
${T(360, 276, 'Approvals and progress survive disconnects because the run writes them before streaming.', 'small', 'middle')}`
  ),

  cost_trace: fig(
    720,
    330,
    'On the left, one trace shows a parent run span holding an LLM call span, a tool span, a three-day pause gap, and a resume span. On the right, Agent A costs 10 cents a run at 50% success (20 cents per finished job), while Agent B costs 15 cents a run at 90% success (17 cents per finished job).',
    'Traces follow a job across multi-day waits, and cost per success prices in the failures.',
    `${T(20, 26, 'One trace across a three-day wait', 'strong')}
${box(20, 42, 340, 42, 'Trace 904: refund job (parent span)', 'pool')}
${box(40, 96, 140, 42, 'Span: model call')}
${box(40, 148, 140, 42, 'Span: check order')}
${box(40, 200, 320, 50, 'Waiting 3 days|asleep, $0 worker cost', 'shelf')}
${box(40, 260, 190, 42, 'Span: resume + refund', 'pool')}
<path class="divide" d="M386 24V306"/>
${T(408, 26, 'Cost per finished job', 'strong')}
${box(408, 48, 292, 108, 'Agent A: 10c / run · 50% pass|20c per success', 'start')}
${box(408, 182, 292, 108, 'Agent B: 15c / run · 90% pass|17c per success', 'pool')}`
  ),

  model_gateway: fig(
    720,
    320,
    'Requests enter the model gateway, which checks each provider circuit breaker and attaches a model-specific prompt profile. If the primary provider stalls beyond the hedge threshold, a hedged request fires to the backup provider, while mid-conversation switches warn that the prompt cache starts cold.',
    'A gateway pairs each model with its own prompt profile and wraps both behind circuit breakers and hedging.',
    `${box(20, 108, 136, 86, 'Agent harness|one API shape')}
${arrow('M160 151H214')}
${box(220, 62, 210, 178, 'Model gateway|routes + circuit breakers|paired prompt profiles', 'pool')}
${arrow('M434 112L512 86')}
${arrow('M434 190L512 216', 'thick')}
${box(518, 44, 182, 82, 'Primary provider|Model A + prompt A|cached prefix', 'pool')}
${box(518, 174, 182, 82, 'Backup provider|Model B + prompt B|cold cache · hedge', 'start')}
${T(360, 286, 'Circuit open after repeated errors -> traffic shifts without waiting for timeouts.', 'small', 'middle')}`
  ),

  canary_rollout: fig(
    720,
    320,
    'A release bundle combining code, prompt, model, tools and settings is hashed by customer id. Five percent of customers go to canary v2 while 95 percent stay on stable v1, sleeping v1 runs finish on v1, and each tenant stays isolated by id and region.',
    'Pin every piece into one release bundle and hash by customer so each user sees a steady version.',
    `${box(20, 42, 216, 108, 'Release bundle v2|code + prompt + model|+ tools + settings', 'start')}
${arrow('M240 96H294')}
${box(300, 42, 166, 108, 'Hash(customer_id)|5% canary -> v2|95% stable -> v1', 'pool')}
${arrow('M470 76L534 68', 'thick')}
${arrow('M470 116L534 128')}
${box(540, 36, 160, 56, 'Canary v2 (5%)|watch error rate', 'start')}
${box(540, 104, 160, 56, 'Stable v1 (95%)|sleeping runs pinned', 'pool')}
<path class="divide" d="M20 184H700"/>
${box(20, 204, 330, 82, 'Rollback in seconds|flip traffic back to v1 bundle')}
${box(370, 204, 330, 82, 'Tenant & region guard|row-level filter · data stays local', 'pool')}`
  ),
};
