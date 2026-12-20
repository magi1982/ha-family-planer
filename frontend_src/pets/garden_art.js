// Tierchen garden (0.27.0, part 3): plan A with the wish tree, homes, beds and decorations.
// Ported from the design rounds 13-20 (tree14, garden14, gen15, gen16, wiese20, zug); the plants come from plants.js.
(function () {
  const T14 = window.T14 || { model: () => ({ segs: [], trunk: {} }), limb: () => '', limbShade: () => '', canopy: () => '', clumpsOf: () => [] };
  const KIT = window.FPTREEKIT || {};
  const PALC = KIT.PALC || {}; const BARK = KIT.BARK || '#7b5233'; const BARKD = KIT.BARKD || '#5e3d25';
  const pt = KIT.pt || ((s) => ({ x: s.ex, y: s.ey })); const snowCaps = KIT.snowCaps || (() => '');
  let BSEA = 'sommer';
  const plant = (k, st) => (st > 0 && window.FPPLANTS ? window.FPPLANTS.svg(k, st) : '');
  const bubble = () => '<g><rect x="-30" y="-17" width="60" height="32" rx="16" fill="#fff" stroke="#f9a825" stroke-width="3"/><text y="6" text-anchor="middle" font-size="17">🧺</text><path d="M-7 15 l7 9 l7 -9z" fill="#fff" stroke="#f9a825" stroke-width="3" stroke-linejoin="round"/><path d="M-6 13 h12" stroke="#fff" stroke-width="5"/></g>';
const DEFS=()=>`<radialGradient id="ripeG"><stop offset="0" stop-color="#fff59d" stop-opacity=".95"/><stop offset=".55" stop-color="#ffe082" stop-opacity=".45"/><stop offset="1" stop-color="#ffe082" stop-opacity="0"/></radialGradient><radialGradient id="budG"><stop offset="0" stop-color="#fffde7" stop-opacity=".6"/><stop offset="1" stop-color="#fffde7" stop-opacity="0"/></radialGradient><linearGradient id="stemG" x1="0" x2="1"><stop offset="0" stop-color="#2e7d32"/><stop offset=".5" stop-color="#66bb6a"/><stop offset="1" stop-color="#2e7d32"/></linearGradient><radialGradient id="pumpG" cx=".35" cy=".3"><stop offset="0" stop-color="#ffcc80"/><stop offset=".55" stop-color="#fb8c00"/><stop offset="1" stop-color="#e65100"/></radialGradient><radialGradient id="pumpGg" cx=".35" cy=".3"><stop offset="0" stop-color="#dce775"/><stop offset="1" stop-color="#9e9d24"/></radialGradient><linearGradient id="petG" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#ff8f00"/><stop offset="1" stop-color="#ffee58"/></linearGradient><linearGradient id="crysG" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#7c4dff"/><stop offset=".35" stop-color="#40c4ff"/><stop offset=".65" stop-color="#69f0ae"/><stop offset="1" stop-color="#ff80ab"/></linearGradient><radialGradient id="cocoG" cx=".35" cy=".3"><stop offset="0" stop-color="#a1887f"/><stop offset="1" stop-color="#4e342e"/></radialGradient><linearGradient id="barkG" x1="0" x2="1"><stop offset="0" stop-color="#5d3a22"/><stop offset=".45" stop-color="#8d5f3a"/><stop offset="1" stop-color="#4a2e1a"/></linearGradient><radialGradient id="treeG"><stop offset="0" stop-color="#fff8c4" stop-opacity=".75"/><stop offset="1" stop-color="#fff8c4" stop-opacity="0"/></radialGradient><radialGradient id="goldG" cx=".35" cy=".3"><stop offset="0" stop-color="#fff9c4"/><stop offset=".5" stop-color="#ffca28"/><stop offset="1" stop-color="#f57f17"/></radialGradient>`;
const leaf=(x,y,a,l,c,c2)=>`<g transform="translate(${x} ${y}) rotate(${a})"><path d="M0 0 Q${l*.45} ${-l*.32} ${l} 0 Q${l*.45} ${l*.32} 0 0Z" fill="${c}"/><path d="M2 0 L${l*.85} 0" stroke="${c2||'#ffffff55'}" stroke-width="1.4"/></g>`;
// Gesicht: fröhlich, Augen als ^^ oder Punkte
const face=(x,y,s,sleep)=>`<g transform="translate(${x} ${y}) scale(${s})">${sleep?'<path d="M-9 -2 q4 3 8 0 M1 -2 q4 3 8 0" stroke="#3e2723" stroke-width="2.4" fill="none" stroke-linecap="round"/>':'<path d="M-9 0 q4 -6 8 0 M1 0 q4 -6 8 0" stroke="#3e2723" stroke-width="2.6" fill="none" stroke-linecap="round"/>'}<path d="M-4 5 q4 5 8 0" stroke="#3e2723" stroke-width="2.4" fill="none" stroke-linecap="round"/><ellipse cx="-11" cy="5" rx="3.4" ry="2.2" fill="#ff8a80" opacity=".75"/><ellipse cx="11" cy="5" rx="3.4" ry="2.2" fill="#ff8a80" opacity=".75"/></g>`;
const spark=(x,y,s,c)=>`<path transform="translate(${x} ${y}) scale(${s||1})" d="M0 -9 L2.4 -2.4 L9 0 L2.4 2.4 L0 9 L-2.4 2.4 L-9 0 L-2.4 -2.4Z" fill="${c||'#fffde7'}"/>`;
const bug=(x,y)=>`<g transform="translate(${x} ${y})"><ellipse rx="5" ry="4" fill="#e53935"/><path d="M0 -4 V4" stroke="#222" stroke-width="1"/><circle cx="-2" cy="-1" r="1" fill="#222"/><circle cx="2" cy="1.5" r="1" fill="#222"/><circle cx="0" cy="-4.5" r="2" fill="#222"/></g>`;
const fly=(x,y,c)=>`<g transform="translate(${x} ${y})"><path d="M0 0 q-10 -12 -14 -2 q4 8 14 2z M0 0 q10 -12 14 -2 q-4 8 -14 2z" fill="${c}"/><path d="M0 0 q-7 9 -10 4 q3 -6 10 -4z M0 0 q7 9 10 4 q-3 -6 -10 -4z" fill="${c}" opacity=".8"/><path d="M0 -4 V4" stroke="#333" stroke-width="1.6"/></g>`;
function crown(cx,cy,R,cols,seed){let o='';const n=9;const B=[];for(let i=0;i<n;i++){const a=i/n*Math.PI*2+seed,d=R*(.45+((i*37)%10)/40);B.push([cx+Math.cos(a)*d*1.15,cy+Math.sin(a)*d*.8,R*(.42+((i*53)%10)/50)])}B.push([cx,cy,R*.62]);
 o+=B.map(([x,y,r])=>`<circle cx="${x}" cy="${y+r*.12}" r="${r}" fill="${cols[0]}"/>`).join('');o+=B.map(([x,y,r])=>`<circle cx="${x-r*.12}" cy="${y-r*.08}" r="${r*.86}" fill="${cols[1]}"/>`).join('');o+=B.map(([x,y,r])=>`<circle cx="${x-r*.3}" cy="${y-r*.3}" r="${r*.45}" fill="${cols[2]}"/>`).join('');
 // Blatt-Rand
 o+=B.map(([x,y,r],i)=>[0,1,2].map(j=>{const a=(i*1.3+j*2.1);return `<ellipse cx="${x+Math.cos(a)*r*.92}" cy="${y+Math.sin(a)*r*.9}" rx="${r*.13}" ry="${r*.08}" fill="${cols[j%2?1:2]}" transform="rotate(${a*57} ${x+Math.cos(a)*r*.92} ${y+Math.sin(a)*r*.9})"/>`}).join('')).join('');return {o,B}}
// ---- Wunschbaum Runde 13: natürlich verzweigt (Zufall mit festem Samen, darum wächst immer derselbe Baum)
function rng(seed){let s=seed>>>0;return()=>{s=(s*1664525+1013904223)>>>0;return s/4294967296}}
// Ganzer Baum einmal berechnen (Stufe 10), kleinere Stufen = gleiche Form, weniger tief und kleiner
function treeModel(seed=1939){treeModel.c=treeModel.c||{};if(treeModel.c[seed])return treeModel.c[seed];
 const M=T14.model({seed,trunk:120,w:34,depth:6,n0:3,sp0:.55,sp:.5,p3:.35,up:.38,bend:.25,droop:.6});
 M.segs.forEach((s,i)=>{s.id='s'+i;let r=s;while(r.par&&r.par.par)r=r.par;s.side=s.d===0?'':(r.ex<0?'L':'R')});
 // eigener tiefer Schaukel-Ast nach links (fast waagrecht)
 const sw={x:-2,y:-74,mx:-60,my:-92,ex:-128,ey:-84,w:15,we:7,d:1,a:Math.PI,len:125,id:'sw',side:'L',kids:[]};M.segs.push(sw);
 return treeModel.c[seed]={segs:M.segs,trunk:M.trunk,sw}}

// Krone aus demselben Ast-Generator wie der Wunschbaum (für Kletterbaum und Ahorn im Winter)
function modelCrown(seed,maxD,k,tx,ty,minPx){const M=treeModel(seed);const t=M.trunk;const segs=M.segs.filter(s=>s.d>=1&&s.d<=maxD&&s.id!=='sw');const mw=minPx/k;
 const sg=segs.map(s=>({...s,w:Math.max(mw,s.w)}));
 return `<g transform="translate(${tx-t.ex*k} ${ty-t.ey*k}) scale(${k})">`+sg.slice().sort((a,b)=>a.d-b.d).map(s=>`<path d="M${s.x} ${s.y} Q${s.mx} ${s.my} ${s.ex} ${s.ey}" stroke="${s.d<=1?'#8a5a34':'#7a4c2a'}" stroke-width="${s.w}" fill="none" stroke-linecap="round"/>`).join('')+snowCaps(sg,mw)+'</g>'}
// Gemeinsamer Winter-Stil für ALLE Bäume (Kletterbaum, Ahorn, Wunschbaum): kräftige Äste, Schneekappen wie in der App
function winterBranches(seed,x0,y0,a0,len,w,maxd,minW,sp=1){const R=rng(seed);const segs=[];
 const grow=(x,y,a,l,w,d)=>{const ex=x+Math.cos(a)*l,ey=y+Math.sin(a)*l,b=(R()-.5)*.4;const mx=(x+ex)/2+Math.cos(a+1.57)*l*b*.5,my=(y+ey)/2+Math.sin(a+1.57)*l*b*.5+l*.04*d;segs.push({x,y,mx,my,ex,ey,w,d,a});if(d>=maxd)return;const n=d<1?3:R()<.65?2:3;for(let i=0;i<n;i++){let na=a+(i/(n-1)-.5)*2*(.5+R()*.3)*(d<2?sp:1)+(R()-.5)*.35;na=na*.88-1.5708*.12;grow(ex,ey,na,l*(.62+R()*.25)*(i===0?1.1:.9),Math.max(minW,w*(i===0?.75:.62)),d+1)}};
 grow(x0,y0,a0,len,w,0);
 return segs.sort((a,b)=>a.d-b.d).map(s=>`<path d="M${s.x} ${s.y} Q${s.mx} ${s.my} ${s.ex} ${s.ey}" stroke="${s.d<=1?'#8a5a34':'#7a4c2a'}" stroke-width="${s.w}" fill="none" stroke-linecap="round"/>`).join('')+snowCaps(segs,minW)}
const TDEPTH=[0,0,0,2,3,4,5,5,6,6,6],TSCALE=[0,.22,.3,.42,.55,.66,.76,.85,.93,1,1.06];
function wishTree(stage,season){stage=Math.max(1,Math.min(10,stage));const cols=PALC[season];const win=!cols;const sc=TSCALE[stage];let o='';
 o+=`<ellipse cx="0" cy="6" rx="${70+sc*110}" ry="16" fill="#000" opacity=".12"/>`;
 if(stage<=2){// Samen und Setzling wie bisher
  const hh=stage===1?34:62;o+=`<ellipse cx="0" cy="2" rx="34" ry="9" fill="#6d4c35"/><path d="M0 0 Q-3 -${hh/2} 2 -${hh}" stroke="#7b5236" stroke-width="${stage===1?4:6}" fill="none" stroke-linecap="round"/>`;
  if(stage===2)o+=`<path d="M-12 4 V-70" stroke="#c8a165" stroke-width="4"/><path d="M-12 -40 q8 -2 13 0" stroke="#8d6e4f" stroke-width="2" fill="none"/>`;
  const lv=stage===1?[[-140,18],[-40,18]]:[[-150,28],[-30,28],[-120,22],[-60,22],[-90,18]];
  o+=win?`<path d="M1 -${hh*.65} l-12 -10 M2 -${hh*.8} l10 -9" stroke="#6d4c41" stroke-width="3" stroke-linecap="round"/><ellipse cx="2" cy="-${hh+1}" rx="8" ry="3" fill="#fff"/>`:lv.map(([a,l],i)=>leaf(2,-hh*.65-i*5,a,l,cols[i%3],'#ffffff66')).join('');
  if(stage===1)o+=`<g transform="translate(52 0)"><path d="M-14 -6 h24 l-3 -18 h-18z" fill="#90a4ae"/><path d="M10 -18 l14 -8" stroke="#90a4ae" stroke-width="4"/><path d="M-12 -24 q12 -10 18 0" stroke="#78909c" stroke-width="3" fill="none"/>${[0,1,2].map(i=>`<ellipse cx="${26+i*4}" cy="${-22+i*7}" rx="1.6" ry="3" fill="#4fc3f7"/>`).join('')}</g>`;return o}
 const M=treeModel();const maxD=win?Math.min(TDEPTH[stage],6):TDEPTH[stage];const segs=M.segs.filter(s=>s.d<=maxD&&(s.id!=='sw'||stage>=8));
 const R2=rng(99);
 let g='';
 // Wurzeln
 g+=[[-1,1],[1,1],[-.5,.6],[.6,.7]].map(([d,k])=>`<path d="M${d*12} -2 q${d*20} 4 ${d*44*k} 10" stroke="${BARK}" stroke-width="${7*k}" fill="none" stroke-linecap="round"/>`).join('');
 // Äste (dicke zuerst), Dicke nach Leonardo-Regel
 const tipW=s=>s.kids.some(k=>k.d<=maxD)?s.we:Math.max(1.5,s.w*.3);
 g+=segs.slice().sort((a,b)=>a.d-b.d).map(s=>T14.limb({...s,we:tipW(s)},BARK,s.d===0)).join('')+segs.filter(s=>s.d<=2).map(s=>T14.limbShade({...s,we:tipW(s)},BARKD)).join('');
 // Rinde: Licht-Kante und Rillen am Stamm
 g+=`<path d="M-4 -30 q-3 -10 0 -20 M-7 -95 q3 -8 0 -16" stroke="${BARKD}" stroke-width="2.5" fill="none" stroke-linecap="round"/>`;
 // Astloch, ab 6 mit Eichhörnchen
 if(stage>=4){g+=`<g transform="translate(4 -62)"><ellipse rx="8" ry="11" fill="#3e2716"/><ellipse rx="5" ry="7.5" fill="#1b100a"/>${stage>=6&&!win?`<g><path d="M-6 -6 l-3 -8 l6 4 M6 -6 l3 -8 l-6 4" fill="#a0522d" stroke="#a0522d" stroke-width="2"/><ellipse cy="-1" rx="8" ry="6" fill="#b5651d"/><circle cx="-3" cy="-2" r="1.6" fill="#222"/><circle cx="3" cy="-2" r="1.6" fill="#222"/><ellipse cy="2" rx="1.8" ry="1.2" fill="#5d3a22"/></g>`:''}</g>`}
 const tips=segs.filter(s=>s.d===maxD||(s.d>=maxD-1&&s.kids.every(k=>k.d>maxD)));
 if(win){// gleicher Schnee-Stil wie Kletterbaum und Ahorn
  g+=snowCaps(segs.filter(s=>s.id!=='sw'),5.5)+(stage>=8?`<path d="M${pt(M.sw,.3).x} ${pt(M.sw,.3).y-7} Q${M.sw.mx} ${M.sw.my-10} ${pt(M.sw,.9).x} ${pt(M.sw,.9).y-6}" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/>`:'')}
 else{// Laub: Büschel an den Spitzen und Gabeln -> Krone folgt den Ästen, nicht rund
  const keep=new Set(segs.filter(s=>s.id!=='sw'));const sub={segs:[...keep].map(s=>s)};
  const clone=new Map();sub.segs=sub.segs.map(s=>{const c={...s};clone.set(s,c);return c});sub.segs.forEach(c=>{c.kids=c.kids.filter(k=>keep.has(k)).map(k=>clone.get(k))});
  const dd=Math.max(1,Math.min(2,maxD-1));const CL=T14.clumpsOf(sub,dd,maxD<=3?34:62,maxD<=3?60:118);
  g+=T14.canopy(CL,cols,stage*7+3);
  const L=CL.map(c=>[c.x,c.y,c.r]);
  if(season==='herbst')g+=[...Array(14)].map((_,i)=>{const x=-150+i*22+((i*7)%10);return `<ellipse cx="${x}" cy="${8+(i%3)*4}" rx="6" ry="3" fill="${['#d9661f','#f6b545','#ef8b2c'][i%3]}" transform="rotate(${i*40} ${x} 8)"/>`}).join('');
  // Blüten ab 5, viele ab 6 (Frühling rosa, Sommer weiss)
  if(stage>=5&&season!=='herbst'){const R3=rng(5);const bl=[];L.forEach(([x,y,r])=>{const n=season==='fruehling'?(stage===5?1:2):1;for(let j=0;j<n;j++)bl.push([x+(R3()-.5)*r*1.1,y+(R3()-.5)*r*1.1])});g+=bl.slice(0,stage===5?8:44).map(([x,y])=>`<circle cx="${x}" cy="${y}" r="${season==='fruehling'?10:8}" fill="${season==='fruehling'?'#FF9EC8':'#ffffff'}"/>`).join('')}
  // Früchte: 9 grün, 10 golden (an Astspitzen hängend)
  if(stage>=9){const RF=rng(11);const fr=L.slice().sort((p,q)=>p[0]-q[0]).filter((_,i)=>i%2===0).slice(0,10).map(c=>({ex:c[0]+(RF()-.5)*c[2]*.9,ey:c[1]+(RF()-.1)*c[2]*.6}));g+=fr.map(s=>{const x=s.ex,y=s.ey+10;return stage===10?`<path d="M${x} ${y-16} v6" stroke="#6b4224" stroke-width="3"/><circle cx="${x}" cy="${y}" r="12" fill="#FFC83D"/><circle cx="${x-4}" cy="${y-4}" r="3.5" fill="#fff6c8"/>`:`<path d="M${x} ${y-14} v5" stroke="#6b4224" stroke-width="3"/><circle cx="${x}" cy="${y}" r="9" fill="#a5d64c"/>`}).join('')}
 }
 // Vogelnest ab 7: in einer Gabel rechts (Ende eines Asts 2. Ordnung)
 if(stage>=7){const nb=M.segs.filter(s=>s.d===2&&s.side==='R').sort((a,b)=>Math.abs(Math.cos(b.a))-Math.abs(Math.cos(a.a)))[0];if(nb){const x=nb.ex,y=nb.ey;g+=`<g transform="translate(${x} ${y-4})"><ellipse cy="4" rx="17" ry="7" fill="#8d6e4f"/><path d="M-17 2 q17 9 34 0 M-14 6 q14 7 28 0" stroke="#6d4c41" stroke-width="2" fill="none"/>${win?'<ellipse cy="-1" rx="13" ry="3" fill="#fff"/>':[[-7,'#29b6f6'],[8,'#ff7043']].map(([bx,c])=>`<g transform="translate(${bx} -3)"><ellipse rx="7" ry="6" fill="${c}"/><circle cx="${bx<0?-3:3}" cy="-2" r="1.4" fill="#222"/><path d="M${bx<0?-7:7} -1 l${bx<0?-5:5} 1 l${bx<0?5:-5} 2z" fill="#ffb300"/></g>`).join('')}</g>`}}
 // Schaukel ab 8: Seile hängen am Schaukel-Ast
 if(stage>=8){const a=pt(M.sw,.5),b=pt(M.sw,.85);g+=`<path d="M${a.x} ${a.y+3} L${a.x} -22 M${b.x} ${b.y+3} L${b.x} -22" stroke="#8d6e4f" stroke-width="2.2"/><rect x="${b.x-6}" y="-26" width="${a.x-b.x+12}" height="8" rx="3" fill="#a1704a" stroke="#6d4c41" stroke-width="2"/>${win?`<rect x="${b.x-6}" y="-29" width="${a.x-b.x+12}" height="4" rx="2" fill="#fff"/>`:''}`}
 if(stage>=10&&!win)g=g+spark(-120,-300,1)+spark(130,-260,.8)+spark(10,-350,1.1)+spark(-60,-150,.7);
 // Grösse je Stufe: ganzer Baum ~ 350 hoch bei Stufe 10
 return o+`<g transform="scale(${sc*.71})">${g}</g>`}
// Runde 13: aufgeräumte Garten-Pläne mit klaren Bereichen und Weg
const dep=y=>.5+.5*Math.max(0,Math.min(1,(y-238)/(505-238)));
const L1=(z,inner)=>[Math.round(z),`<defs>${DEFS()}</defs>${inner}`.replace(/id="(\w+)"/g,'id="q13$1"').replace(/url\(#(\w+)\)/g,'url(#q13$1)')];
const bub=(k,x,y,s)=>`<g transform="translate(${x-28*s} ${y}) scale(${s})">${bubble(k,0)}</g>`;
const PH=k=>(k==='sonnenblume'?150:96);
// Hochbeet aus Holz, alle gleich gross, leicht von oben gesehen
const box=(x,y,k,st)=>{const s=dep(y)*.78;return L1(y,`<g transform="translate(${x} ${y}) scale(${s})"><path d="M-46 0 h92 v-22 h-92z" fill="#a1704a"/><path d="M-46 -11 h92" stroke="#7b5236" stroke-width="2"/><path d="M-46 -22 L-38 -36 H38 L46 -22Z" fill="#8d6e4f"/><path d="M-40 -24 L-34 -33 H34 L40 -24Z" fill="#6d4c35"/>${[-46,46].map(px=>`<rect x="${px-3}" y="-24" width="6" height="25" fill="#7b5236"/>`).join('')}<g transform="translate(0 -28) scale(.85)">${plant(k,st,true)}</g></g>`+(st===5?bub(k,x,y-(28+PH(k)*.85)*s-8*s,s*1.25):''))};
const stones=(pts)=>pts.map(([x,y],i)=>{const s=dep(y);return L1(y-2,`<ellipse cx="${x}" cy="${y}" rx="${24*s}" ry="${9*s}" fill="#d7ccc8" stroke="#a1887f" stroke-width="1.5"/><ellipse cx="${x-4*s}" cy="${y-2*s}" rx="${12*s}" ry="${4*s}" fill="#efebe9"/>`)});
const pathPts=(x0,y0,x1,y1,cx,cy,n)=>[...Array(n)].map((_,i)=>{const t=(i+.5)/n;return [(1-t)*(1-t)*x0+2*t*(1-t)*cx+t*t*x1,(1-t)*(1-t)*y0+2*t*(1-t)*cy+t*t*y1]});
const fenceL=(x1,y1,x2,y2,n)=>{const s=dep((y1+y2)/2)*.8;let f=`<path d="M${x1} ${y1-12*s} L${x2} ${y2-12*s} M${x1} ${y1-24*s} L${x2} ${y2-24*s}" stroke="#d7b48a" stroke-width="${3.5*s}"/>`;for(let i=0;i<=n;i++){const t=i/n,x=x1+(x2-x1)*t,y=y1+(y2-y1)*t;f+=`<path d="M${x-3.5*s} ${y} V${y-30*s} l${3.5*s} ${-5*s} l${3.5*s} ${5*s} V${y}Z" fill="#f3e0c3" stroke="#c9a77c" stroke-width="1"/>`}return f};
const teich=(cx,cy,rx,ry)=>L1(cy-ry,`<path d="M${cx-rx} ${cy} C${cx-rx} ${cy-ry*1.3} ${cx+rx*.3} ${cy-ry*1.4} ${cx+rx} ${cy-ry*.3} C${cx+rx*1.1} ${cy+ry*.9} ${cx-rx*.4} ${cy+ry*1.3} ${cx-rx} ${cy}Z" fill="#9e9e9e" transform="translate(0 5)"/><path d="M${cx-rx} ${cy} C${cx-rx} ${cy-ry*1.3} ${cx+rx*.3} ${cy-ry*1.4} ${cx+rx} ${cy-ry*.3} C${cx+rx*1.1} ${cy+ry*.9} ${cx-rx*.4} ${cy+ry*1.3} ${cx-rx} ${cy}Z" fill="#4fb3e8"/><ellipse cx="${cx-rx*.2}" cy="${cy-ry*.35}" rx="${rx*.45}" ry="${ry*.22}" fill="#8fd6f7" opacity=".7"/>${[0,9,18].map(d=>`<path d="M${cx-rx*.9+d} ${cy-ry*.2} q-4 -30 2 -44" stroke="#689f38" stroke-width="3" fill="none"/><ellipse cx="${cx-rx*.9+d+2}" cy="${cy-ry*.2-38}" rx="3" ry="9" fill="#795548"/>`).join('')}`);
const seerose=(x,y,st)=>{const s=dep(y)*.6;return L1(y+1,`<g transform="translate(${x} ${y}) scale(${s})">${plant('seerose',st,true)}</g>`+(st===5?bub('seerose',x,y-70*s,s*1.4):''))};
const hoehle=(x,y,s)=>L1(y,`<g transform="translate(${x} ${y}) scale(${s})"><path d="M-74 0 Q-64 -74 0 -82 Q64 -74 74 0Z" fill="#8d8d8d"/><path d="M-74 0 Q-64 -74 0 -82 Q-34 -52 -44 0Z" fill="#a5a5a5"/><path d="M-26 0 Q-24 -42 0 -44 Q24 -42 26 0Z" fill="#3a3a3a"/><path d="M-60 -20 q10 -6 18 0 M30 -52 q10 -6 18 0" stroke="#6d6d6d" stroke-width="3" fill="none"/><path d="M-70 0 q-6 -16 6 -20 q6 -12 16 -2" fill="#7cb342"/><path d="M70 0 q8 -14 -4 -22 q-8 -8 -14 4" fill="#7cb342"/></g>`);
const stein=(x,y,s)=>L1(y,`<g transform="translate(${x} ${y}) scale(${s})"><ellipse cy="2" rx="50" ry="9" fill="#000" opacity=".12"/><path d="M-46 0 Q-44 -26 -10 -30 Q38 -30 46 0Z" fill="#cfc6b8"/><path d="M-38 -10 Q-20 -24 10 -24" stroke="#fff" stroke-width="4" fill="none" opacity=".7"/></g>`);
const wiese=(x,y,w)=>L1(y,`<ellipse cx="${x}" cy="${y}" rx="${w/2}" ry="${w*.1}" fill="#9ccc65"/>`+[...Array(16)].map((_,i)=>{const fx=x-w*.44+(i*37%100)/100*w*.88,fy=y-w*.06+(i*53%100)/100*w*.12,c=['#f48fb1','#fff176','#ce93d8','#ffffff','#ffab91'][i%5];return `<path d="M${fx} ${fy} v-14" stroke="#558b2f" stroke-width="2"/><g transform="translate(${fx} ${fy-16}) scale(.9)">${[0,72,144,216,288].map(r=>`<ellipse rx="3" ry="5" cy="-4" fill="${c}" transform="rotate(${r})"/>`).join('')}<circle r="2.4" fill="#ffb300"/></g>`}).join(''));
const baum=(x,y,st,s0)=>{const s=dep(y)*(s0||.95);return L1(y,`<g transform="translate(${x} ${y}) scale(${s})">${wishTree(st,BSEA)}</g>`)};
const huegel=(x,y,w)=>L1(y-30,`<ellipse cx="${x}" cy="${y}" rx="${w/2}" ry="${w*.13}" fill="#6fa83a"/><ellipse cx="${x-w*.1}" cy="${y-w*.03}" rx="${w*.3}" ry="${w*.06}" fill="#9ccc65"/>`);

// Runde 15: mehr Leben im Garten
const tuft=(x,y)=>{const s=dep(y);return L1(y,`<path d="M${x-7*s} ${y} q${2*s} ${-12*s} ${4*s} ${-14*s} M${x} ${y} q0 ${-14*s} ${1*s} ${-18*s} M${x+7*s} ${y} q${-2*s} ${-12*s} ${-4*s} ${-14*s}" stroke="#5f9e3a" stroke-width="${2.6*s}" fill="none" stroke-linecap="round"/>`)};
const laterne=(x,y)=>{const s=dep(y)*.9;return L1(y,`<g transform="translate(${x} ${y}) scale(${s})"><ellipse rx="10" ry="3" fill="#000" opacity=".15"/><rect x="-2.5" y="-46" width="5" height="46" fill="#6d4c41"/><path d="M-10 -46 h20 l-3 -18 h-14z" fill="#ffe082" stroke="#6d4c41" stroke-width="2.5"/><path d="M-12 -64 h24 l-12 -9z" fill="#6d4c41"/><circle cy="-55" r="16" fill="#fff59d" opacity=".25"/></g>`)};
const steg=(x,y,len)=>{const s=dep(y);return L1(y+2,`<g transform="translate(${x} ${y}) scale(${s})">${[0,1,2,3,4].map(i=>`<rect x="${i*len/5}" y="-8" width="${len/5-3}" height="16" rx="2" fill="${i%2?'#b07d52':'#a1704a'}"/>`).join('')}<path d="M0 8 h${len}" stroke="#6d4c41" stroke-width="3"/><rect x="${len-6}" y="-2" width="6" height="26" fill="#6d4c41"/><rect x="${len*.45}" y="-2" width="6" height="22" fill="#6d4c41"/></g>`)};
const pilze=(x,y)=>{const s=dep(y);return L1(y+1,[[0,0,1],[14,4,.7],[-12,5,.6]].map(([dx,dy,k])=>`<g transform="translate(${x+dx*s} ${y+dy*s}) scale(${s*k})"><rect x="-3" y="-12" width="6" height="12" rx="2" fill="#fff3e0"/><path d="M-11 -11 Q0 -26 11 -11z" fill="#e53935"/><circle cx="-4" cy="-16" r="2" fill="#fff"/><circle cx="4" cy="-14" r="1.6" fill="#fff"/></g>`).join(''))};
const kristalle=(x,y)=>{const s=dep(y);return L1(y+1,`<g transform="translate(${x} ${y}) scale(${s})"><circle cy="-10" r="20" fill="#b39ddb" opacity=".25"/><path d="M-8 0 l3 -22 l5 22z" fill="#9575cd"/><path d="M0 0 l4 -30 l6 30z" fill="#b39ddb"/><path d="M8 0 l4 -16 l4 16z" fill="#7e57c2"/></g>`)};
const bank=(x,y)=>{const s=dep(y)*.9;return L1(y,`<g transform="translate(${x} ${y}) scale(${s})"><ellipse cy="2" rx="40" ry="6" fill="#000" opacity=".12"/><rect x="-34" y="-18" width="6" height="18" fill="#6d4c41"/><rect x="28" y="-18" width="6" height="18" fill="#6d4c41"/><rect x="-40" y="-22" width="80" height="7" rx="2" fill="#a1704a"/><rect x="-40" y="-40" width="80" height="6" rx="2" fill="#b07d52"/><rect x="-40" y="-31" width="80" height="6" rx="2" fill="#a1704a"/></g>`)};
const falter=(x,y,c)=>[998,`<g transform="translate(${x} ${y})"><ellipse cx="-5" cy="-2" rx="6" ry="4" fill="${c}" transform="rotate(-25 -5 -2)"/><ellipse cx="5" cy="-2" rx="6" ry="4" fill="${c}" transform="rotate(25 5 -2)"/><ellipse cx="-4" cy="3" rx="4" ry="3" fill="${c}" opacity=".8"/><ellipse cx="4" cy="3" rx="4" ry="3" fill="${c}" opacity=".8"/><path d="M0 -4 v9" stroke="#4e342e" stroke-width="1.6"/></g>`];
const blumenrand=(x0,x1,y)=>L1(y+3,[...Array(Math.round((x1-x0)/14))].map((_,i)=>{const x=x0+i*14+(i%2)*4,s=dep(y),c=['#f48fb1','#fff176','#ce93d8','#ffffff','#ffab91'][i%5];return `<path d="M${x} ${y+6*s} v${-8*s}" stroke="#558b2f" stroke-width="${1.6*s}"/><circle cx="${x}" cy="${y-3*s}" r="${3.6*s}" fill="${c}"/><circle cx="${x}" cy="${y-3*s}" r="${1.3*s}" fill="#ffb300"/>`}).join(''));
const schatten=(x,y,rx)=>L1(y-40,`<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${rx*.18}" fill="#2e5d1f" opacity=".18"/>`);
const BEETE=[['sonne',5],['kuerbis',4],['edelweiss',3],['palme',4],['eiche',4],['kristall',2]];
// Kletterbaum im Winter: gleicher Stil, gleicher Ast-Generator wie der Wunschbaum (Stamm + Kletter-Ast bleiben)
// Kletterbaum neu: gleicher Zeichner wie Wunschbaum, Stamm bei x150, Kletter-Ast bleibt (166,196 -> 286,172)
function kletter14(sea){const cols=PALC[sea];const win=!cols;const M=T14.model({seed:289,trunk:150,w:62,depth:5,n0:3,sp0:.55,sp:.5,p3:.35,up:.38,bend:.25,droop:.6});
 const k=.55;let g='';const segs=M.segs.slice().sort((a,b)=>a.d-b.d);const tipW=s=>s.kids.length?s.we:Math.max(2,s.w*.3);
 g+=[[-1,1],[1,1],[-.5,.6],[.6,.7]].map(([d,kk])=>`<path d="M${d*18} -2 q${d*26} 4 ${d*60*kk} 12" stroke="${BARK}" stroke-width="${10*kk}" fill="none" stroke-linecap="round"/>`).join('');
 g+=segs.map(s=>T14.limb({...s,we:tipW(s)},BARK,s.d===0)).join('')+segs.filter(s=>s.d<=2).map(s=>T14.limbShade({...s,we:tipW(s)},BARKD)).join('');
 g+=`<path d="M-8 -50 q-4 -14 0 -28 M10 -120 q4 -10 0 -22" stroke="${BARKD}" stroke-width="3.5" fill="none" stroke-linecap="round"/>`;
 // Kletter-Ast (in App-Koordinaten zurückgerechnet)
 const ax=(x)=>(x-150)/k,ay=y=>(y-338)/k;const ca={x:ax(158),y:ay(204),mx:ax(215),my:ay(188),ex:ax(290),ey:ay(176),w:26,we:14,d:1,a:-.2};
 g+=T14.limb(ca,BARK)+T14.limbShade(ca,BARKD);
 if(win){g+=snowCaps(M.segs,6)+`<path d="M${ax(236)} ${ay(176)} q${30/k} ${-10/k} ${52/k} ${-6/k}" stroke="#fff" stroke-width="${8/k}" stroke-linecap="round" fill="none"/>`}
 else{const CL=T14.clumpsOf(M,2,70,125);g+=T14.canopy(CL,cols,289);
  const fr=sea==='herbst'?'#d84a35':sea==='fruehling'?'#FF9EC8':'#e53935';const R=rng(4);
  g+=CL.slice(0,9).map(c=>{const x=c.x+(R()-.5)*c.r,y=c.y+(R()-.2)*c.r*.6;return `<circle cx="${x}" cy="${y}" r="${sea==='fruehling'?13:11}" fill="${fr}"/>${sea==='fruehling'?'':`<circle cx="${x-3.5}" cy="${y-3.5}" r="3.2" fill="#fff" opacity=".6"/>`}`}).join('')}
 return `<g transform="translate(150 338) scale(${k})">${g}</g>`}

// Runde 16: Plan A je Jahreszeit + Extras + Deko-Plätze
const GRD16={sommer:'#8FC060',herbst:'#b3b25c',winter:'#eef3f8',fruehling:'#9ccc65'};
const pathD=(d,s)=>d;
const teichS=(cx,cy,rx,ry,sea)=>{if(sea!=='winter')return teich(cx,cy,rx,ry);const P=`M${cx-rx} ${cy} C${cx-rx} ${cy-ry*1.3} ${cx+rx*.3} ${cy-ry*1.4} ${cx+rx} ${cy-ry*.3} C${cx+rx*1.1} ${cy+ry*.9} ${cx-rx*.4} ${cy+ry*1.3} ${cx-rx} ${cy}Z`;
 return L1(cy-ry,`<path d="${P}" fill="#fff" transform="translate(0 5)"/><path d="${P}" fill="#cde9f7"/><path d="M${cx-rx*.5} ${cy-ry*.3} l30 6 l22 -8 M${cx+rx*.1} ${cy+ry*.3} l26 -4 l18 8 M${cx-rx*.2} ${cy+ry*.1} q40 -10 80 4" stroke="#fff" stroke-width="2" fill="none" opacity=".9"/><ellipse cx="${cx-rx*.25}" cy="${cy-ry*.35}" rx="${rx*.4}" ry="${ry*.2}" fill="#fff" opacity=".55"/>${[0,9,18].map(d=>`<path d="M${cx-rx*.9+d} ${cy-ry*.2} q-4 -30 2 -44" stroke="#9e8c6c" stroke-width="3" fill="none"/><ellipse cx="${cx-rx*.9+d+2}" cy="${cy-ry*.2-38}" rx="3" ry="9" fill="#795548"/><ellipse cx="${cx-rx*.9+d+2}" cy="${cy-ry*.2-47}" rx="3.5" ry="2" fill="#fff"/>`).join('')}`)};
const huegelS=(x,y,w,sea)=>sea==='winter'?L1(y-30,`<ellipse cx="${x}" cy="${y}" rx="${w/2}" ry="${w*.13}" fill="#dfe9f2"/><ellipse cx="${x-w*.1}" cy="${y-w*.03}" rx="${w*.3}" ry="${w*.06}" fill="#fff"/>`):sea==='herbst'?L1(y-30,`<ellipse cx="${x}" cy="${y}" rx="${w/2}" ry="${w*.13}" fill="#9a9a46"/><ellipse cx="${x-w*.1}" cy="${y-w*.03}" rx="${w*.3}" ry="${w*.06}" fill="#c2b762"/>`):huegel(x,y,w);
const wieseS=(x,y,w,sea)=>{if(sea==='sommer'||sea==='fruehling')return wiese(x,y,w);
 if(sea==='winter')return L1(y,`<ellipse cx="${x}" cy="${y}" rx="${w/2}" ry="${w*.12}" fill="#fff"/>`+[...Array(9)].map((_,i)=>{const fx=x-w*.4+i*w*.1;return `<path d="M${fx} ${y} v-12 M${fx} ${y-8} l-4 -4 M${fx} ${y-10} l4 -5" stroke="#8d7b5a" stroke-width="2" fill="none"/><circle cx="${fx}" cy="${y-13}" r="2.2" fill="#fff"/>`}).join(''));
 return L1(y,`<ellipse cx="${x}" cy="${y}" rx="${w/2}" ry="${w*.1}" fill="#a3a24a"/>`+[...Array(12)].map((_,i)=>{const fx=x-w*.44+(i*37%100)/100*w*.88,fy=y-w*.05+(i*53%100)/100*w*.1,c=['#ff9800','#ffc107','#e65100','#8d6e63'][i%4];return `<path d="M${fx} ${fy} v-12" stroke="#7c6f2a" stroke-width="2"/><circle cx="${fx}" cy="${fy-14}" r="4" fill="${c}"/><circle cx="${fx}" cy="${fy-14}" r="1.6" fill="#5d4037"/>`}).join(''))};
const schneeKappe=(x,y)=>{const s=dep(y)*.78;return L1(y+.5,`<g transform="translate(${x} ${y}) scale(${s})"><path d="M-48 -22 Q-44 -30 -36 -32 H36 Q44 -30 48 -22 Q30 -26 0 -25 Q-30 -26 -48 -22Z" fill="#fff"/><path d="M-46 -10 q6 -3 12 0 M20 -12 q8 -3 14 0" stroke="#fff" stroke-width="4" stroke-linecap="round"/></g>`)};
const laub=(x,y)=>{const s=dep(y);return L1(y,`<g transform="translate(${x} ${y}) scale(${s})"><ellipse cy="0" rx="34" ry="9" fill="#000" opacity=".1"/>${[...Array(22)].map((_,i)=>{const a=i*2.4,r=(i%7)*4,X=Math.cos(a)*r*1.3,Y=-6-Math.abs(Math.sin(a))*r*.5-(22-i)*.4;return `<ellipse cx="${X}" cy="${Y}" rx="7" ry="4" fill="${['#e65100','#ff9800','#ffc107','#bf360c','#f57c00'][i%5]}" transform="rotate(${i*37} ${X} ${Y})"/>`}).join('')}</g>`)};
const kuerbisD=(x,y,k)=>{const s=dep(y)*(k||1);return L1(y,`<g transform="translate(${x} ${y}) scale(${s})"><ellipse cy="1" rx="16" ry="4" fill="#000" opacity=".12"/><ellipse cx="-7" cy="-10" rx="9" ry="11" fill="#ef6c00"/><ellipse cx="7" cy="-10" rx="9" ry="11" fill="#ef6c00"/><ellipse cy="-10" rx="9" ry="12" fill="#fb8c00"/><path d="M0 -21 q2 -6 6 -7" stroke="#558b2f" stroke-width="3" fill="none"/></g>`)};
const vogelscheuche=(x,y)=>{const s=dep(y);return L1(y,`<g transform="translate(${x} ${y}) scale(${s})"><path d="M0 0 V-70 M-28 -52 H28" stroke="#8d6e4f" stroke-width="5"/><circle cy="-80" r="13" fill="#ffe0b2"/><path d="M-20 -86 L0 -108 L20 -86Z" fill="#6d4c41"/><path d="M-18 -60 h36 l-6 32 h-24z" fill="#c62828"/><path d="M-4 -80 h1 M4 -80 h1" stroke="#333" stroke-width="3" stroke-linecap="round"/><path d="M-5 -74 q5 4 10 0" stroke="#333" stroke-width="2" fill="none"/></g>`)};
const drachen=(x,y)=>[997,`<g transform="translate(${x} ${y}) rotate(-12)"><path d="M0 -30 L20 0 L0 34 L-20 0Z" fill="#e53935"/><path d="M0 -30 L0 34 M-20 0 H20" stroke="#ffcdd2" stroke-width="2"/><path d="M0 34 q10 20 -4 40 q-12 20 4 40" stroke="#5d4037" stroke-width="1.6" fill="none"/>${[0,1,2].map(i=>`<path d="M${(i%2?6:-6)} ${50+i*24} l${i%2?8:-8} -4 l0 8z" fill="${['#ffeb3b','#42a5f5','#66bb6a'][i]}"/>`).join('')}<path d="M0 34 Q80 120 140 220" stroke="#5d4037" stroke-width="1" fill="none" opacity=".6"/></g>`];
const igelhaus=(x,y)=>{const s=dep(y);return L1(y,`<g transform="translate(${x} ${y}) scale(${s})"><path d="M-26 0 Q-24 -30 0 -32 Q24 -30 26 0Z" fill="#8d6e4f"/>${[...Array(8)].map((_,i)=>`<path d="M${-22+i*6} ${-6-i%3*6} l10 -3" stroke="#6d4c41" stroke-width="3"/>`).join('')}<path d="M-8 0 Q-8 -12 0 -12 Q8 -12 8 0Z" fill="#3e2723"/>${[...Array(6)].map((_,i)=>`<ellipse cx="${-18+i*7}" cy="${-26+(i%2)*4}" rx="5" ry="3" fill="${['#ff9800','#e65100','#ffc107'][i%3]}"/>`).join('')}</g>`)};
const apfelkorb=(x,y)=>{const s=dep(y);return L1(y,`<g transform="translate(${x} ${y}) scale(${s})"><path d="M-18 0 L-22 -18 H22 L18 0Z" fill="#a1704a"/><path d="M-22 -18 Q0 -42 22 -18" stroke="#8d6e4f" stroke-width="3" fill="none"/>${[-12,-4,4,12,-8,8].map((dx,i)=>`<circle cx="${dx}" cy="${i<4?-20:-27}" r="6" fill="#e53935"/>`).join('')}</g>`)};
const schneemann=(x,y)=>{const s=dep(y);return L1(y,`<g transform="translate(${x} ${y}) scale(${s})"><ellipse cy="2" rx="26" ry="6" fill="#000" opacity=".1"/><circle cy="-18" r="20" fill="#fff" stroke="#dde6ee" stroke-width="2"/><circle cy="-48" r="14" fill="#fff" stroke="#dde6ee" stroke-width="2"/><path d="M-11 -58 h22 v-4 h-4 v-14 h-14 v14 h-4z" fill="#37474f"/><path d="M0 -48 l12 3 l-12 2z" fill="#ff7043"/><circle cx="-5" cy="-52" r="1.8" fill="#222"/><circle cx="5" cy="-52" r="1.8" fill="#222"/><path d="M-12 -38 q12 6 24 0 l-2 6 q-10 4 -20 0z" fill="#e53935"/><path d="M-18 -26 l-20 -14 M18 -26 l20 -14" stroke="#6d4c41" stroke-width="3"/></g>`)};
const iglu=(x,y)=>{const s=dep(y)*.9;return L1(y,`<g transform="translate(${x} ${y}) scale(${s})"><path d="M-46 0 Q-44 -44 0 -46 Q44 -44 46 0Z" fill="#f5fbff" stroke="#cfe0ec" stroke-width="2"/><path d="M-44 -14 H44 M-38 -28 H38 M-26 -40 H26 M-20 0 v-14 M10 0 v-14 M-6 -14 v-14 M24 -14 v-14 M-14 -28 v-12 M12 -28 v-12" stroke="#cfe0ec" stroke-width="2"/><path d="M-14 0 Q-14 -20 0 -20 Q14 -20 14 0Z" fill="#7aa0b8"/></g>`)};
const schlitten=(x,y)=>{const s=dep(y);return L1(y,`<g transform="translate(${x} ${y}) scale(${s})"><path d="M-80 -40 Q-20 -10 40 4" stroke="#dfe9f2" stroke-width="8" fill="none"/><path d="M-80 -36 Q-20 -6 40 8" stroke="#fff" stroke-width="3" fill="none"/><g transform="translate(40 0)"><path d="M-22 0 h40 q8 0 8 -6" stroke="#6d4c41" stroke-width="3" fill="none"/><rect x="-20" y="-12" width="34" height="7" rx="2" fill="#c62828"/><path d="M-16 -5 v5 M8 -5 v5" stroke="#6d4c41" stroke-width="3"/></g></g>`)};
const futterhaus=(x,y)=>{const s=dep(y);return L1(y,`<g transform="translate(${x} ${y}) scale(${s})"><rect x="-3" y="-60" width="6" height="60" fill="#6d4c41"/><path d="M-22 -60 h44 v-16 h-44z" fill="#a1704a"/><path d="M-28 -76 L0 -94 L28 -76Z" fill="#8d6e4f"/><path d="M-28 -76 L0 -94 L28 -76" stroke="#fff" stroke-width="5" fill="none"/><circle cx="-8" cy="-66" r="3" fill="#ffca28"/><circle cx="6" cy="-66" r="3" fill="#ffca28"/><g transform="translate(14 -82)"><ellipse rx="7" ry="6" fill="#e53935"/><circle cx="3" cy="-2" r="1.2" fill="#222"/><path d="M7 -1 l4 1 l-4 1z" fill="#ffb300"/></g></g>`)};
const spuren=(pts)=>L1(300,pts.map(([x,y],i)=>`<ellipse cx="${x+(i%2?5:-5)}" cy="${y}" rx="${3*dep(y)}" ry="${2*dep(y)}" fill="#c9d6e2"/>`).join(''));
const eiszapfen=(x,y)=>L1(y+1,[...Array(7)].map((_,i)=>`<path d="M${x-30+i*10} ${y-44+Math.abs(3-i)*5} l3 ${10+(i%3)*4} l3 ${-10-(i%3)*4}z" fill="#e1f5fe" stroke="#b3e5fc"/>`).join(''));
const flocken=()=>[996,[...Array(40)].map((_,i)=>`<circle cx="${(i*97)%1000}" cy="${250+(i*53)%260}" r="${1.5+(i%3)}" fill="#fff" opacity=".85"/>`).join('')];
const DK=[
 s=>`<rect x="-3" y="-56" width="6" height="56" fill="#6d4c41"/><path d="M-20 -56 h40 v-16 h-40z" fill="#a1704a"/><path d="M-26 -72 L0 -90 L26 -72Z" fill="#c62828"/><circle cy="-64" r="5" fill="#3e2723"/>`,
 s=>`<rect x="-2.5" y="-60" width="5" height="60" fill="#90a4ae"/><g transform="translate(0 -62)">${['#e53935','#fdd835','#43a047','#1e88e5'].map((c,i)=>`<path d="M0 0 L${[18,0,-18,0][i]} ${[-6,-18,6,18][i]} L${[10,-6,-10,6][i]} ${[6,-10,-6,10][i]}Z" fill="${c}"/>`).join('')}<circle r="3" fill="#fff"/></g>`,
 s=>`<path d="M-14 0 L-18 -22 H18 L14 0Z" fill="#d07a4a"/><rect x="-20" y="-26" width="40" height="6" rx="2" fill="#b8643a"/>${[-10,0,10,-5,5].map((dx,i)=>`<path d="M${dx} -26 v${-10-i%2*6}" stroke="#558b2f" stroke-width="2"/><circle cx="${dx}" cy="${-38-i%2*6}" r="5" fill="${['#f48fb1','#fff176','#ce93d8','#ffab91','#fff'][i]}"/>`).join('')}`,
 s=>`<ellipse cy="-4" rx="26" ry="8" fill="#b0bec5"/><path d="M-26 -4 v-10 h52 v10" fill="#cfd8dc"/><ellipse cy="-14" rx="24" ry="6" fill="#4fb3e8"/><rect x="-3" y="-36" width="6" height="22" fill="#b0bec5"/><path d="M0 -36 q-10 -6 -16 10 M0 -36 q10 -6 16 10" stroke="#81d4fa" stroke-width="3" fill="none"/>`,
 s=>`<rect x="-2" y="-70" width="4" height="70" fill="#8d6e4f"/><path d="M2 -68 L34 -58 L2 -48Z" fill="#7e57c2"/><circle cy="-71" r="3.5" fill="#ffca28"/>`,
 s=>`<rect x="-16" y="-14" width="32" height="14" fill="#bdbdbd"/><rect x="-19" y="-18" width="38" height="5" fill="#9e9e9e"/><circle cy="-32" r="12" fill="#9e9e9e"/><path d="M-10 -40 l-3 -10 l8 6 M10 -40 l3 -10 l-8 6" fill="#9e9e9e"/><circle cx="-4" cy="-33" r="1.6" fill="#616161"/><circle cx="4" cy="-33" r="1.6" fill="#616161"/>`,
 s=>`<rect x="-8" y="-20" width="16" height="20" fill="#a1887f"/><circle cy="-34" r="15" fill="#80deea" opacity=".9"/><ellipse cx="-5" cy="-39" rx="4" ry="6" fill="#fff" opacity=".6"/>`,
 s=>`<rect x="-12" y="-8" width="24" height="8" fill="#9e9e9e"/><rect x="-5" y="-26" width="10" height="18" fill="#bdbdbd"/><path d="M-14 -26 h28 v-12 h-28z" fill="#9e9e9e"/><rect x="-6" y="-36" width="12" height="9" fill="#ffe082"/><path d="M-18 -38 L0 -50 L18 -38Z" fill="#757575"/>`];


const daisy=(x,y,c,s=1)=>`<g transform="translate(${x} ${y}) scale(${s})"><path d="M0 0 V-12" stroke="#4e8f2f" stroke-width="1.6"/><path d="M0 -6 q-5 -2 -6 -6 q4 0 6 4" fill="#5fa140"/>${[0,72,144,216,288].map(a=>`<ellipse cx="0" cy="-17" rx="2.6" ry="4.2" fill="${c}" transform="rotate(${a} 0 -13)"/>`).join('')}<circle cy="-13" r="2.4" fill="#ffca28"/></g>`;
const tulip=(x,y,c,s=1)=>`<g transform="translate(${x} ${y}) scale(${s})"><path d="M0 0 V-14" stroke="#4e8f2f" stroke-width="1.6"/><path d="M0 -3 q6 -4 5 -10 q-4 2 -5 7" fill="#5fa140"/><path d="M-4 -14 L-4 -20 L-2 -17 L0 -21 L2 -17 L4 -20 L4 -14 Q0 -11 -4 -14Z" fill="${c}"/></g>`;
const blades=(x,y,n,s=1)=>[...Array(n)].map((_,i)=>`<path d="M${x+i*4*s} ${y} q${(i%2?2:-2)*s} ${-6*s} ${(i%2?1:-1)*s} ${-11*s}" stroke="${i%2?'#5c9a3a':'#6fae47'}" stroke-width="${1.6*s}" fill="none" stroke-linecap="round"/>`).join('');
const C=['#f48fb1','#fff','#ce93d8','#ffab91','#fff176','#90caf9'];
const front=(seed)=>{let o='';[[24,150],[38,160],[54,152],[186,154],[204,162],[220,150],[110,166],[140,168],[70,166],[172,168]].forEach(([x,y],i)=>{o+=(i%3===0?tulip(x,y,C[(i+seed)%6],1.1):daisy(x,y,C[(i+seed)%6],1))});return o};
const hill=`<path d="M30 134 Q48 72 120 64 Q192 72 210 134Z" fill="#79b64e"/><path d="M48 118 Q70 78 120 72 Q90 84 74 124Z" fill="#8cc95e" opacity=".8"/>${blades(56,100,4,.8)}${blades(160,98,4,.8)}${blades(110,70,3,.7)}${[[70,104,'#fff'],[90,86,'#f48fb1'],[150,84,'#fff176'],[172,104,'#ce93d8'],[132,78,'#fff'],[104,96,'#ffab91'],[188,118,'#fff']].map(([x,y,c])=>`<circle cx="${x}" cy="${y}" r="2.2" fill="${c}"/><circle cx="${x}" cy="${y}" r=".8" fill="#f9a825"/>`).join('')}<ellipse cx="120" cy="134" rx="96" ry="7" fill="#6aa843"/>`;
const hole=`<ellipse cx="120" cy="124" rx="22" ry="5" fill="#8d6e4f"/><path d="M100 124 Q100 98 120 96 Q140 98 140 124Z" fill="#4e342e"/><path d="M100 124 Q100 98 120 96 Q140 98 140 124" fill="none" stroke="#8d6e4f" stroke-width="3"/>`;
const door=`<path d="M100 124 Q100 98 120 96 Q140 98 140 124Z" fill="#a1704a"/>${[107,114,121,128,135].map(x=>`<path d="M${x} ${x<110||x>130?106:99} V124" stroke="#8d5e3c" stroke-width="1.4"/>`).join('')}<path d="M100 124 Q100 98 120 96 Q140 98 140 124" fill="none" stroke="#6d4c41" stroke-width="3"/><circle cx="133" cy="113" r="2" fill="#ffca28"/><circle cx="82" cy="104" r="7" fill="#ffe082" stroke="#6d4c41" stroke-width="2.4"/><path d="M75 104 h14 M82 97 v14" stroke="#6d4c41" stroke-width="1.4"/><ellipse cx="120" cy="125" rx="20" ry="3" fill="#bcaaa4"/>`;
const lantern=`<g transform="translate(152 128)"><circle cy="-22" r="10" fill="#ffe082" opacity=".35"/><path d="M0 0 V-16" stroke="#5d4037" stroke-width="2"/><path d="M-5 -16 h10 l-2 -10 h-6z" fill="#ffe082" stroke="#5d4037" stroke-width="1.6"/><path d="M-6 -26 h12 l-6 -5z" fill="#5d4037"/></g>`;
const bush=(x,y,c)=>`<g transform="translate(${x} ${y})"><ellipse cy="-12" rx="22" ry="15" fill="#4f8f34"/><ellipse cx="-9" cy="-17" rx="12" ry="10" fill="#5fa140"/><ellipse cx="8" cy="-19" rx="10" ry="8" fill="#68ad47"/>${[[-10,-14],[4,-20],[12,-9],[-2,-6],[-15,-5],[9,-15]].map(([a,b])=>`<circle cx="${a}" cy="${b}" r="3" fill="${c}"/><circle cx="${a-1}" cy="${b-1}" r="1" fill="#fff" opacity=".6"/>`).join('')}</g>`;
const hive=`<g transform="translate(224 132)"><rect x="-12" y="-10" width="24" height="10" rx="2" fill="#8d6e4f"/><path d="M-11 -10 Q-13 -34 0 -38 Q13 -34 11 -10Z" fill="#ffca28"/>${[-16,-23,-30].map(y=>`<path d="M-11 ${y} Q0 ${y-3} 11 ${y}" stroke="#f9a825" stroke-width="2" fill="none"/>`).join('')}<ellipse cx="0" cy="-16" rx="3" ry="2.4" fill="#6d4c41"/></g>`;
const bee=(x,y)=>`<g transform="translate(${x} ${y})"><ellipse rx="4" ry="3" fill="#ffca28"/><path d="M-1 -3 v6 M1.6 -3 v6" stroke="#333" stroke-width="1"/><ellipse cx="-1" cy="-4" rx="2.6" ry="1.8" fill="#fff" opacity=".85"/></g>`;
const picnic=`<path d="M44 160 L98 154 L104 166 L48 170Z" fill="#e53935"/><path d="M56 159 l2 10 M70 157 l2 11 M84 156 l2 11 M48 164 L102 159" stroke="#fff" stroke-width="2.4"/><g transform="translate(92 156)"><path d="M-8 0 h16 l-2 -8 h-12z" fill="#a1704a"/><path d="M-6 -8 Q0 -16 6 -8" stroke="#6d4c41" stroke-width="1.6" fill="none"/><circle cx="-3" cy="-9" r="2.4" fill="#e53935"/><circle cx="2" cy="-9" r="2.4" fill="#ffca28"/></g>`;

  const WIESE = { hill, hole, door, lantern, bush, hive, bee, picnic, front };
  // ---- homes ("Lieblingsplätze"): pieces from the round 19/20 garden (zug.js), now by stage
  const W = '#a1704a', WD = '#8d5e3c';
  const plank = (x, y, w) => `<rect x="${x}" y="${y}" width="${w}" height="9" rx="2" fill="${W}"/>${[...Array(Math.floor(w / 14))].map((_, i) => `<path d="M${x + 14 * (i + 1)} ${y} v9" stroke="${WD}" stroke-width="1.5"/>`).join('')}`;
  const ladder = (x, y1, y2) => `<path d="M${x} ${y1} V${y2} M${x + 16} ${y1} V${y2}" stroke="${WD}" stroke-width="4"/>${[...Array(Math.floor((y2 - y1) / 16))].map((_, i) => `<path d="M${x} ${y1 + 12 + i * 16} h16" stroke="${W}" stroke-width="3.5"/>`).join('')}`;
  const flag = (x, y, c) => `<path d="M${x} ${y} v-34" stroke="#5d4037" stroke-width="3"/><path d="M${x} ${y - 34} l22 6 l-22 7z" fill="${c}"/>`;
  const nestG = (x, y) => `<g transform="translate(${x} ${y})"><ellipse rx="26" ry="9" fill="#8d6e4f"/>${[...Array(8)].map((_, i) => `<path d="M${-26 + i * 7} -2 q4 -7 8 0" stroke="#6d4c41" stroke-width="2" fill="none"/>`).join('')}<ellipse cy="-3" rx="20" ry="5" fill="#a1887f"/></g>`;
  const eggNest = (x, y, n, k) => `<g transform="translate(${x} ${y}) scale(${k})"><ellipse cy="2" rx="18" ry="6" fill="#a1887f"/>${[0, 1, 2, 3, 4].map((i) => `<path d="M${-18 + i * 8} 0 q4 -6 8 0" stroke="#8d6e4f" stroke-width="2" fill="none"/>`).join('')}${[...Array(n)].map((_, i) => `<ellipse cx="${(i - (n - 1) / 2) * 10}" cy="-6" rx="6" ry="8" fill="${['#fff8e1', '#e1f5fe', '#fce4ec'][i % 3]}" stroke="#bcaaa4"/>`).join('')}<ellipse cy="0" rx="18" ry="4" fill="#bcaaa4"/></g>`;
  const sign = (x, y) => [y, `<g transform="translate(${x} ${y})" opacity=".85"><rect x="-2" y="-30" width="4" height="30" fill="#8d6e4f"/><rect x="-16" y="-42" width="32" height="18" rx="3" fill="#d7b48a" stroke="#8d6e4f" stroke-width="2"/><text y="-28" text-anchor="middle" font-size="13">🔨</text></g>`];
  // where the residents sleep or play (scene coordinates, like the design pictures)
  const SLOTS = {
    kletter: [[96, 148, 'schlaeft'], [214, 180, 'froh'], [254, 170, 'schlaeft']],
    teich: [[140, 470, 'swim'], [62, 440, 'schlaeft'], [322, 452, 'froh']],
    hoehle: [[336, 304, 'schlaeft'], [372, 306, 'schlaeft'], [302, 304, 'schlaeft']],
    wiese: [[176, 342, 'froh'], [236, 346, 'froh'], [298, 342, 'schlaeft']],
    stein: [[345, 500, 'schlaeft'], [420, 498, 'froh']],
  };
  const SIGN = { kletter: [196, 330], teich: [330, 420], hoehle: [335, 300], wiese: [236, 330], stein: [420, 470] };
  const petAt = (r, x, y, mood, s) => {
    const P4 = window.P4; if (!P4) return '';
    const o = { noShadow: 1, noBowl: 1, ...(r.look || {}) };
    const svg = mood === 'swim' && P4.view ? P4.view(r.kind, r.st, 'froh', 'swim', o).replace(/<path d="M4 84 q6[^>]*>/, '') : P4.svg(r.kind, r.st, mood === 'swim' ? 'froh' : mood, o);
    return svg.replace('<svg ', `<svg x="${x - s / 2}" y="${y - s * 0.95}" width="${s}" height="${s}" `);
  };
  const homes = (pl, res, sea) => {
    const out = []; const win = sea === 'winter';
    const R = (p) => (res[p] || []);
    // climbing tree: 1 nest (fliers), 2 platform + ladder, 3 tree house with flag + 2nd nest (climbers)
    let kl = '';
    if (pl.kletter >= 1) kl += nestG(96, 150);
    if (pl.kletter >= 2) kl += plank(196, 178, 82) + `<path d="M204 187 l18 26 M270 187 l-18 26" stroke="${WD}" stroke-width="4"/>` + ladder(262, 187, 330);
    if (pl.kletter >= 3) kl += `<rect x="204" y="132" width="66" height="46" fill="#d7b48a"/>${[140, 152, 164].map((y) => `<path d="M204 ${y} h66" stroke="#c39a6b" stroke-width="1.5"/>`).join('')}<path d="M196 134 L237 104 L278 134Z" fill="#c62828"/><rect x="242" y="142" width="24" height="22" fill="#4e342e" stroke="#fff" stroke-width="2"/>${flag(266, 108, '#fdd835')}` + (win ? '' : nestG(40, 120));
    kl += R('kletter').map((r, i) => petAt(r, SLOTS.kletter[i][0], SLOTS.kletter[i][1], SLOTS.kletter[i][2], [62, 51, 48][i])).join('');
    if (kl) out.push([339, kl]);
    // pond: 1 lily pads, 2 frog stone, 3 little bridge
    let tc = '';
    if (pl.teich >= 1 && !win) tc += [[120, 462], [176, 476], [260, 470]].map(([x, y]) => `<ellipse cx="${x}" cy="${y}" rx="13" ry="5" fill="#5aa046"/><path d="M${x} ${y} l9 -3" stroke="#3e7d2e" stroke-width="2"/>`).join('');
    if (pl.teich >= 2) tc += `<ellipse cx="322" cy="456" rx="20" ry="8" fill="#9e9e9e"/><ellipse cx="318" cy="452" rx="13" ry="5" fill="#bdbdbd"/>`;
    if (pl.teich >= 3) tc += `<path d="M86 446 Q112 424 138 446" stroke="${W}" stroke-width="8" fill="none"/><path d="M86 440 Q112 418 138 440" stroke="${WD}" stroke-width="2.5" fill="none"/>${[94, 104, 120, 130].map((x) => `<path d="M${x} ${442 - (x < 112 ? (x - 86) * .7 : (138 - x) * .7)} v-12" stroke="${WD}" stroke-width="2"/>`).join('')}`;
    if (tc) out.push([452, tc]);
    out.push([453, R('teich').map((r, i) => petAt(r, SLOTS.teich[i][0], SLOTS.teich[i][1], win && i === 0 ? 'froh' : SLOTS.teich[i][2], [58, 56, 50][i])).join('')]);
    // cave: 1 glowing mushrooms, 2 crystals, 3 dragon flag and lantern
    if (pl.hoehle >= 1 && !win) out.push(pilze(383, 294));
    if (pl.hoehle >= 2) out.push(kristalle(279, 292));
    if (pl.hoehle >= 3) out.push([290, flag(392, 288, '#7e57c2') + `<circle cx="300" cy="262" r="8" fill="#ffe082" opacity=".7"/>`]);
    out.push([301, R('hoehle').map((r, i) => petAt(r, SLOTS.hoehle[i][0], SLOTS.hoehle[i][1], 'schlaeft', [64, 48, 46][i])).join('')]);
    // meadow = bunny hill: 1 flower hill, 2 entrance + berry bushes, 3 round door, lantern, bee hive, picnic
    if (pl.wiese >= 1) {
      const s = pl.wiese; const inner = WIESE.hill + WIESE.front(s) + (s === 2 ? WIESE.hole + WIESE.bush(36, 150, '#e53935') + WIESE.bush(206, 150, '#3949ab') : '') + (s >= 3 ? WIESE.door + WIESE.lantern + WIESE.bush(36, 150, '#e53935') + WIESE.hive + WIESE.bee(204, 78) + WIESE.bee(222, 66) + WIESE.picnic : '');
      out.push([326, `<g transform="translate(${210 - 120 * .62} ${332 - 134 * .62}) scale(.62)">${inner}</g>`]);
    }
    out.push([342, R('wiese').map((r, i) => petAt(r, SLOTS.wiese[i][0], SLOTS.wiese[i][1], SLOTS.wiese[i][2], [58, 46, 54][i])).join('')]);
    // sun stone = nursery: nest with the eggs, babies sleep next to it
    if (pl.stein >= 1) out.push([471, eggNest(380, 456, Math.min(3, Math.max(1, res.eggs || 0)), 1.1)]);
    out.push([488, R('stein').slice(0, 2).map((r, i) => petAt(r, SLOTS.stein[i][0], SLOTS.stein[i][1], SLOTS.stein[i][2], [66, 62][i])).join('')]);
    Object.keys(SIGN).forEach((p) => { if (!pl[p]) out.push(sign(SIGN[p][0], SIGN[p][1])); });
    return out;
  };

  // ---- decorations: one drawing per thing (origin = where it stands)
  const A = {
    vogelhaus: DK[0], windrad: DK[1], blumenbeet: DK[2], vogeltraenke: DK[3],
    gartenzwerg: () => '<path d="M-12 0 L-10 -22 H10 L12 0Z" fill="#1e88e5"/><circle cy="-28" r="9" fill="#ffe0b2"/><path d="M-10 -32 L0 -58 L10 -32Z" fill="#e53935"/><path d="M-9 -24 Q0 -10 9 -24 Q0 -18 -9 -24Z" fill="#fff"/><circle cx="-3" cy="-30" r="1.3" fill="#333"/><circle cx="3" cy="-30" r="1.3" fill="#333"/>',
    sonnenschirm: () => '<rect x="-1.5" y="-56" width="3" height="56" fill="#8d6e4f"/><path d="M-34 -50 Q0 -78 34 -50Z" fill="#ff7043"/><path d="M-34 -50 Q-17 -56 0 -50 Q17 -56 34 -50" fill="#fff" opacity=".5"/>',
    lichterkette: () => `<path d="M-30 0 V-44 M30 0 V-44" stroke="#6d4c41" stroke-width="3"/><path d="M-30 -42 Q0 -26 30 -42" stroke="#455a64" stroke-width="1.5" fill="none"/>${[-22, -12, 0, 12, 22].map((x, i) => `<circle cx="${x}" cy="${-38 + Math.abs(x) * .18 + 4 - (Math.abs(x) > 15 ? 2 : 0) + 3}" r="3" fill="${['#ffeb3b', '#e53935', '#42a5f5', '#66bb6a', '#ff80ab'][i]}"/>`).join('')}`,
    pilzhaus: () => '<rect x="-12" y="-24" width="24" height="24" rx="4" fill="#fff3e0"/><rect x="-5" y="-14" width="10" height="14" rx="5" fill="#8d6e4f"/><path d="M-26 -22 Q-24 -52 0 -54 Q24 -52 26 -22Z" fill="#e53935"/><circle cx="-12" cy="-36" r="4" fill="#fff"/><circle cx="8" cy="-44" r="5" fill="#fff"/><circle cx="16" cy="-30" r="3" fill="#fff"/>',
    springbrunnen: () => '<ellipse cy="-6" rx="34" ry="10" fill="#b0bec5"/><path d="M-34 -6 v-10 h68 v10" fill="#cfd8dc"/><ellipse cy="-16" rx="32" ry="8" fill="#4fb3e8"/><rect x="-4" y="-46" width="8" height="30" fill="#b0bec5"/><ellipse cy="-46" rx="14" ry="4" fill="#cfd8dc"/><path d="M0 -50 q-14 -14 -22 12 M0 -50 q14 -14 22 12 M0 -50 v-12" stroke="#81d4fa" stroke-width="3" fill="none" stroke-linecap="round"/>',
    tulpen: () => [-14, -5, 4, 13].map((x, i) => `<path d="M${x} 0 V-22" stroke="#4e8f2f" stroke-width="2.5"/><path d="M${x - 6} -22 L${x - 6} -32 L${x - 3} -27 L${x} -34 L${x + 3} -27 L${x + 6} -32 L${x + 6} -22 Q${x} -17 ${x - 6} -22Z" fill="${['#e53935', '#fdd835', '#ec407a', '#ab47bc'][i]}"/>`).join(''),
    osterhase: () => '<ellipse cy="-14" rx="14" ry="14" fill="#d7b48a"/><circle cy="-34" r="10" fill="#d7b48a"/><ellipse cx="-5" cy="-52" rx="3.5" ry="11" fill="#d7b48a"/><ellipse cx="5" cy="-52" rx="3.5" ry="11" fill="#d7b48a"/><circle cx="-3" cy="-35" r="1.3" fill="#333"/><circle cx="3" cy="-35" r="1.3" fill="#333"/><ellipse cx="18" cy="-4" rx="6" ry="8" fill="#81d4fa"/><ellipse cx="-18" cy="-4" rx="6" ry="8" fill="#f48fb1"/>',
    schmetterlingshaus: () => '<rect x="-2" y="-50" width="4" height="50" fill="#8d6e4f"/><rect x="-14" y="-74" width="28" height="26" fill="#a1704a"/><path d="M-18 -74 L0 -88 L18 -74Z" fill="#43a047"/>' + [-8, 0, 8].map((x) => `<rect x="${x - 1.5}" y="-68" width="3" height="14" fill="#4e342e"/>`).join('') + '<g transform="translate(22 -82)"><ellipse cx="-4" rx="5" ry="3.5" fill="#ffb74d"/><ellipse cx="4" rx="5" ry="3.5" fill="#ffb74d"/></g>',
    bluetenbogen: () => '<path d="M-28 0 V-40 Q-28 -66 0 -66 Q28 -66 28 -40 V0" stroke="#8d6e4f" stroke-width="5" fill="none"/>' + [...Array(12)].map((_, i) => { const a = Math.PI * (i / 11); return `<circle cx="${-Math.cos(a) * 28}" cy="${-40 - Math.sin(a) * 26}" r="5" fill="${['#f8bbd0', '#fff', '#f48fb1'][i % 3]}"/>`; }).join(''),
    blumentor: () => '<rect x="-32" y="-60" width="6" height="60" fill="#8d6e4f"/><rect x="26" y="-60" width="6" height="60" fill="#8d6e4f"/><rect x="-36" y="-66" width="72" height="8" rx="3" fill="#a1704a"/>' + [...Array(10)].map((_, i) => `<circle cx="${-30 + i * 6.6}" cy="-68" r="4.5" fill="${['#e53935', '#fdd835', '#ab47bc', '#fff'][i % 4]}"/>`).join(''),
    liegestuhl: () => '<path d="M-22 0 L-6 -30 M18 0 L-2 -18" stroke="#8d6e4f" stroke-width="3"/><path d="M-26 -6 L-8 -34 L-2 -32 L-20 -4Z" fill="#29b6f6"/><path d="M-20 -4 L24 -4 L22 -10 L-18 -10Z" fill="#4fc3f7"/>',
    sandburg: () => '<path d="M-24 0 V-20 h8 v-6 h6 v6 h8 v-14 h8 v14 h8 v-6 h6 v6 h4 V0Z" fill="#e6c27a"/><rect x="-4" y="-10" width="8" height="10" rx="4" fill="#bf9b55"/><path d="M4 -34 v-14" stroke="#6d4c41" stroke-width="2"/><path d="M4 -48 l12 4 l-12 4z" fill="#e53935"/>',
    planschbecken: () => '<ellipse cy="-6" rx="34" ry="11" fill="#42a5f5"/><ellipse cy="-8" rx="28" ry="7" fill="#90caf9"/><path d="M-34 -6 Q-34 4 0 5 Q34 4 34 -6" fill="none" stroke="#1e88e5" stroke-width="4"/><circle cx="12" cy="-10" r="5" fill="#ffeb3b"/>',
    palmenbar: () => '<rect x="-22" y="-22" width="44" height="22" fill="#a1704a"/><rect x="-24" y="-24" width="48" height="5" fill="#8d5e3c"/><rect x="-20" y="-56" width="3" height="32" fill="#8d6e4f"/><rect x="17" y="-56" width="3" height="32" fill="#8d6e4f"/><path d="M-30 -52 Q0 -70 30 -52 L24 -48 Q0 -62 -24 -48Z" fill="#7cb342"/><text y="-8" text-anchor="middle" font-size="12">🥤</text>',
    leuchtturm: () => '<path d="M-12 0 L-8 -62 H8 L12 0Z" fill="#fff"/><path d="M-11 -14 H11 L10 -26 H-10Z M-9 -38 H9 L8 -50 H-8Z" fill="#e53935"/><rect x="-9" y="-72" width="18" height="10" fill="#ffe082"/><path d="M-11 -72 L0 -82 L11 -72Z" fill="#e53935"/><path d="M9 -67 L40 -76 L40 -58Z" fill="#fff59d" opacity=".6"/>',
    glacewagen: () => '<rect x="-26" y="-34" width="52" height="26" rx="4" fill="#f8bbd0"/><circle cx="-14" cy="-6" r="6" fill="#455a64"/><circle cx="14" cy="-6" r="6" fill="#455a64"/><path d="M-30 -34 Q0 -56 30 -34Z" fill="#81d4fa"/><path d="M0 -40 l-5 -10 h10z" fill="#ffcc80"/><circle cy="-52" r="5" fill="#f48fb1"/>',
    laubhaufen: () => [...Array(16)].map((_, i) => { const a = i * 2.4; const r = (i % 6) * 4; const X = Math.cos(a) * r * 1.3; const Y = -5 - Math.abs(Math.sin(a)) * r * .5 - (16 - i) * .5; return `<ellipse cx="${X}" cy="${Y}" rx="7" ry="4" fill="${['#e65100', '#ff9800', '#ffc107', '#bf360c'][i % 4]}" transform="rotate(${i * 37} ${X} ${Y})"/>`; }).join(''),
    drachen: () => '<path d="M0 0 Q-10 -30 14 -70" stroke="#6d4c41" stroke-width="1.5" fill="none"/><g transform="translate(14 -84) rotate(-12)"><path d="M0 -18 L12 0 L0 20 L-12 0Z" fill="#e53935"/><path d="M0 -18 V20 M-12 0 H12" stroke="#ffcdd2" stroke-width="1.5"/></g><rect x="-3" y="-6" width="6" height="6" fill="#8d6e4f"/>',
    kuerbisturm: () => [[0, 0, 1], [0, -18, .8], [0, -32, .6]].map(([x, y, k]) => `<g transform="translate(${x} ${y}) scale(${k})"><ellipse cx="-7" cy="-10" rx="9" ry="11" fill="#ef6c00"/><ellipse cx="7" cy="-10" rx="9" ry="11" fill="#ef6c00"/><ellipse cy="-10" rx="9" ry="12" fill="#fb8c00"/></g>`).join('') + '<path d="M0 -44 q2 -6 6 -7" stroke="#558b2f" stroke-width="3" fill="none"/>',
    apfelkiste: () => '<path d="M-18 0 L-22 -18 H22 L18 0Z" fill="#a1704a"/><path d="M-22 -18 Q0 -42 22 -18" stroke="#8d6e4f" stroke-width="3" fill="none"/>' + [-12, -4, 4, 12, -8, 8].map((dx, i) => `<circle cx="${dx}" cy="${i < 4 ? -20 : -27}" r="6" fill="#e53935"/>`).join(''),
    vogelscheuche: () => '<path d="M0 0 V-70 M-28 -52 H28" stroke="#8d6e4f" stroke-width="5"/><circle cy="-80" r="13" fill="#ffe0b2"/><path d="M-20 -86 L0 -108 L20 -86Z" fill="#6d4c41"/><path d="M-18 -60 h36 l-6 32 h-24z" fill="#c62828"/><path d="M-4 -80 h1 M4 -80 h1" stroke="#333" stroke-width="3" stroke-linecap="round"/>',
    laternenbaum: () => '<path d="M0 0 V-50 M0 -30 L-18 -46 M0 -36 L18 -52" stroke="#6d4c41" stroke-width="4" stroke-linecap="round"/>' + [[-18, -40], [18, -46], [0, -50]].map(([x, y], i) => `<path d="M${x} ${y} v4" stroke="#333"/><ellipse cx="${x}" cy="${y + 11}" rx="7" ry="8" fill="${['#ff7043', '#ffca28', '#ef5350'][i]}"/>`).join(''),
    schneemann: () => '<circle cy="-18" r="20" fill="#fff" stroke="#dde6ee" stroke-width="2"/><circle cy="-48" r="14" fill="#fff" stroke="#dde6ee" stroke-width="2"/><path d="M-11 -58 h22 v-4 h-4 v-14 h-14 v14 h-4z" fill="#37474f"/><path d="M0 -48 l12 3 l-12 2z" fill="#ff7043"/><circle cx="-5" cy="-52" r="1.8" fill="#222"/><circle cx="5" cy="-52" r="1.8" fill="#222"/><path d="M-12 -38 q12 6 24 0 l-2 6 q-10 4 -20 0z" fill="#e53935"/>',
    schlitten: () => '<path d="M-22 0 h40 q8 0 8 -6" stroke="#6d4c41" stroke-width="3" fill="none"/><rect x="-20" y="-12" width="34" height="7" rx="2" fill="#c62828"/><path d="M-16 -5 v5 M8 -5 v5" stroke="#6d4c41" stroke-width="3"/>',
    sternlaterne: () => '<rect x="-2" y="-46" width="4" height="46" fill="#455a64"/><path d="M0 -76 L5 -64 L18 -63 L8 -55 L11 -42 L0 -49 L-11 -42 L-8 -55 L-18 -63 L-5 -64Z" fill="#ffd54f" stroke="#ffb300" stroke-width="1.5"/>',
    eistor: () => '<path d="M-30 0 V-44 Q-30 -66 0 -66 Q30 -66 30 -44 V0 H20 V-42 Q20 -56 0 -56 Q-20 -56 -20 -42 V0Z" fill="#b3e5fc" stroke="#81d4fa" stroke-width="2"/><path d="M-24 -50 l4 8 M16 -58 l4 6" stroke="#fff" stroke-width="2"/>',
    iglu: () => '<path d="M-36 0 Q-34 -34 0 -36 Q34 -34 36 0Z" fill="#f5fbff" stroke="#cfe0ec" stroke-width="2"/><path d="M-34 -12 H34 M-28 -24 H28 M-16 0 v-12 M8 0 v-12 M-4 -12 v-12 M18 -12 v-12" stroke="#cfe0ec" stroke-width="2"/><path d="M-11 0 Q-11 -16 0 -16 Q11 -16 11 0Z" fill="#7aa0b8"/>',
    rentier: () => '<ellipse cy="-26" rx="20" ry="10" fill="#a1704a"/><path d="M-14 -18 v18 M-6 -18 v18 M8 -18 v18 M16 -18 v18" stroke="#8d6e4f" stroke-width="3.5"/><path d="M18 -32 L26 -48" stroke="#a1704a" stroke-width="8" stroke-linecap="round"/><circle cx="28" cy="-50" r="7" fill="#a1704a"/><circle cx="34" cy="-48" r="2.5" fill="#e53935"/><path d="M24 -56 l-6 -12 M24 -60 l-10 -4 M30 -56 l4 -12 M31 -60 l8 -4" stroke="#6d4c41" stroke-width="2.5" stroke-linecap="round"/>',
    haengematte: () => '<path d="M-36 0 V-40 M36 0 V-40" stroke="#8d6e4f" stroke-width="5"/><path d="M-36 -36 Q0 -6 36 -36" stroke="#ef5350" stroke-width="8" fill="none"/><path d="M-36 -36 Q0 -12 36 -36" stroke="#ffcdd2" stroke-width="2" fill="none"/>',
  };
  const decoArt = (k, x, y) => { const f = A[k]; if (!f) return null; const s = dep(y) * 0.9; return L1(y, `<g transform="translate(${x} ${y}) scale(${s})"><ellipse cy="1" rx="22" ry="5" fill="#000" opacity=".13"/>${f(s)}</g>`); };

  // ---- the whole garden (plan A, round 15/19): base layers + homes + beds + wish tree + decorations
  const BEDS = ['sonnenblume', 'kuerbis', 'edelweiss', 'ananas', 'walderdbeere', 'kristall'];
  const BEDXY = [[700, 420], [810, 420], [920, 420], [700, 492], [810, 492], [920, 492]];
  const stageOf = (p, days) => (!p ? 0 : p.ripe ? 5 : Math.max(1, Math.min(4, 1 + Math.floor(((p.g || 0) / Math.max(1, days)) * 4))));
  function layers(o) {
    const sea = o.sea || 'sommer'; BSEA = sea; const out = [];
    const pl = { teich: 0, kletter: 0, stein: 0, wiese: 0, hoehle: 0, ...(o.places || {}) };
    const plants = o.plants || {}; const days = o.plantDays || {};
    out.push([1, `<rect y="234" width="1000" height="290" fill="${GRD16[sea] || GRD16.sommer}"/>`]);
    out.push([338, kletter14(sea)]);
    out.push(schatten(150, 342, 120), schatten(850, 346, 150));
    out.push(...stones(pathPts(505, 252, 505, 505, 470, 380, 9)), ...stones(pathPts(492, 292, 392, 306, 440, 296, 3)), ...stones(pathPts(470, 410, 330, 440, 410, 425, 3)), ...stones(pathPts(520, 400, 640, 440, 580, 410, 3)), ...stones(pathPts(528, 300, 700, 318, 610, 296, 3)));
    out.push(huegelS(850, 345, 230, sea), o.tree === -1 ? null : baum(850, 342, Math.max(1, o.tree || 1), 1.25), bank(940, 352), hoehle(335, 288, .62), wieseS(236, 324, 92, sea), teichS(220, 450, 150, 36, sea), steg(268, 452, 70), stein(380, 470, .7));
    if (sea !== 'winter') out.push(seerose(200, 450, stageOf(plants.seerose, days.seerose)));
    else out.push(L1(288.5, '<path d="M290 262 Q296 237 335 235 Q374 237 380 262 Q360 249 335 247 Q310 249 290 262Z" fill="#fff"/><path d="M352 471 q14 -10 32 -6" stroke="#fff" stroke-width="6" stroke-linecap="round"/>'));
    out.push(L1(398, fenceL(640, 398, 975, 398, 12))); if (sea === 'sommer' || sea === 'fruehling') out.push(blumenrand(645, 975, 404));
    BEDXY.forEach(([x, y], i) => { out.push(box(x, y, BEDS[i], stageOf(plants[BEDS[i]], days[BEDS[i]]))); if (sea === 'winter') out.push(schneeKappe(x, y)); });
    out.push(laterne(548, 450), laterne(462, 300));
    if (sea !== 'winter') [[60, 300], [255, 370], [600, 505], [985, 450], [30, 500], [350, 505], [720, 300], [455, 280], [960, 300]].forEach(([x, y]) => out.push(tuft(x, y)));
    if (sea === 'sommer' || sea === 'fruehling') out.push(falter(430, 250, '#ffb74d'), falter(760, 330, '#81d4fa'), falter(120, 405, '#f48fb1'));
    if (sea === 'herbst') out.push(laub(80, 470), laub(620, 505), kuerbisD(445, 470), kuerbisD(600, 285, .9));
    if (sea === 'winter') out.push(flocken(), futterhaus(700, 300));
    out.push(...homes(pl, o.residents || {}, sea));
    Object.entries(o.deco || {}).forEach(([k, xy]) => { const l = decoArt(k, xy[0], xy[1]); if (l) out.push(l); });
    return out.filter((l) => l && l[1]);
  }
  // one thing alone (shop, backpack): a small square picture
  const thing = (k, size) => { const f = A[k]; return f ? `<svg viewBox="-45 -95 90 100" width="${size}" height="${size}" aria-hidden="true">${f(1)}</svg>` : ''; };
  // the wish tree alone (card next to the drop glass)
  const tree = (stage, sea, w) => { BSEA = sea; return `<svg viewBox="-260 -420 520 440" width="${w}" height="${Math.round(w * 440 / 520)}" aria-hidden="true">${wishTree(Math.max(1, stage), sea)}</svg>`; };
  window.FPGARDEN = { layers, thing, tree, has: (k) => !!A[k], SLOTS };

})();
