import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 54
export const figures = {
  thrown_out_54: fig(
    720,
    346,
    'Two tickets go through the filter. The first says: the lamp stopped working. The big model says product, the records say product, they agree, and it is kept. The kept tickets become the training data, the test and the setting of the dial. The second says: a charge of 49 dollars is not mine. The big model says fraud, the records say payments, they do not agree, and it is thrown out. Of 301 tickets that the big model called fraud, 206 went that way. Nobody looks at them. When the big model says payments as well, the two agree, and the ticket is kept with the wrong name. That happened to 65.',
    'Everything that says “99.9%” is made from the pile on top. Most of the quiet fraud reports are in the other one, and the rest are on top with the wrong name.',
    `${box(20, 24, 200, 60, '“The lamp stopped|working”', 'pool')}
${T(20, 108, 'big model: product', 'small')}${T(20, 128, 'records: product', 'small')}
${arrow('M226 54H284')}
${box(290, 24, 130, 60, 'They agree|kept', 'pool')}
${arrow('M426 42L494 34')}${arrow('M426 54H494')}${arrow('M426 66L494 76')}
${T(504, 36, 'the training data')}${T(504, 60, 'the test')}${T(504, 84, 'how sure is sure enough')}
<line x1="20" y1="156" x2="700" y2="156" class="divide"/>
${box(20, 180, 200, 60, '“A charge of $49|is not mine”', 'start')}
${T(20, 264, 'big model: fraud', 'small')}${T(20, 284, 'records: payments', 'small')}
${arrow('M226 210H284')}
${box(290, 180, 130, 60, 'They don’t|thrown out', 'start')}
${arrow('M426 210H494')}
${T(504, 206, 'nobody looks here', 'strong')}${T(504, 228, '206 of the 301 that the', 'small')}${T(504, 248, 'big model called fraud', 'small')}
${T(20, 326, 'If the big model says payments too, they agree. 65 were kept, with the wrong name.', 'small')}`
  ),
};
