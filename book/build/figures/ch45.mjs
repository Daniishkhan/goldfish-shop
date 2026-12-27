import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 45
export const figures = {
  going_back_45: fig(
    720,
    300,
    'Two rows on one line of time. New runs: from noon to three o’clock 1,800 start on v42, and after three they all start on v41. Runs that wait for a photo: 1,200 are asleep on v42 at three o’clock, and over the next five days they wake up, still on v42, and pay 720 refunds.',
    'Going back at three changes the upper row. The lower one goes on as before.',
    `${T(20, 28, 'New runs', 'strong')}
${box(20, 42, 250, 70, '1,800 start on v42|noon to three', 'start')}
${box(284, 42, 416, 70, 'They all start on v41|the dashboard says 100%', 'pool')}
<line x1="277" y1="14" x2="277" y2="290" class="divide"/>
${T(290, 28, 'three o’clock: the team goes back', 'small')}
${T(20, 152, 'Runs that wait for a photo', 'strong')}
${box(20, 166, 250, 70, '600 decided by v42|360 refunds', 'start')}
${box(284, 166, 416, 70, '1,200 wake up, and v42 decides|720 refunds in five days', 'start')}
${T(20, 272, 'by three', 'small')}${T(290, 272, 'from three o’clock to the end of the week', 'small')}`
  ),

  front_door_45: fig(
    720,
    330,
    'A customer writes or sends a photo to the front door. For a new complaint, the front door asks version_for. For a photo, it reads the release from the run. Then it calls v41 or v42, which each have an address of their own. All three use one database, which holds the runs with their release, the share, and the list of stopped releases.',
    'Each release has its own address. What has to change at once is in the database, and not in a release.',
    `${box(20, 40, 200, 100, 'The front door|new: version_for|photo: ask the run')}
${arrow('M224 74L314 54')}${arrow('M224 106L314 138')}
${box(320, 20, 380, 62, 'v41, at its own address|nine customers in ten', 'pool')}
${box(320, 110, 380, 62, 'v42, at its own address|one in ten', 'start')}
${arrow('M120 144V226')}${arrow('M510 176V226')}
${box(20, 232, 680, 72, 'One database, outside every release|each run and its release · the share · what’s stopped · whose rows you may see', 'pool')}`
  ),
};
