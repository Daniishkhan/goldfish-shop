import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 5
export const figures = {
  soon: fig(
    720,
    300,
    'Two rows. In the first, the customer’s email says “Soon as you can”, the model answers “soon”, and the door refuses it: that isn’t a date. An arrow goes from the refusal down to the second row. There the model answers “2027-03-15” and the door accepts it. No arrow leads from the email to the second answer.',
    'The first answer came from the email. The second one came from the error message.',
    `${box(20, 40, 170, 62, 'the email|“Soon as you can”')}
${box(252, 40, 160, 62, '“soon”|first answer', 'pool')}
${box(474, 40, 226, 62, 'refused|“that isn’t a date”', 'start')}
${arrow('M194 71H246')}
${arrow('M416 71H468')}
${arrow('M560 106C560 160 332 128 332 190', 'thick')}
${T(476, 164, 'asked again', 'small')}
${box(252, 196, 160, 62, '“2027-03-15”|second answer', 'start')}
${box(474, 196, 226, 62, 'accepted|it’s a real date')}
${arrow('M416 227H468')}
${T(105, 222, 'nothing from here', 'small', 'middle')}
${T(105, 242, 'leads to the date', 'small', 'middle')}`
  ),

  three_ways: fig(
    720,
    348,
    'The model’s answer goes to the door, and there are four ways on. If everything is there and holds up, it’s accepted as an order. If a field is missing or badly written, the model is asked again, three tries at most. If the email doesn’t say, the customer is asked, and their reply comes in as a new email. If the value is valid but strange, or three tries weren’t enough, a person looks.',
    'The question at the door isn’t only “is it right?” It’s also “who can put it right?”',
    `${box(20, 143, 130, 62, 'an answer|from the model')}
${box(212, 143, 110, 62, 'the door', 'start')}
${arrow('M154 174H206')}
${box(520, 20, 180, 62, 'an order|and it’s trusted', 'pool')}
${box(520, 102, 180, 62, 'the model|three tries at most')}
${box(520, 184, 180, 62, 'the customer|which day?')}
${box(520, 266, 180, 62, 'a person|decides')}
${arrow('M326 158C350 158 344 51 366 51H514')}
${arrow('M326 168C348 168 346 133 366 133H514')}
${arrow('M326 180C348 180 346 215 366 215H514')}
${arrow('M326 190C350 190 344 297 366 297H514')}
${T(372, 42, 'it holds up', 'small')}
${T(372, 124, 'forgotten, or', 'small')}
${T(372, 152, 'badly written', 'small')}
${T(372, 206, 'the email', 'small')}
${T(372, 234, 'doesn’t say', 'small')}
${T(372, 288, 'strange, or it', 'small')}
${T(372, 316, 'never got right', 'small')}`
  ),
};
