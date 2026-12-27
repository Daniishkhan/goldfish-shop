import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 44
export const figures = {
  breaker_44: fig(
    720,
    250,
    'The three states of a circuit breaker. Closed: requests go through and failures are counted. After five failures in a row it goes to open, where no request goes through. After 30 seconds it goes to half-open, where one request goes to look and the others are refused. If that one works, it goes back to closed. If it fails, it goes back to open.',
    'The way back from open leads through half-open. Leave that box out, and everybody runs into the wall again.',
    `${box(20, 90, 160, 66, 'closed|all go through', 'pool')}
${box(278, 90, 160, 66, 'open|none go through', 'start')}
${box(540, 90, 160, 66, 'half-open|one goes to look')}
${arrow('M185 123H272')}
${T(228, 80, 'five failures', 'small', 'middle')}
${T(228, 98, 'in a row', 'small', 'middle')}
${arrow('M443 110H534')}
${T(488, 80, 'after 30', 'small', 'middle')}
${T(488, 98, 'seconds', 'small', 'middle')}
${arrow('M534 140H443')}
${T(488, 164, 'it failed', 'small', 'middle')}
${arrow('M620 161C610 236 110 236 100 162')}
${T(360, 206, 'it worked', 'small', 'middle')}`
  ),
};
