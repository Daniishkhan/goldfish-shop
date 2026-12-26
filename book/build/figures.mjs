// Drawings. Their colours come from the stylesheet, so they follow the light and dark themes.
// The fish, the suit, the lighthouse and the helpers are from the Rust book. The shop is new.
export const symbols=`<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<symbol id="fish" viewBox="0 0 100 64"><path class="fin" d="M26 32C14 12 3 6 4 20c1 8 3 10 3 12s-2 4-3 12c-1 14 10 8 22-12z"/><path class="fin" d="M42 13C46 1 62 3 66 15z"/><path class="fish" d="M20 32C30 8 64 6 86 31 64 58 30 56 20 32z"/><path class="fin" d="M46 38c-2 9 4 14 13 12 0-7-5-12-13-12z"/><circle cx="69" cy="26" r="5.4" fill="#fff"/><circle cx="70.6" cy="26" r="2.9" fill="#14313b"/><path d="M85 34c-3 3-6 3-9 2" fill="none" stroke="#8a2f05" stroke-width="2" stroke-linecap="round"/></symbol>
<clipPath id="inbowl"><circle cx="150" cy="86" r="66"/></clipPath>
<symbol id="suit" viewBox="0 0 300 400">
<path class="metal-line" d="M118 296v58M182 296v58" stroke-width="26"/><path class="metal" d="M88 352h50a6 6 0 0 1 6 6v22H78v-12a16 16 0 0 1 10-16zM166 352h50a16 16 0 0 1 10 16v12h-66v-22a6 6 0 0 1 6-6z"/>
<path class="metal-line" d="M96 200C58 214 48 244 58 270M204 200c36-6 46-34 42-64" stroke-width="18"/>
<rect class="metal" x="86" y="166" width="128" height="140" rx="38"/><rect class="plate" x="108" y="206" width="84" height="54" rx="10"/><path class="plate-line" d="M118 222h50M118 234h62M118 246h36"/><circle class="stop" cx="150" cy="282" r="10"/>
<circle class="glass" cx="150" cy="86" r="66"/><g clip-path="url(#inbowl)"><path class="bowlwater" d="M70 62q20-9 40 0t40 0 40 0 40 0v100H70z"/><g class="bob"><use href="#fish" x="104" y="62" width="92" height="59"/></g></g><circle class="rim" cx="150" cy="86" r="66"/><path class="shine" d="M106 56q10-18 28-24"/>
<rect class="brass" x="96" y="146" width="108" height="22" rx="11"/>
<g class="book"><rect x="28" y="262" width="54" height="66" rx="5" transform="rotate(-8 55 295)"/><path d="M40 284l30-4M42 296l30-4M43 308l20-3"/></g>
<path class="metal-line" d="M246 136v-12" stroke-width="6"/><rect class="lantern" x="230" y="86" width="32" height="40" rx="8"/><path class="metal-line" d="M236 86q10-16 20 0" stroke-width="4"/>
</symbol><marker id="tip" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="15" markerHeight="15" markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M0 1L9 5 0 9z" class="tip"/></marker></defs></svg>`;
export const scene=`<svg class="scene" viewBox="0 0 1440 420" preserveAspectRatio="xMaxYMax slice" aria-hidden="true">
<defs><linearGradient id="fade"><stop offset="0" class="b0"/><stop offset="1" class="b1s"/></linearGradient></defs><path class="beam" d="M1262 92L760 28v112z"/><g class="gull"><path d="M880 92q12-13 22 0q12-13 24 0M960 130q8-9 15 0q8-9 16 0"/></g>
<path class="stones" d="M640 392c70-34 200-36 290-38s150 0 210 6v40H640z"/>
<path class="rock" d="M1090 372c18-46 52-40 74-62 30-28 170-30 196 0 20 22 62 20 80 62v30H1090z"/>
<path class="tower" d="M1236 126h52l16 176h-84z"/><path class="stripe" d="M1232.500 164h59l4 42h-67zM1224.800 248h74.400l3.800 42h-82z"/><rect class="room" x="1238" y="74" width="48" height="38" rx="3"/><circle class="lamp" cx="1262" cy="93" r="11"/><path class="roof" d="M1230 74l32-28 32 28zM1228 112h68v14h-68z"/><path class="door" d="M1251 302v-24a11 11 0 0 1 22 0v24z"/>
<g class="shop" transform="translate(740 245) scale(.78)"><path class="wall" d="M10 60h210v106H10z"/><path class="roof2" d="M-6 62L36 14h158l42 48z"/><path class="wood" d="M150 166V94h44v72z"/><path class="pane" d="M28 84h96v46H28z"/><path class="wood" d="M74 84h4v46h-4z"/><path class="awn" d="M22 74h108l8 18H14z"/><path class="awn2" d="M40 74h18l-3 18H33zM76 74h18l3 18H74zM112 74h18l8 18h-22z"/><rect class="sign" x="148" y="66" width="62" height="24" rx="4"/><text x="179" y="84" text-anchor="middle">OPEN</text></g>
<use href="#suit" x="950" y="172" width="142" height="189"/>
<path class="sea" d="M0 372q60-14 120 0t120 0 120 0 120 0 120 0 120 0 120 0 120 0 120 0 120 0 120 0 120 0v50H0z"/></svg>`;
const T=(x,y,s,c='',a='')=>`<text x="${x}" y="${y}" class="${c}"${a?` text-anchor="${a}"`:''}>${s}</text>`;
const box=(x,y,w,h,s,c='')=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="10" class="box ${c}"/>${s.split('|').map((l,i,a)=>T(x+w/2,y+h/2+6+(i-(a.length-1)/2)*20,l,i?'small':'strong','middle')).join('')}`;
const arrow=(d,c='')=>`<path class="arrow ${c}" d="${d}" marker-end="url(#tip)"/>`;
const fig=(w,h,alt,cap,body)=>`<figure class="drawing"><div class="scroller"><svg viewBox="0 0 ${w} ${h}" role="img" aria-label="${alt}" style="min-width:${Math.min(w,520)}px">${body}</svg></div><figcaption>${cap}</figcaption></figure>`;

// Each figure: fig(width, height, what it shows for somebody who can't see it, its one point, the drawing)
export const figures={
suit:fig(720,430,'A walking suit with a goldfish bowl for a head. Labels point to the bowl, the sign, the notebook, the lantern hand and the stop button.','Everything except the fish is yours to build.',
`<use href="#suit" x="210" y="10" width="300" height="400"/><path class="lead" d="M424 74h84M402 226h106M224 250l26 28M458 122h50M368 292h140"/>${T(516,70,'The bowl','strong')}${T(516,90,'the model: text in, text out')}${T(516,222,'The sign','strong')}${T(516,242,'what she’s shown')}${T(214,236,'The notebook','strong','end')}${T(214,256,'remembers for her','','end')}${T(516,126,'The hands','strong')}${T(516,146,'do what she asks')}${T(516,290,'The stop button','strong')}${T(516,310,'limits, and knowing when')}`),
eventlog:fig(720,270,'Events in a row: started, decided 1, done 1, decided 2. Folding them from left to right gives the state: step 1 done, step 2 unfinished.','Read the log from the start, and you arrive at where you were.',
`${box(20,40,140,64,'Started|find the treasure')}${box(190,40,140,64,'Decided 1|go cellar')}${box(360,40,140,64,'Done 1|there is a key')}${box(530,40,150,64,'Decided 2|take key','start')}${T(20,26,'The log: only ever added to')}<path class="arrow" d="M90 110v36h510v24" marker-end="url(#tip)"/><path class="arrow plain" d="M260 110v36M430 110v36M605 110v36"/>${box(440,176,260,72,'The state|1 step done, “take key” unfinished','pool')}${T(424,216,'worked out, never the original','','end')}`)};
