import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 22
export const figures = {
  three_powers: fig(
    720,
    330,
    'One run of the agent. A stranger’s email, with an order in it, and the hotel’s invoices both flow into the run. From the run an arrow leads to a web page’s address, and on to the stranger’s server. The gate allowed all three steps: reading the email, finding the invoices, and opening the link.',
    'Each step only reads, so each was allowed. Without any one of the three, nothing leaks.',
    `${box(20, 30, 210, 66, 'a stranger’s text|the email', 'start')}
${box(20, 214, 210, 66, 'private data|ten invoices', 'pool')}
${box(290, 122, 130, 66, 'one run|has read both')}
${box(490, 122, 210, 66, 'a way out|the address of a page', 'start')}
${arrow('M234 63C300 63 330 80 346 116')}
${arrow('M234 247C300 247 330 230 346 194')}
${arrow('M424 155H484', 'thick')}
${T(125, 118, 'read_email: allowed', 'small', 'middle')}
${T(125, 302, 'find_invoices: allowed', 'small', 'middle')}
${T(595, 210, 'open_link: allowed', 'small', 'middle')}
${arrow('M595 118V72')}
${T(595, 58, 'the stranger’s server', 'strong', 'middle')}`
  ),

  gate_path: fig(
    720,
    350,
    'The way of one request. The model asks for a tool. The gate looks at the tool, its arguments, and what the run has read. If it allows the call, the tool runs. If it has to ask, a person sees the whole call, and a yes leads to the tool. If it refuses, a text goes back to the model. Every decision is written to the audit log first.',
    'The model only touches the first box. Nothing in an email can talk to the others.',
    `${box(20, 110, 130, 66, 'the model|asks for a tool', 'start')}
${box(222, 110, 178, 66, 'the gate|call, and what it read')}
${arrow('M154 143H216')}
${box(520, 20, 180, 62, 'the tool runs', 'pool')}
${box(520, 112, 180, 62, 'a person|sees the whole call')}
${box(520, 204, 180, 62, 'refused|the model reads why')}
${arrow('M404 130C450 130 440 51 514 51')}
${arrow('M404 143H514')}
${arrow('M404 156C450 156 440 235 514 235')}
${T(432, 56, 'allow', 'small')}
${T(446, 135, 'ask', 'small')}
${T(432, 246, 'refuse', 'small')}
${arrow('M610 108V88')}
${T(622, 103, 'yes', 'small')}
${box(222, 270, 178, 62, 'audit log|only added to', 'pool')}
${arrow('M311 180V264')}
${T(299, 216, 'every decision,', 'small', 'end')}
${T(299, 236, 'before it’s done', 'small', 'end')}`
  ),
};
