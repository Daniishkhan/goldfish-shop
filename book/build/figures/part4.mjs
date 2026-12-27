import { T, box, arrow, fig } from './helpers.mjs';

export const part4Figures = {
  state_reducers: fig(
    720,
    300,
    'Initial state with one note feeds two parallel workers. Each worker returns only a partial update instead of mutating state in place. A field reducer combines both updates into a new state containing all three notes.',
    'Steps return updates, never mutated state, so the reducer joins parallel work without losing either half.',
    `${box(20, 108, 150, 76, 'State before|1 note', 'pool')}
${arrow('M174 134C204 134 206 76 238 76')}
${arrow('M174 158C204 158 206 216 238 216')}
${box(242, 38, 174, 76, 'Worker A|+ ["policy: 30d"]', 'start')}
${box(242, 178, 174, 76, 'Worker B|+ ["vip: yes"]', 'start')}
${arrow('M420 76C452 76 454 132 486 132')}
${arrow('M420 216C452 216 454 160 486 160')}
${box(490, 108, 210, 76, 'Reducer: append|State after: 3 notes', 'pool')}
${T(329, 24, 'parallel partial updates', 'small', 'middle')}
${T(595, 208, 'new value, old copy untouched', 'small', 'middle')}`
  ),

  graph_runner: fig(
    720,
    276,
    'A state graph flows from START to draft, then to review. From review, an approved draft goes to END, while a rejected draft loops back along a thick orange conditional edge to draft, bounded by a step limit.',
    'A graph keeps every turn in an explicit table of edges, with a limit to stop endless loops.',
    `${box(20, 92, 92, 62, 'START')}
${arrow('M116 123H166')}
${box(170, 92, 130, 62, 'draft|write reply')}
${arrow('M304 123H354')}
${box(358, 92, 140, 62, 'review|check rules')}
${arrow('M502 123H576')}
${T(539, 112, 'approved', 'small', 'middle')}
${box(580, 92, 120, 62, 'END|send reply', 'pool')}
<path class="arrow thick" d="M428 158v44q0 12-12 12H247q-12 0-12-12v-40" marker-end="url(#tip)"/>
${T(331, 242, 'rejected: loop back (stop at step limit)', 'small', 'middle')}`
  ),

  superstep_fan: fig(
    720,
    312,
    'State v1 enters three parallel branches: two finish in under half a second, while branch 3 takes 4.8 seconds. A vertical barrier holds until all three finish, then reducers merge their updates into State v2.',
    'Every ready branch reads the same snapshot and waits at the barrier before any write takes effect.',
    `${box(20, 118, 128, 72, 'State v1|frozen copy', 'pool')}
${arrow('M152 136C184 136 186 58 216 58')}
${arrow('M152 154H216')}
${arrow('M152 172C184 172 186 250 216 250')}
${box(220, 22, 180, 72, 'Branch 1|0.4s')}
${box(220, 118, 180, 72, 'Branch 2|0.5s')}
${box(220, 214, 180, 72, 'Branch 3 (slow)|4.8s', 'start')}
<path class="divide" d="M438 18V290"/>
${T(438, 306, 'barrier: wait for slowest', 'small', 'middle')}
${arrow('M404 58H474')}
${arrow('M404 154H474')}
${arrow('M404 250H474')}
${box(478, 118, 222, 72, 'Merge & commit|State v2 (next super-step)', 'pool')}`
  ),

  checkpoints: fig(
    720,
    292,
    'Steps 1 and 2 each save a checkpoint under thread_id. Step 3 crashes mid-flight. A new worker loads Checkpoint 2 from storage and reruns only Step 3.',
    'Each completed super-step writes a checkpoint so a crash only loses the step in flight.',
    `${T(20, 28, 'First worker', 'strong')}
${box(20, 44, 134, 62, 'Step 1|done')}
${arrow('M158 75H194')}
${box(198, 44, 134, 62, 'Step 2|done')}
${arrow('M336 75H372')}
${box(376, 44, 150, 62, 'Step 3|worker dies', 'start')}
<path class="cross" d="M510 52l14 14m0-14l-14 14"/>
${arrow('M87 110v40')}
${arrow('M265 110v40')}
${box(20, 154, 134, 58, 'Ckpt 1|saved', 'pool')}
${box(198, 154, 134, 58, 'Ckpt 2|saved', 'pool')}
${T(20, 250, 'New worker', 'strong')}
${arrow('M265 216v36h105')}
${box(376, 220, 194, 58, 'Loads Ckpt 2|runs Step 3 only', 'pool')}`
  ),

  human_interrupt: fig(
    720,
    308,
    'First run executes lines before interrupt, hits interrupt and saves state, then sleeps. On resume, the node restarts from line 1, gets the human answer at the interrupt point, and executes the side effect after it.',
    'Resume runs the node again from line 1, so side effects before the question run twice.',
    `${T(20, 28, 'Run 1 (Monday): pause at interrupt', 'strong')}
${box(20, 44, 180, 64, '1. Look up order|safe read')}
${arrow('M204 76H246')}
${box(250, 44, 184, 64, '2. interrupt("OK?")|save & sleep', 'start')}
${arrow('M438 76H486')}
${box(490, 44, 210, 64, 'Waiting in storage|worker is free', 'pool')}
${T(20, 156, 'Run 2 (Thursday): resume with True', 'strong')}
${box(20, 174, 180, 64, '1. Look up order|runs again')}
${arrow('M204 206H246')}
${box(250, 174, 184, 64, '2. interrupt("OK?")|returns True', 'pool')}
${arrow('M438 206H486')}
${box(490, 174, 210, 64, '3. Charge card|runs once', 'pool')}
${T(360, 276, 'Put side effects after the interrupt (or in their own node)', 'small', 'middle')}`
  ),

  history_fork: fig(
    720,
    296,
    'Checkpoints 1 through 45 form a linear chain. Steps 46 to 50 on the original branch failed and stay intact, faded on top. Forking from checkpoint 45 creates a new parent-linked branch 46 prime to 50 prime that succeeds.',
    'A fork creates a new child checkpoint pointing back to step 45 and leaves the old branch intact.',
    `${box(20, 44, 114, 62, 'Ckpt 1..44|saved', 'pool')}
${arrow('M138 75H176')}
${box(180, 44, 116, 62, 'Ckpt 45|parent', 'pool')}
${arrow('M300 75H354')}
<g class="gone">${box(358, 44, 146, 62, 'Ckpt 46..50|old wrong run')}</g>
${T(522, 80, 'kept for audit', 'small')}
<path class="arrow thick" d="M238 110v68q0 12 12 12h102" marker-end="url(#tip)"/>
${T(250, 152, 'fork (update_state)', 'small')}
${box(358, 158, 156, 64, "Ckpt 46'|new edit", 'start')}
${arrow('M518 190H556')}
${box(560, 158, 140, 64, "Ckpt 47'..50'|fixed run", 'pool')}
${T(360, 268, 'Subgraphs keep their own checkpoints linked beneath the parent step', 'small', 'middle')}`
  ),

  langgraph_map: fig(
    720,
    338,
    'Six primitives built in chapters 23 to 28 on the left map one-to-one to LangGraph 1.3.6 features on the right: reducers to Annotated add, graph runner to StateGraph, super-steps to Pregel and Send, checkpointer to SqliteSaver, interrupt to Command resume, and fork to update_state.',
    'Every piece you built maps directly to a primitive in LangGraph 1.3.6.',
    `${T(180, 26, 'Your small runner (Ch 23–28)', 'strong', 'middle')}
${T(540, 26, 'LangGraph 1.3.6', 'strong', 'middle')}
${[
  ['apply(state, update, reducers)', 'Annotated[T, add] / add_messages'],
  ['run_graph(nodes, edges)', 'StateGraph + add_conditional_edges'],
  ['super-step + fan_out', 'Pregel super-steps + Send'],
  ['checkpointer (SQLite)', 'SqliteSaver + thread_id'],
  ['interrupt() + resume(val)', 'interrupt() + Command(resume=...)'],
  ['fork(thread, ckpt, change)', 'get_state_history + update_state'],
]
  .map(([left, right], i) => {
    const y = 44 + i * 48;
    return `${box(20, y, 290, 38, left)}${arrow(`M316 ${y + 19}H404`)}${box(410, y, 290, 38, right, 'pool')}`;
  })
  .join('')}`
  ),
};
