import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 27
export const figures = {
  key_and_person: fig(
    720,
    300,
    'A timeline with three rows: the step, the key and the card. On Friday at five, the step runs from its first line, charges the card and asks. The payment service remembers the key until Saturday at five. On Monday at two the answer arrives, and the step runs again from its first line. The key has been forgotten, so the card is charged a second time.',
    'The key lasts for a day. The question lasts until a person answers it.',
    `${T(20, 71, 'The step', 'strong')}
${T(20, 161, 'The key', 'strong')}
${T(20, 239, 'The card', 'strong')}
${box(112, 36, 126, 60, 'runs|charges, asks')}
<path class="divide" d="M246 66H384"/>
${T(315, 56, 'no answer yet', 'small', 'middle')}
${box(392, 36, 126, 60, 'runs again|from line 1', 'start')}
${box(112, 134, 154, 44, 'remembered', 'pool')}
${T(278, 161, 'forgotten', 'small')}
${box(112, 212, 126, 44, '$640')}
${box(392, 212, 126, 44, '$640 again', 'start')}
${arrow('M175 100V128')}
${arrow('M455 100V206', 'thick')}
${T(112, 286, 'Friday, 17:00', 'small')}
${T(392, 286, 'Monday, 14:00', 'small')}
${T(536, 161, 'It’s a new request, as far', 'small')}
${T(536, 179, 'as the service can tell', 'small')}`
  ),

  question_states: fig(
    720,
    292,
    'The states of a question. It starts as waiting. A click on it makes it answered. If the order changes first, it becomes withdrawn, and a new question starts as waiting. If time runs out, it becomes expired. No arrow leads out of answered, withdrawn or expired.',
    'A question leaves “waiting” once, by one of three ways. A click that comes after that changes nothing.',
    `${box(20, 116, 140, 62, 'waiting|for a person', 'start')}
${box(330, 20, 170, 62, 'answered|by whom, and when', 'pool')}
${box(330, 116, 170, 62, 'withdrawn|the order changed')}
${box(330, 212, 170, 62, 'expired|the time ran out')}
${arrow('M164 134L324 58')}
${T(222, 82, 'a click', 'small', 'middle')}
${arrow('M164 147H324')}
${T(248, 140, 'other numbers', 'small', 'middle')}
${arrow('M164 160L324 236')}
${T(214, 218, 'no click', 'small', 'middle')}
${arrow('M504 147H556')}
${T(564, 142, 'a new question,', 'small')}
${T(564, 160, 'with its own id', 'small')}`
  ),
};
