import { T, box, arrow, fig } from './helpers.mjs';

export const part7Figures = {
  eval_trials: fig(
    720,
    310,
    'One eval task runs three trials through the agent. Trials 1 and 2 pass the world-state check while trial 3 fails. From the same three trials, pass@3 is 100% because at least one succeeded, while pass^3 is 0% because not all three succeeded.',
    'The same three trials give 100% for at least once and 0% for every time.',
    `${box(20, 44, 150, 72, 'Task|refund order 812')}
${arrow('M174 80H220')}
${box(226, 22, 164, 52, 'Trial 1: pass|ledger = -$40', 'pool')}
${box(226, 86, 164, 52, 'Trial 2: pass|ledger = -$40', 'pool')}
${box(226, 150, 164, 52, 'Trial 3: fail|no ledger row', 'start')}
${arrow('M394 48H452')}${arrow('M394 112H452')}${arrow('M394 176H452', 'thick')}
${box(458, 34, 242, 68, 'pass@3 = 100%|at least one trial passed', 'pool')}
${box(458, 124, 242, 68, 'pass^3 = 0%|all three had to pass', 'start')}
${box(20, 232, 680, 56, 'Grader checks the world, not the reply|Did the refund row change in the database?')}
${arrow('M308 206V228')}`
  ),

  confidence_band: fig(
    720,
    300,
    'Top track shows 100 tasks: the old prompt at 80% spans 72 to 88 and the new prompt at 84% spans 77 to 91, overlapping heavily. Bottom track shows 1,445 tasks each: old spans 78 to 82 and new spans 82 to 86, with the bands separated.',
    'At 100 tasks the intervals overlap by half their width; at 1,445 each, they part.',
    `${T(20, 28, '100 tasks each: wide bands overlap', 'strong')}
${T(20, 62, 'Old 80%', 'small')}${T(20, 102, 'New 84%', 'small')}
<line x1="110" y1="126" x2="690" y2="126" class="divide"/>
${T(110, 144, '70%', 'small', 'middle')}${T(303, 144, '80%', 'small', 'middle')}${T(497, 144, '90%', 'small', 'middle')}${T(690, 144, '100%', 'small', 'middle')}
<rect x="148" y="48" width="310" height="22" rx="6" class="box pool"/>
<circle cx="303" cy="59" r="5" style="fill:var(--ink)"/>
<rect x="245" y="88" width="271" height="22" rx="6" class="box start"/>
<circle cx="381" cy="99" r="5" style="fill:var(--orange)"/>
${T(540, 84, '72-88 vs 77-91: noise?', 'small')}
${T(20, 186, '1,445 tasks each: tight bands part', 'strong')}
${T(20, 220, 'Old 80%', 'small')}${T(20, 260, 'New 84%', 'small')}
<line x1="110" y1="280" x2="690" y2="280" class="divide"/>
<rect x="264" y="206" width="78" height="22" rx="6" class="box pool"/>
<circle cx="303" cy="217" r="5" style="fill:var(--ink)"/>
<rect x="342" y="246" width="78" height="22" rx="6" class="box pool"/>
<circle cx="381" cy="257" r="5" style="fill:var(--ink)"/>
${T(445, 240, '78-82 vs 82-86: real gain', 'strong')}`
  ),

  judge_kappa: fig(
    720,
    300,
    'Two 2x2 tables comparing a model judge against an expert on 100 answers where 90 are good and 10 are bad. Left: a judge that always says good gets 90% raw agreement but misses all 10 bad answers, giving kappa 0.00. Right: a calibrated yes-or-no judge catches 8 bad answers and agrees 94%, giving kappa 0.69.',
    'Raw agreement rewards a rubber stamp; Cohen’s kappa strips out agreement by chance.',
    `${T(180, 22, 'Always-good judge', 'strong', 'middle')}${T(180, 42, '90% agree, kappa 0.00', 'small', 'middle')}
${box(20, 60, 155, 76, 'True good: 90|Judge: good', 'pool')}
${box(185, 60, 155, 76, 'Missed bad: 10|Judge: good', 'start')}
${box(20, 146, 155, 76, 'False alarm: 0|Judge: bad')}
${box(185, 146, 155, 76, 'Caught bad: 0|Judge: bad', 'start')}
${T(180, 256, 'Never caught a bad answer', 'small', 'middle')}
${T(540, 22, 'Calibrated yes/no judge', 'strong', 'middle')}${T(540, 42, '94% agree, kappa 0.69', 'small', 'middle')}
${box(380, 60, 155, 76, 'True good: 86|Judge: good', 'pool')}
${box(545, 60, 155, 76, 'Missed bad: 2|Judge: good')}
${box(380, 146, 155, 76, 'False alarm: 4|Judge: bad')}
${box(545, 146, 155, 76, 'Caught bad: 8|Judge: bad', 'pool')}
${T(540, 256, 'Catches 8 of 10 bad answers', 'small', 'middle')}`
  ),

  outcome_path: fig(
    720,
    304,
    'Two routes from a failing test to a green build. Route A calls search, read, edit, test. Route B skips search and goes straight to read, edit, test. Both pass the outcome check and the guardrail check (no deleted tests, within budget).',
    'Grade whether the end state is right and the guardrails held, not the route taken.',
    `${box(20, 82, 124, 74, 'Task|fix failing test')}
${arrow('M148 104L194 64')}${arrow('M148 136L194 176')}
${box(200, 28, 256, 68, 'Expected path|search -> read -> edit -> test', 'pool')}
${box(200, 142, 256, 68, 'Shortcut path|read -> edit -> test', 'pool')}
${arrow('M460 62L506 96')}${arrow('M460 176L506 140')}
${box(512, 64, 188, 108, 'Outcome grader|All tests pass?|Guardrails held?', 'pool')}
${box(20, 232, 680, 54, 'Path rules only forbid harm|never delete tests, stay <= 10 steps', 'start')}`
  ),

  error_matrix: fig(
    720,
    310,
    'A failed trace flows through Retrieve (ok), Reason (first mistake: ignored retrieved page), and Reply (wrong answer caused downstream). Reading 100 failed traces fills a matrix counting where the first mistake happened: 60 in Reason, 25 in Retrieve, 15 in Tool.',
    'Count the first step that broke, not the last symptom that showed up.',
    `${T(20, 28, 'One failed trace: tag the first break', 'strong')}
${box(20, 46, 195, 58, '1. Retrieve: ok|found refund policy', 'pool')}
${arrow('M219 75H255')}
${box(261, 46, 205, 58, '2. Reason: FIRST BREAK|ignored exception line', 'start')}
${arrow('M470 75H506', 'thick')}
${box(512, 46, 188, 58, '3. Reply: symptom|promised wrong refund')}
${T(20, 144, '100 failed traces sorted by first break', 'strong')}
${box(20, 162, 210, 118, 'Reason|60 failures|fix prompt & grounding', 'start')}
${box(255, 162, 210, 118, 'Retrieve|25 failures|fix chunks & BM25', 'pool')}
${box(490, 162, 210, 118, 'Tool & Schema|15 failures|fix error messages', 'pool')}`
  ),

  prod_flywheel: fig(
    720,
    300,
    'A continuous loop from production to evals: Production runs generate quiet signals (re-asks, edits, abandonments). A stratified sample is read, personal details are removed, and failures are promoted into permanent eval tasks that guard the next release.',
    'Quiet signals find the failures users never click thumbs-down on.',
    `${box(20, 36, 180, 68, 'Production runs|10,000 a day')}
${arrow('M204 70H252')}
${box(258, 36, 200, 68, 'Quiet signals|800 re-asks vs 50 thumbs', 'start')}
${arrow('M462 70H510')}
${box(516, 36, 184, 68, 'Sample & read|100 traces a week')}
${arrow('M608 108V166')}
${box(480, 172, 220, 74, 'Promote & scrub PII|strip names, emails, keys', 'pool')}
${arrow('M476 209H422')}
${box(228, 172, 188, 74, 'Regression suite|permanent eval tasks', 'pool')}
${arrow('M224 209H170')}
${box(20, 172, 144, 74, 'Next release|gated in CI')}
${arrow('M92 168V110')}`
  ),

  ci_eval_gate: fig(
    720,
    290,
    'A three-stage release pipeline. Every pull request runs a fast recorded smoke suite and compares scores against the last release. Passing builds go to a shadow run on live traffic with side effects blocked, then to a real A/B rollout.',
    'Run fast against recorded replies on every change; test live traffic in shadow before users see it.',
    `${box(20, 48, 130, 68, 'Code or prompt|change')}
${arrow('M154 82H190')}
${box(196, 48, 168, 68, 'Quick CI suite|40 tasks, recorded', 'pool')}
${arrow('M368 82H404')}
${box(410, 48, 150, 68, 'Compare gate|vs last release', 'pool')}
${arrow('M564 82H600')}
${box(606, 48, 94, 68, 'Nightly|full suite')}
${arrow('M485 120V168')}
${box(250, 174, 240, 76, 'Shadow run|real traffic, side effects off', 'start')}
${arrow('M494 212H540')}
${box(546, 174, 154, 76, 'A/B rollout|5% -> 50% -> 100%', 'pool')}`
  ),
};
