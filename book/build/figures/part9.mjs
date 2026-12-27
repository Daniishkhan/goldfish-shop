import { T, box, arrow, fig } from './helpers.mjs';

export const part9Figures = {
  interview_rounds: fig(
    720,
    240,
    'Five interview gates in a row, each passing 80% of the time: Screen, Coding, AI build, Design, and Behavioural. At the end, the combined chance of clearing all five is 33%.',
    'Five rounds at 80% each leave 33% at the end, so one rejection says little.',
    `${T(20, 28, 'Each round at 80% independently', 'strong')}
${box(20, 56, 104, 68, '1. Screen|80%', 'pool')}${arrow('M124 90H148')}
${box(152, 56, 104, 68, '2. Coding|80%', 'pool')}${arrow('M256 90H280')}
${box(284, 56, 104, 68, '3. AI build|80%', 'pool')}${arrow('M388 90H412')}
${box(416, 56, 104, 68, '4. Design|80%', 'pool')}${arrow('M520 90H544')}
${box(548, 56, 152, 68, '5. Past work|80%', 'pool')}
<path class="arrow thick" d="M360 134V162"/>
${box(170, 166, 380, 56, 'Offer rate: 0.8⁵ = 33%|a noisy funnel, not a verdict', 'start')}`,
  ),
  design_method: fig(
    720,
    280,
    'Five ordered steps for a system design round: 1. Needs and capacity sum, 2. Primitives, 3. Failures, 4. Evals, 5. Cost.',
    'Start with needs and a quick capacity sum so every box you draw next fits the load.',
    `${box(20, 26, 120, 96, '1. Needs|scale & sum', 'start')}${arrow('M140 74H162')}
${box(166, 26, 120, 96, '2. Primitives|loop & state', 'pool')}${arrow('M286 74H308')}
${box(312, 26, 120, 96, '3. Failures|crash & retry', 'start')}${arrow('M432 74H454')}
${box(458, 26, 114, 96, '4. Evals|gate & trace', 'pool')}${arrow('M572 74H594')}
${box(598, 26, 102, 96, '5. Cost|cache & cap', 'pool')}
${box(20, 154, 680, 96, 'The minute-two check|10,000 jobs × 40 steps × 6s ÷ 86,400s = 28 calls in flight (139 at 5× peak)|Skip this sum and half your boxes are wrong by minute twenty.')}`,
  ),
  two_designs: fig(
    720,
    310,
    'Two whiteboard architectures stacked: top is a support agent passing through a confidence gate and human approval before an idempotent refund; bottom is multilingual document Q&A filtering by tenant ACL inside the search index before hybrid ranking and generation.',
    'Put the confidence gate before side effects, and put tenant permissions inside search before the model sees a word.',
    `${T(20, 26, 'Design A: support agent (5,000 questions/day -> 60% auto, 2% wrong = 60/day)', 'strong')}
${box(20, 42, 128, 64, 'Ticket|refund ask')}${arrow('M148 74H180')}
${box(184, 42, 152, 64, 'Confidence gate|escalate if low', 'start')}${arrow('M336 74H368')}
${box(372, 42, 148, 64, 'Approval|if over limit', 'pool')}${arrow('M520 74H552')}
${box(556, 42, 144, 64, 'Refund API|idempotency key', 'pool')}
<path class="divide" d="M20 138H700"/>
${T(20, 168, 'Design B: document Q&A (10M contracts, Arabic & English)', 'strong')}
${box(20, 186, 134, 64, 'Query +|tenant_id')}${arrow('M154 218H186')}
${box(190, 186, 164, 64, 'ACL pre-filter|inside search', 'start')}${arrow('M354 218H386')}
${box(390, 186, 144, 64, 'BM25 + vector|& reranker', 'pool')}${arrow('M534 218H566')}
${box(570, 186, 130, 64, 'Cited answer|in user lang', 'pool')}
${T(360, 286, 'Never filter permissions in the prompt; filter before retrieval scores a chunk', 'small', 'middle')}`,
  ),
  three_designs: fig(
    720,
    336,
    'Three system architectures stacked: a week-long research agent asleep 99.5% of the time using durable timers and fresh helpers; a coding-agent runtime wrapping a bounded verifier loop and sandbox inside a durable workflow; and a workflow engine built on four SQL tables: runs, events, leases and timers.',
    'Long runs sleep in storage, coding agents pair durable outer orchestration with an isolated sandbox, and an engine reduces to four tables.',
    `${T(20, 24, '1. Week-long research agent (asleep 99.5% of 168 hours)', 'strong')}
${box(20, 36, 164, 58, 'Timer & signals|in storage', 'pool')}${arrow('M184 65H214')}${box(218, 36, 224, 58, 'Subagent helpers|fresh context each', 'pool')}${arrow('M442 65H472')}${box(476, 36, 224, 58, 'Human gate|wake on reply', 'start')}
${T(20, 128, '2. Coding-agent runtime (tiny-shop)', 'strong')}
${box(20, 140, 210, 58, 'Durable outer run|SSE stream + resume', 'pool')}${arrow('M230 169H260')}${box(264, 140, 210, 58, 'Bounded inner loop|edit -> check -> retry', 'pool')}${arrow('M474 169H504')}${box(508, 140, 192, 58, 'Sandbox|per-run workspace', 'start')}
${T(20, 232, '3. Workflow engine for agents', 'strong')}
${box(20, 244, 152, 60, 'runs|status & cursor', 'pool')}${box(196, 244, 156, 60, 'events|(run_id, seq)', 'pool')}${box(376, 244, 152, 60, 'leases|worker + epoch', 'start')}${box(552, 244, 148, 60, 'timers|due_at index', 'pool')}`,
  ),
  coding_rounds: fig(
    720,
    270,
    'Two coding interview tracks. Top track: 40-minute blank file with Plan for 5 minutes, Small case for 20 minutes, and Break it for 15 minutes. Bottom track: 2-hour AI-assisted build with Scope, Steer and check every diff, and Demo and defend.',
    'Keep the 40-minute blank-file habit of testing edge cases, and add active checking when an assistant writes the code.',
    `${T(20, 26, '40 minutes, blank file (no AI)', 'strong')}
${box(20, 42, 190, 62, '1. State the plan|5 min: invariants', 'pool')}${arrow('M210 73H246')}
${box(250, 42, 200, 62, '2. Working slice|20 min: small cases', 'pool')}${arrow('M450 73H486')}
${box(490, 42, 210, 62, '3. Break it yourself|15 min: concurrency', 'start')}
<path class="divide" d="M20 136H700"/>
${T(20, 166, '2 hours, AI assistant allowed', 'strong')}
${box(20, 184, 190, 62, '1. Tight scope|5 min: test first', 'pool')}${arrow('M210 215H246')}
${box(250, 184, 200, 62, '2. Steer & inspect|75 min: check diffs', 'start')}${arrow('M450 215H486')}
${box(490, 184, 210, 62, '3. Demo & defend|40 min: failure modes', 'pool')}`,
  ),
  evidence_pack: fig(
    720,
    260,
    'Four pieces of evidence that back up a senior AI engineer application: a timeboxed take-home with evals, a 30-minute repo map and PR review, six two-minute stories including customer and mentoring examples, and a CV led by real numbers.',
    'Replace adjectives with traces, numbers, PR reviews and six concrete stories.',
    `${box(20, 34, 326, 86, 'Timeboxed take-home|working slice + eval + next steps', 'pool')}
${box(374, 34, 326, 86, 'Repo map & PR review|find side effects & silent errors', 'start')}
${box(20, 144, 326, 86, 'Six 2-minute stories|failure, customer pushback, mentoring', 'pool')}
${box(374, 144, 326, 86, 'Numbers-first CV|cost per success, crash recovery', 'pool')}`,
  ),
};
