import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 32
const row = (y, title, body) => `${T(20, y + 36, title, 'strong')}${body}`;
const us = y => box(196, y, 90, 56, 'we ask');
const cross = (x, y) => `<path class="arrow thick" d="M${x - 8} ${y - 8}L${x + 8} ${y + 8}M${x + 8} ${y - 8}L${x - 8} ${y + 8}"/>`;
export const figures = {
  three_failures: fig(
    720,
    330,
    'Three rows, and each starts with our request to the payment API. In the first, the request gets lost on the way there, so no money moves. In the second, the request arrives and the API breaks before it pays, so no money moves. In the third, the request arrives, the money is sent, and the answer gets lost on the way back. In all three rows, what we see is a timeout.',
    'We see the same timeout three times. Only in the last row has the money gone.',
    `${T(456, 24, 'the payment API', 'small', 'middle')}
${row(44, 'Lost on the way', `${us(44)}${arrow('M292 72H330')}${cross(348, 72)}${box(390, 44, 132, 56, 'hears nothing')}${T(546, 78, 'no money moves', 'small')}`)}
<path class="divide" d="M20 122H700"/>
${row(144, 'Broke inside', `${us(144)}${arrow('M292 172H384')}${box(390, 144, 132, 56, 'breaks|before it pays')}${T(546, 178, 'no money moves', 'small')}`)}
<path class="divide" d="M20 222H700"/>
${row(244, 'Answer lost', `${us(244)}${arrow('M292 260H384')}${arrow('M384 286H358')}${cross(340, 286)}${box(390, 244, 132, 56, 'pays|and answers', 'start')}${T(546, 278, 'the money is gone', 'strong')}`)}`
  ),
};
