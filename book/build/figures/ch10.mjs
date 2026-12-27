import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 10. In three_surveyors, a second is 4.6 wide and 0 is at 130
const x = s => 130 + s * 4.6;
const ask = (i, day) => { const at = i * 35, y = 78 + i * 74; return `<rect x="${x(at)}" y="${y}" width="138" height="24" rx="4" class="box start"/>${T(x(at) + 8, y + 17, `asks for ${day}`, 'small')}<rect x="${x(at)}" y="${y + 28}" width="184" height="24" rx="4" class="box pool"/>${T(x(at) + 8, y + 45, 'books it, in 40 seconds', 'small')}`; };
export const figures = {
  tool_round_trip: fig(
    720,
    270,
    'Three boxes in a row: the model, your code, and the booking system. The model sends your code a request with the id toolu_1, for open_days in week 32. Your code checks it and calls the booking system, which answers. Your code sends the model a result with the same id, toolu_1. There’s no arrow between the model and the booking system.',
    'The model only ever talks to your code. The id goes out with the request and comes back with the result.',
    `${box(16, 60, 130, 150, 'Model|can only write', 'start')}
${box(300, 60, 150, 150, 'Your code|checks|runs|reports')}
${box(560, 60, 144, 150, 'Booking system|the real calendar', 'pool')}
${arrow('M150 104H294')}
${T(222, 74, 'open_days, week 32', 'small', 'middle')}
${T(222, 94, 'toolu_1', 'code', 'middle')}
${arrow('M296 164H152')}
${T(222, 188, 'Tuesday, Thursday', 'small', 'middle')}
${T(222, 208, 'toolu_1', 'code', 'middle')}
${arrow('M454 104H554')}
${T(504, 94, 'calls it', 'small', 'middle')}
${arrow('M556 164H456')}
${T(504, 188, 'answers', 'small', 'middle')}`
  ),

  three_surveyors: fig(
    720,
    330,
    'A timeline in seconds. The first request asks for Tuesday, and our code stops waiting after 30 seconds and says that it failed. The booking system finishes that booking at 40 seconds. The second request, for Wednesday, starts at 35 seconds, is given up at 65 and is booked at 75. The third, for Thursday, starts at 70, is given up at 100 and is booked at 110. So there are three bookings, and our code said failed three times.',
    'Orange is how long our code waits before it says “failed”. Teal is the booking system, which goes on for ten seconds more and finishes. It happens three times. (The five seconds in between are the model, writing its next request.)',
    `${T(16, 36, 'Our code waits for 30 seconds', 'strong')}
${T(16, 95, 'request 1', 'small')}
${T(16, 169, 'request 2', 'small')}
${T(16, 243, 'request 3', 'small')}
${ask(0, 'Tuesday')}${ask(1, 'Wednesday')}${ask(2, 'Thursday')}
${T(x(30) + 8, 95, '“failed”', 'small')}
${T(x(40) + 8, 123, 'booked', 'strong')}
${T(x(65) + 8, 169, '“failed”', 'small')}
${T(x(75) + 8, 197, 'booked', 'strong')}
${T(x(100) + 8, 243, '“failed”', 'small')}
${T(x(110) + 8, 271, 'booked', 'strong')}
<path class="divide" d="M130 302H700"/>
${T(130, 322, '0', 'small', 'middle')}${T(x(35), 322, '35s', 'small', 'middle')}${T(x(70), 322, '70s', 'small', 'middle')}${T(x(110), 322, '110s', 'small', 'middle')}`
  ),
};
