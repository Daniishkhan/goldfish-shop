import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 1
export const figures = {
  four_pieces: fig(
    720,
    330,
    'Boxes inside each other. The outer one is the runtime, which keeps every job’s record. Inside it is the harness, which runs one job. Inside that are the model, which picks the next step, and the tools, which act. The model asks for a tool, and gets back the result. Outside all of them are the shop’s books, which the tools change, and the eval, which reads the books and not the model’s words.',
    'Only the harness touches the model. The eval stands outside, and reads what really happened.',
    `<rect x="16" y="16" width="456" height="298" rx="12" class="box"/>
${T(36, 45, 'Runtime', 'strong')}
${T(36, 66, 'keeps a record of every job', 'small')}
<rect x="36" y="84" width="416" height="210" rx="12" class="box"/>
${T(56, 113, 'Harness', 'strong')}
${T(56, 134, 'runs one job: shows, acts, checks, stops', 'small')}
${box(56, 176, 138, 76, 'Model|picks the next step', 'start')}
${box(302, 176, 130, 76, 'Tools|orders, payments')}
${arrow('M198 198H296')}
${T(247, 189, 'asks', 'small', 'middle')}
${arrow('M298 232H200')}
${T(247, 254, 'result', 'small', 'middle')}
${box(540, 176, 160, 76, 'The books|what was really paid', 'pool')}
${arrow('M436 214H534')}
${box(540, 40, 160, 76, 'Eval|was the job right?')}
${arrow('M620 172V122')}
${T(610, 152, 'reads', 'small', 'end')}`
  ),

  job_moves: fig(
    720,
    322,
    'The four states of a job. Queued goes to running when a worker claims it. Running goes to waiting when the worker asks a person, to done when it finishes, and back to queued when the worker crashes. Waiting goes back to queued when the person answers. Nothing leads out of done.',
    'Four states and five moves. Anything else that happens to a job is refused.',
    `${box(20, 100, 150, 66, 'queued|any free worker')}
${box(310, 100, 150, 66, 'running|the worker that has it', 'start')}
${box(310, 236, 150, 66, 'waiting|the person asked', 'pool')}
${box(560, 100, 140, 66, 'done|no owner', 'pool')}
${arrow('M174 133H304')}
${T(239, 124, 'claim', 'small', 'middle')}
${arrow('M464 133H554')}
${T(509, 124, 'finish', 'small', 'middle')}
${arrow('M385 170V230')}
${T(396, 206, 'ask', 'small')}
${arrow('M306 269C180 269 95 250 95 172')}
${T(190, 284, 'answer', 'small', 'middle')}
${arrow('M385 96C370 30 110 30 95 94')}
${T(240, 36, 'crash', 'small', 'middle')}`
  ),
};
