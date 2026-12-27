import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 36
export const figures = {
  there_and_back: fig(
    720,
    258,
    'Two rows. The top row goes from left to right: hold the budget, book the flight, book the hotel, and then the car, which is sold out. From the car an arrow goes down to the bottom row, which goes from right to left: cancel the hotel, cancel the flight, give the budget back.',
    'Going back, each undo still finds everything that it leans on. The hotel’s fee needs the budget, so the budget goes last.',
    `${box(20, 34, 150, 62, 'budget|money is held', 'pool')}
${box(200, 34, 150, 62, 'flight|booked', 'pool')}
${box(380, 34, 150, 62, 'hotel|booked', 'pool')}
${box(560, 34, 140, 62, 'car|sold out', 'start')}
${arrow('M174 65H194')}
${arrow('M354 65H374')}
${arrow('M534 65H554')}
${box(20, 160, 150, 62, '3. budget|given back')}
${box(200, 160, 150, 62, '2. flight|cancelled')}
${box(380, 160, 150, 62, '1. hotel|cancelled, for $45')}
${arrow('M630 100V191H536')}
${arrow('M376 191H356')}
${arrow('M196 191H176')}
${T(20, 22, 'There', 'strong')}
${T(20, 148, 'And back', 'strong')}`
  ),

  late_booking: fig(
    720,
    310,
    'A timeline with two rows, our worker and the hotel. At 0 seconds our worker asks for a room, and the request takes 90 seconds to get through. At 30 seconds the worker has no answer and sends a cancel. The hotel gets it at once, and says that there is nothing here. The worker closes the trip. At 90 seconds the booking arrives, and the hotel books the room.',
    'The cancel overtook the booking. Both were answered truthfully.',
    `${T(20, 71, 'Us', 'strong')}
${T(20, 211, 'The hotel', 'strong')}
${box(112, 36, 130, 60, 'asks for|a room')}
${box(286, 36, 170, 60, 'cancels|and closes the trip')}
${box(286, 176, 170, 60, 'says|“nothing here”')}
${box(566, 176, 134, 60, 'books|the room', 'start')}
${arrow('M335 100V170')}
${arrow('M405 172V102')}
${arrow('M160 100C160 340 540 340 626 242', 'thick')}
${T(177, 24, '0s', 'small', 'middle')}
${T(371, 24, '30s', 'small', 'middle')}
${T(633, 166, '90s', 'small', 'middle')}
${T(112, 296, 'the request is on its way', 'small')}`
  ),
};
