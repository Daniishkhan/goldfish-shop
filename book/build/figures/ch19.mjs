import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 19
export const figures = {
  note_loop: fig(
    720,
    330,
    'A loop of four boxes. The note says Basic. The assistant reads the note. In the call, it says Basic. The note-taker writes that down with today’s date, and that makes the next note. Outside the loop, the customer says that they are on Pro. That is said first, so the assistant’s last word wins. Billing has said Pro since 3 March, and it isn’t asked: no arrow leads from it into the loop.',
    'The note proves itself. Each time round it gets a new date, and billing, which knows better, is never asked.',
    `${box(20, 44, 176, 66, 'the note|plan: Basic')}
${box(290, 44, 176, 66, 'the assistant|reads its notes')}
${box(290, 214, 176, 66, 'the call|“You’re on Basic”', 'start')}
${box(20, 214, 176, 66, 'the note-taker|writes “Basic, today”', 'start')}
${arrow('M202 77H284')}
${arrow('M378 116V208')}
${arrow('M284 247H202')}
${arrow('M108 208V116', 'thick')}
${T(120, 158, 'a new note,', 'small')}
${T(120, 177, '0 days old', 'small')}
${box(544, 44, 160, 66, 'billing|Pro since 3 March', 'pool')}
${T(505, 72, 'not', 'small', 'middle')}
${T(505, 90, 'asked', 'small', 'middle')}
${box(544, 214, 160, 66, 'the customer|“I’m on Pro”', 'pool')}
${arrow('M538 247H472')}
${T(624, 304, 'the last word wins,', 'small', 'middle')}
${T(624, 322, 'and it isn’t theirs', 'small', 'middle')}`
  ),
};
