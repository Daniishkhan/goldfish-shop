import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 41
export const figures = {
  where_it_waits: fig(
    720,
    392,
    'Two halves. On top, how it was: the queue on the left holds 482 of A\'s contracts, and the customers take turns in it. In the middle, 491 workers each hold a contract and wait for the token limit, first come, first served, with B\'s question last. On the right, 8 calls are running. Below, how it should be: the queue holds all of A\'s waiting contracts and B\'s question, B\'s is next, and only when there is room does a worker take a job, straight into a call.',
    'Both have the same fair queue. On top, the wait has moved out of it, to a place where there are no turns.',
    `${T(20, 28, 'Choose, then wait', 'strong')}
${box(20, 46, 150, 82, 'the queue|482 contracts|taking turns', 'pool')}
${box(226, 46, 236, 82, '491 workers|each holds a job and waits|and B is the last', 'start')}
${box(566, 46, 134, 82, 'the model|8 calls')}
${arrow('M174 87H220')}
${arrow('M466 87H560')}
${T(513, 76, 'the limit', 'small', 'middle')}
${T(226, 158, 'B waits here for 20 minutes, and the queue looks fine', 'small')}
<path class="divide" d="M20 186H700"/>
${T(20, 220, 'Wait, then choose', 'strong')}
${box(20, 238, 236, 82, 'the queue|A: 973 contracts|B: 1 question, and it’s next', 'pool')}
${box(566, 238, 134, 82, 'the model|8 calls')}
${arrow('M260 279H560')}
${T(410, 268, 'the limit', 'small', 'middle')}
${T(410, 306, 'room for one: who’s next?', 'small', 'middle')}
${T(20, 350, 'B waits here for 2 or 3 seconds at most, and every waiting job', 'small')}
${T(20, 370, 'can be counted', 'small')}`
  ),
};
