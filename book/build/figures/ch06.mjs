import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 6
const lane = (y, name) => T(20, y + 22, name, 'strong');
export const figures = {
  job_life: fig(
    720,
    250,
    'The three states of a job on an event loop. Running has room for one job. When that job says await, it goes to waiting, where there is room for as many as you like. When what it waited for has arrived, it goes to ready. When its turn comes, it goes back to running.',
    'Only one job runs, and only the job itself can end its turn.',
    `${box(20, 84, 150, 66, 'running|one at a time', 'start')}
${box(300, 84, 160, 66, 'waiting|as many as you like', 'pool')}
${box(560, 84, 140, 66, 'ready|in line for a turn')}
${arrow('M174 117H294')}
${T(234, 106, 'await', 'code', 'middle')}
${arrow('M464 117H554')}
${T(509, 106, 'it’s here', 'small', 'middle')}
${arrow('M630 154C630 226 95 226 95 156')}
${T(362, 232, 'its turn', 'small', 'middle')}
${arrow('M70 80C62 36 128 36 120 78')}
${T(134, 42, 'time.sleep: still running, and still in the way', 'small')}`
  ),

  frozen_loop: fig(
    720,
    398,
    'Two timelines of the same second. In the upper one, question A pauses with await asyncio.sleep(1), and meanwhile questions B and C and the health check are answered. In the lower one, question A pauses with time.sleep(1). The loop is stuck in A for the whole second, so the answers to B and C lie there unread and the health check gets no reply.',
    'A waits for a second either way. The difference is who waits with it.',
    `${T(20, 28, 'await asyncio.sleep(1)', 'code')}
${lane(44, 'A')}${box(130, 44, 440, 34, 'pauses')}
${lane(84, 'B, C')}${box(170, 84, 110, 34, 'B is read', 'pool')}${box(330, 84, 110, 34, 'C is read', 'pool')}
${lane(124, 'Health')}${box(450, 124, 110, 34, 'answered', 'pool')}
<path class="divide" d="M20 184H700"/>
${T(20, 218, 'time.sleep(1)', 'code')}
${lane(234, 'A')}${box(130, 234, 440, 34, 'keeps the loop for the whole second', 'start')}
${lane(274, 'B, C')}${box(170, 274, 520, 34, 'their answers are here, and unread')}
${lane(314, 'Health')}${box(450, 314, 240, 34, 'no reply')}
${T(130, 384, '0s', 'small')}${T(570, 384, '1s', 'small', 'middle')}
<path class="divide" d="M570 40V362"/>`
  ),
};
