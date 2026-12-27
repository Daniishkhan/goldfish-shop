import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 16
export const figures = {
  one_name: fig(
    720,
    262,
    'On the left, two servers. The orders server has a tool called search that finds an order, and the help server has a tool called search that searches the help pages. In the middle, the client’s dictionary has a single place for the name search. The orders tool is put there first, and the help tool is put there after it. On the right, the model asks for search with 5512, and gets 0 results, because only the help tool is left.',
    'One name has one place. The second tool pushes the first one out, and there is no error.',
    `${T(20, 30, 'What the servers list', 'strong')}
${box(20, 46, 176, 62, 'search, from orders|finds an order')}
${box(20, 158, 176, 62, 'search, from help|searches help pages')}
${T(268, 30, 'What the agent keeps', 'strong')}
${box(268, 102, 186, 62, 'search|help, and orders is gone', 'start')}
${arrow('M200 84L262 118')}
${T(222, 88, 'first', 'small')}
${arrow('M200 188L262 150', 'thick')}
${T(222, 194, 'then', 'small')}
${T(526, 30, 'What the model gets', 'strong')}
${box(526, 46, 174, 62, 'search “5512”|a sensible request')}
${box(526, 158, 174, 62, '0 results|“no such order”', 'start')}
${arrow('M522 84L460 118')}
${arrow('M460 150L522 184')}
${T(20, 250, '60 tools listed, 59 kept.', 'small')}`
  ),

  front_or_end: fig(
    720,
    330,
    'Three requests, each drawn as a bar that is read from left to right: the tools, then the instructions, then the conversation. The first is the request before the search, and all of it is in the cache. In the second, the found tools were added to the tool list at the front, so everything after them, the instructions and the whole conversation, is paid for again. In the third, the found tools were added at the end, so everything before them is still in the cache.',
    'A cache holds up to the first change. Add the tools in front, and all that follows is new.',
    `${T(20, 28, 'Before the search', 'strong')}
${box(20, 40, 92, 50, 'tools', 'pool')}
${box(118, 40, 116, 50, 'instructions', 'pool')}
${box(240, 40, 250, 50, 'the conversation so far', 'pool')}
${T(20, 126, 'What it found goes in the tool list', 'strong')}
${box(20, 138, 92, 50, 'tools', 'start')}
${box(118, 138, 92, 50, '+ 3 found', 'start')}
${box(216, 138, 116, 50, 'instructions', 'start')}
${box(338, 138, 250, 50, 'the conversation so far', 'start')}
${T(598, 168, 'all paid again', 'small')}
${T(20, 224, 'What it found goes at the end', 'strong')}
${box(20, 236, 92, 50, 'tools', 'pool')}
${box(118, 236, 116, 50, 'instructions', 'pool')}
${box(240, 236, 250, 50, 'the conversation so far', 'pool')}
${box(496, 236, 92, 50, '+ 3 found', 'start')}
${T(598, 266, 'only these', 'small')}
${T(20, 318, 'Teal is read from the cache, at a tenth of the price. Orange is written to it.', 'small')}`
  ),
};
