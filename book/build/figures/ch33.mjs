import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 33
const span = (x1, x2, y, name, say) => `<path class="divide" d="M${x1} ${y - 8}V${y + 8}M${x2} ${y - 8}V${y + 8}"/>${arrow(`M${x1 + 4} ${y}H${x2 - 4}`)}${T(x1 + 4, y + 26, name, 'strong')}${T(x1 + 4, y + 45, say, 'small')}`;
const beats = xs => xs.map(x => `<circle cx="${x}" cy="102" r="5" class="tip"/>`).join('');
export const figures = {
  four_limits: fig(
    720,
    396,
    'One job from left to right. It is asked for and waits in the queue. Then try 1 begins, sends three heartbeats, and goes quiet. The engine stops it, and try 2 begins, sends heartbeats all the way, and finishes. Four limits are marked underneath. The queue runs from asking to the start of a try. The silence runs from the last heartbeat to the moment when the engine gives up. One try runs from the start of try 2 to its end. The whole job runs from asking to the very end.',
    'Four limits, and four places to start counting. Each new try starts the silence and the one try again. Nothing ever starts the last one again.',
    `${box(20, 34, 130, 50, 'waits')}
${box(156, 34, 210, 50, 'try 1|goes quiet', 'start')}
${box(384, 34, 316, 50, 'try 2|finishes', 'pool')}
${beats([180, 205, 230, 410, 445, 480, 515, 550, 585, 620, 655, 690])}
${span(20, 150, 144, 'The queue', 'at most 75 min')}
${span(230, 366, 144, 'The silence', 'at most 3 min')}
${span(384, 700, 144, 'One try', 'at most 45 minutes')}
${span(20, 700, 236, 'The whole job', 'at most 120 minutes, whatever happens in between')}
${T(20, 330, 'The dots are heartbeats: “I’ve done step 12”.', 'small')}
${T(20, 354, 'The answer is “go on”, or “it isn’t yours any more”.', 'small')}`
  ),

  too_late: fig(
    720,
    318,
    'Two requests in a rush, each with two hours. The upper one waits for 95 minutes, is begun, and is stopped at 120 minutes, 5 minutes before it would have been done. It cost 2 dollars 50. The lower one belongs to a queue that refuses whatever has waited for more than 75 minutes. It has waited for 75 minutes, is begun, and is finished after 105.',
    'Both had two hours and both got a worker. The upper one got it 20 minutes too late.',
    `${T(20, 28, 'Begun whenever a worker is free', 'strong')}
${box(20, 42, 532, 54, 'waits for 95 minutes')}
${box(556, 42, 144, 54, '25 minutes|stopped, $2.50', 'start')}
<path class="divide" d="M20 128H700"/>
${T(20, 164, 'Refused after 75 minutes, so the queue stays short', 'strong')}
${box(20, 178, 420, 54, 'waits for 75 minutes')}
${box(444, 178, 168, 54, '30 minutes|finished', 'pool')}
<path class="divide" d="M700 36V262"/>
${T(20, 286, 'asked for', 'small')}
${T(440, 286, '75: the last moment to begin', 'small', 'middle')}
${T(700, 286, '120', 'small', 'end')}`
  ),
};
