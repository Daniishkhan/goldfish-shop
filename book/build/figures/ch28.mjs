import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 28
export const figures = {
  two_threads: fig(
    720,
    262,
    'Two rows of checkpoints. In the top row, July: ID 46 after step 45, then ID 47 after step 46, then on to ID 51 after step 50. In the bottom row, the fork: ID 52, which is step 45 with prompt v2, then ID 53 after step 46, then on to ID 57 after step 50. Each checkpoint has an arrow to its parent, on its left. ID 52 has an arrow up to ID 46, so 46 is the parent of both 47 and 52.',
    'Each arrow points at a parent. Checkpoint 46 is the parent of two others, and that’s all a fork is.',
    `${T(20, 28, 'What happened in July', 'strong')}
${box(20, 44, 140, 62, 'ID 46|after step 45', 'pool')}
${box(222, 44, 140, 62, 'ID 47|after step 46', 'pool')}
${box(560, 44, 140, 62, 'ID 51|after step 50', 'pool')}
${arrow('M218 75H166')}
${arrow('M420 75H368')}
${T(460, 80, '48 to 50', 'small', 'middle')}
${arrow('M556 75H504')}
${box(20, 172, 140, 62, 'ID 52|the change', 'start')}
${box(222, 172, 140, 62, 'ID 53|after step 46', 'start')}
${box(560, 172, 140, 62, 'ID 57|after step 50', 'start')}
${arrow('M90 168V112', 'thick')}
${T(104, 146, 'its parent is 46', 'small')}
${arrow('M218 203H166')}
${arrow('M420 203H368')}
${T(460, 208, '54 to 56', 'small', 'middle')}
${arrow('M556 203H504')}
${T(700, 146, 'What the engineer tried', 'strong', 'end')}`
  ),

  one_world: fig(
    720,
    330,
    'July’s run and the fork are two separate rows, which share the checkpoint after step 30. July decides on 480 at step 46 and orders them at step 47. The fork decides on 40 at step 46 and orders them at step 47. Both orders go to the same box in the middle, the supplier. With July’s key, the fork’s order is ignored. With a new key, it is added to the first.',
    'The history has two branches. The supplier has one.',
    `${box(20, 24, 130, 62, 'step 30|both start here', 'pool')}
${box(196, 24, 130, 62, 'step 46|480 pumps')}
${box(372, 24, 130, 62, 'step 47|orders 480')}
${arrow('M154 55H190')}
${arrow('M330 55H366')}
${T(520, 60, 'July', 'strong')}
${box(352, 134, 170, 62, 'the supplier|has 480, or 520')}
${arrow('M437 90V128')}
${box(196, 244, 130, 62, 'step 46|40 pumps', 'start')}
${box(372, 244, 130, 62, 'step 47|orders 40', 'start')}
${arrow('M85 90C85 220 110 275 190 275')}
${arrow('M330 275H366')}
${T(520, 280, 'The fork', 'strong')}
${arrow('M437 240V202', 'thick')}
${T(452, 218, 'July’s key: ignored', 'small')}
${T(452, 236, 'a new key: 40 more', 'small')}`
  ),
};
