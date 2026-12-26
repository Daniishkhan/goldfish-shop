// Drawings. Their colours come from the stylesheet, so they follow the light and dark themes.
// Orange is new, or costs you. Teal is saved.
export const symbols=`<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><marker id="tip" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="15" markerHeight="15" markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M0 1L9 5 0 9z" class="tip"/></marker></defs></svg>`;
// The book's mark: three events that are recorded, and one that's new
export const icon=`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="22" fill="#14313b"/><g fill="#58b4bf"><rect x="20" y="20" width="60" height="12" rx="6"/><rect x="20" y="36" width="60" height="12" rx="6"/><rect x="20" y="52" width="60" height="12" rx="6"/></g><rect x="20" y="68" width="38" height="12" rx="6" fill="#ff9150"/></svg>`;
const T=(x,y,s,c='',a='')=>`<text x="${x}" y="${y}" class="${c}"${a?` text-anchor="${a}"`:''}>${s}</text>`;
const box=(x,y,w,h,s,c='')=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="10" class="box ${c}"/>${s.split('|').map((l,i,a)=>T(x+w/2,y+h/2+6+(i-(a.length-1)/2)*20,l,i?'small':'strong','middle')).join('')}`;
const arrow=(d,c='')=>`<path class="arrow ${c}" d="${d}" marker-end="url(#tip)"/>`;
const fig=(w,h,alt,cap,body)=>`<figure class="drawing"><div class="scroller"><svg viewBox="0 0 ${w} ${h}" role="img" aria-label="${alt}" style="min-width:${Math.min(w,520)}px">${body}</svg></div><figcaption>${cap}</figcaption></figure>`;

// Each figure: fig(width, height, what it shows for somebody who can't see it, its one point, the drawing)
export const figures={
pieces:fig(720,350,'A big box, the runtime, holds a table of three job records and two harnesses, one for each running job. Each harness sends requests to the model, which is outside the runtime. Below, an eval runs fifty known jobs through all of it and counts the results.','An eval tests all of it together, and not only the model.',
`<rect x="20" y="40" width="450" height="196" rx="16" class="box pool"/>${T(34,28,'Runtime','strong')}${T(104,28,'keeps every job going','small')}
<rect x="40" y="62" width="168" height="152" rx="10" class="box"/>${T(56,88,'Jobs','strong')}${[['job-1','running'],['job-2','queued'],['job-3','running']].map(([a,b],i)=>`<path class="divide" d="M56 ${102+i*36}H192"/>${T(56,126+i*36,a,'code')}${T(192,126+i*36,b,'small','end')}`).join('')}
${box(268,62,182,66,'Harness|job-1: 12 steps so far')}${box(268,148,182,66,'Harness|job-3: 3 steps so far')}
${arrow('M212 120C236 120 240 95 262 95')}${arrow('M212 190C236 190 240 181 262 181')}
${box(560,62,140,152,'Model|text in, text out','start')}${arrow('M454 95H554')}${arrow('M454 181H554')}${T(505,84,'request','small','middle')}${T(505,170,'request','small','middle')}
${box(20,270,680,60,'Eval|50 jobs with known answers, run through all of it, and counted')}`),
prefix:fig(720,336,'The same request, laid out in two ways. With the timestamp at the top, everything after it is paid for again: the tools, the system prompt and the history. With the timestamp at the end, the tools, the system prompt and the history are read from the cache, and only the new message and the time are paid for in full.','It’s the same words both times. Only the order is different.',
`${T(20,30,'The timestamp first','strong')}${box(20,46,84,64,'Time|09:42:07','start')}${box(112,46,96,64,'Tools','start')}${box(216,46,176,64,'System prompt','start')}${box(400,46,180,64,'History','start')}${box(588,46,112,64,'New|message','start')}
<path class="arrow thick" d="M20 134H700"/>${T(360,162,'all of this is paid for again','','middle')}
${T(20,206,'The timestamp last','strong')}${box(20,222,96,64,'Tools','pool')}${box(124,222,176,64,'System prompt','pool')}${box(308,222,180,64,'History','pool')}${box(496,222,112,64,'New|message','start')}${box(616,222,84,64,'Time|09:42:07','start')}
<path class="arrow" d="M20 304H488"/>${T(254,328,'read from the cache, for a tenth','','middle')}<path class="arrow thick" d="M496 304H700"/>${T(598,328,'paid for in full','','middle')}`),
replay:fig(720,306,'Three calls made by a workflow, beside the history and the outside world. The first two get their results from the history. The third has no result there, so it goes out to the world, and what comes back is recorded in the history.','The first two come out of the history. Only the third is a real call.',
`${T(20,28,'The workflow','strong')}${T(332,28,'The history','strong')}${T(566,28,'Outside','strong')}
${box(20,44,230,60,'Ask the model: how much?')}${box(20,124,230,60,'Send $40')}${box(20,204,230,60,'Email the customer','start')}
${box(332,44,160,60,'$40','pool')}${box(332,124,160,60,'refund re_1','pool')}<rect x="332" y="204" width="160" height="60" rx="10" class="divide" fill="none"/>${T(412,239,'nothing yet','small','middle')}
<rect x="566" y="44" width="134" height="220" rx="10" class="box"/>${T(633,120,'the model','','middle')}${T(633,146,'payments','','middle')}${T(633,172,'email','','middle')}
${arrow('M328 74H256')}${arrow('M328 154H256')}${T(291,66,'replayed','small','middle')}${T(291,146,'replayed','small','middle')}
<path class="arrow thick" d="M250 250h34q10 0 10 10v14q0 10 10 10h312q10 0 10-10v-2"/><path class="tip" d="M626 264l-8 13h16z" style="fill:var(--orange)"/>${T(460,302,'call it, and record what comes back','','middle')}`),
eventlog:fig(720,270,'Events in a row: started, scheduled the lookup, completed the lookup, scheduled the refund. Folding them from left to right gives the state: one step done, and the refund unfinished.','Read the events from the start, and you arrive at where the job was.',
`${box(20,40,140,64,'Started|refund order 812')}${box(190,40,140,64,'Scheduled|look up')}${box(360,40,140,64,'Completed|9 days late')}${box(530,40,150,64,'Scheduled|send $40','start')}${T(20,26,'The history: only ever added to')}<path class="arrow" d="M90 110v36h510v24" marker-end="url(#tip)"/><path class="arrow plain" d="M260 110v36M430 110v36M605 110v36"/>${box(440,176,260,72,'The state|1 step done, refund unfinished','pool')}${T(424,216,'worked out, and never the original','','end')}`)};
