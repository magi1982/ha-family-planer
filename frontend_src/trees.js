// Kopfbild trees (0.27.0, Tierchen-Update part 3): one tree painter for the header and the pet garden.
// Branches are filled, tapering shapes; the crown is made of leaf clouds with light and shadow (tree14 from the design rounds).
// Runde 14: schöner Baum-Zeichner. Äste = gefüllte, sich verjüngende Formen; Krone = Laub-Wolken mit Licht/Schatten.
(function(G){
const rng=seed=>{let s=seed>>>0;return()=>{s=(s*1664525+1013904223)>>>0;return s/4294967296}};
const f=n=>Math.round(n*10)/10;
// Ast-Modell: Stamm + rekursive Äste, asymmetrisch
function model(o){const R=rng(o.seed);const segs=[];
 const grow=(x,y,a,len,w,d,par)=>{const bend=(R()-.5)*o.bend;const ex=x+Math.cos(a)*len,ey=y+Math.sin(a)*len;
  const mx=(x+ex)/2+Math.cos(a+1.5708)*len*bend,my=(y+ey)/2+Math.sin(a+1.5708)*len*bend+len*.05*d*o.droop;
  const s={x,y,mx,my,ex,ey,w,we:w*.35,d,a,len,kids:[],par};segs.push(s);if(d>=o.depth)return s;
  const n=d===0?o.n0:(R()<o.p3?3:2);const kw=[];
  for(let i=0;i<n;i++){const main=i===Math.floor(R()*n);const sp=(d===0?o.sp0:o.sp)*(.75+R()*.5);
   let na=a+(n===1?0:(i/(n-1)-.5)*2*sp)+(R()-.5)*.35;const up=d<2?o.up:o.up*.45;na=na*(1-up)+(-1.5708)*up;
   const share=(main?.76:.56)*(d>=2?.92:1);const k=grow(ex,ey,na,len*(main?.8:.66)*(.85+R()*.3),w*share,d+1,s);s.kids.push(k);kw.push(k.w)}
  s.we=Math.max(...kw);return s};
 const t=grow(0,0,-1.5708+(o.lean||0),o.trunk,o.w,0,null);return {segs,trunk:t}}
const q=(s,t)=>({x:(1-t)*(1-t)*s.x+2*t*(1-t)*s.mx+t*t*s.ex,y:(1-t)*(1-t)*s.y+2*t*(1-t)*s.my+t*t*s.ey});
// Ast als gefüllte Form, die sich verjüngt
function limb(s,col,flare){const N=8,L=[],Rr=[];for(let i=0;i<=N;i++){const t=i/N,p=q(s,t),p2=q(s,Math.min(1,t+.01)),p1=q(s,Math.max(0,t-.01));const dx=p2.x-p1.x,dy=p2.y-p1.y,l=Math.hypot(dx,dy)||1;
  let w=(s.w+(s.we-s.w)*t)/2;if(flare)w*=1+Math.pow(1-t,4)*.9;L.push([p.x-dy/l*w,p.y+dx/l*w]);Rr.push([p.x+dy/l*w,p.y-dx/l*w])}
 const pts=L.concat(Rr.reverse());return `<path d="M${pts.map(p=>f(p[0])+' '+f(p[1])).join(' L')}Z" fill="${col}"/><circle cx="${f(s.ex)}" cy="${f(s.ey)}" r="${f(s.we/2)}" fill="${col}"/>`}
// Schattenseite (rechts) etwas dunkler
function limbShade(s,col){const N=8,A=[],B=[];for(let i=0;i<=N;i++){const t=i/N,p=q(s,t),p2=q(s,Math.min(1,t+.01)),p1=q(s,Math.max(0,t-.01));const dx=p2.x-p1.x,dy=p2.y-p1.y,l=Math.hypot(dx,dy)||1;const w=(s.w+(s.we-s.w)*t)/2;
  A.push([p.x+dy/l*w*.15,p.y-dx/l*w*.15]);B.push([p.x+dy/l*w,p.y-dx/l*w])}
 const side=Math.cos(s.a+1.5708)>0?1:-1;const pts=A.concat(B.reverse());return `<path d="M${pts.map(p=>f(p[0])+' '+f(p[1])).join(' L')}Z" fill="${col}" opacity=".55"/>`}
// Laub-Wolke: Kreis + Kranz aus Kreisen = weicher, gewellter Rand
function blob(cx,cy,r,R,k){let o=`<circle cx="${f(cx)}" cy="${f(cy)}" r="${f(r*.78)}"/>`;const n=k||9,ph=R()*6.28;
 for(let i=0;i<n;i++){const a=ph+i/n*6.28,rr=r*(.36+R()*.16),d=r*.66+(R()-.5)*r*.1;o+=`<circle cx="${f(cx+Math.cos(a)*d)}" cy="${f(cy+Math.sin(a)*d*.86)}" r="${f(rr)}"/>`}return o}
function lobes(cx,cy,r,R,n,arc){// gewellte Form; arc = nur obere Hälfte betonen
 let o=`<ellipse cx="${f(cx)}" cy="${f(cy+r*.08)}" rx="${f(r*.8)}" ry="${f(r*.7)}"/>`;const ph=R()*6.28;
 for(let i=0;i<n;i++){const a=ph+i/n*6.28+(R()-.5)*.5;const up=Math.sin(a)<0;const rr=r*(up?.34+R()*.2:.3+R()*.1),d=r*(.62+R()*.12);o+=`<circle cx="${f(cx+Math.cos(a)*d)}" cy="${f(cy+Math.sin(a)*d*.82)}" r="${f(rr)}"/>`}return o}
function canopy(clumps,cols,seed){let back='',front='';
 const X0=Math.min(...clumps.map(c=>c.x-c.r*.7)),X1=Math.max(...clumps.map(c=>c.x+c.r*.7)),Y0=Math.min(...clumps.map(c=>c.y-c.r*.5)),Y1=Math.max(...clumps.map(c=>c.y+c.r*.5));back+=`<ellipse cx="${f((X0+X1)/2)}" cy="${f((Y0+Y1)/2)}" rx="${f((X1-X0)/2*.72)}" ry="${f((Y1-Y0)/2*.6)}" fill="${cols[3]}"/>`;
 clumps.forEach((c,i)=>{const sd=seed*31+i*97;
  back+=`<g fill="${cols[3]}">${lobes(c.x+c.r*.05,c.y+c.r*.12,c.r*1.04,rng(sd),11)}</g>`;
  front+=`<g fill="${cols[2]}">${lobes(c.x,c.y,c.r,rng(sd),11)}</g><g fill="${cols[1]}">${lobes(c.x-c.r*.1,c.y-c.r*.14,c.r*.8,rng(sd+1),9)}</g><g fill="${cols[0]}">${lobes(c.x-c.r*.26,c.y-c.r*.34,c.r*.46,rng(sd+2),7)}</g>`});
 return back+front}
// Laub-Wolken an Ast-Enden der Tiefe dd
function clumpsOf(M,dd,minR,maxR){const out=[];maxR=maxR||95;
 const ext=s=>{let xs=[s.ex],ys=[s.ey];const walk=k=>{xs.push(k.ex);ys.push(k.ey);k.kids.forEach(walk)};s.kids.forEach(walk);
  return {x:(Math.min(...xs)+Math.max(...xs))/2,y:(Math.min(...ys)+Math.max(...ys))/2,r:Math.max(Math.max(...xs)-Math.min(...xs),Math.max(...ys)-Math.min(...ys))/2*1.25}};
 const visit=s=>{const e=ext(s);if(e.r>maxR&&s.kids.length){s.kids.forEach(visit);return}out.push({x:e.x,y:e.y,r:Math.min(maxR,Math.max(minR,e.r))})};
 M.segs.filter(s=>s.d===dd||(s.d<dd&&!s.kids.length)).forEach(visit);return out.sort((a,b)=>a.y-b.y)}
G.T14={rng,model,limb,limbShade,canopy,clumpsOf,blob,q,f};
})(typeof window!=='undefined'?window:globalThis);

(function () {
  const T14 = window.T14;
  const MEMO = {};
  // the header draws the same trees again and again: the branch model of a seed is computed once
  const MODEL = (seed) => MEMO[seed];
  const pt=(s,t)=>({x:(1-t)*(1-t)*s.x+2*t*(1-t)*s.mx+t*t*s.ex,y:(1-t)*(1-t)*s.y+2*t*(1-t)*s.my+t*t*s.ey});
  function snowCaps(segs,minW){return segs.filter(s=>s.d>=1&&s.d<=3&&Math.abs(Math.cos(s.a))>.3).map(s=>{const p1=pt(s,.35),p2=pt(s,.9),w=Math.max(minW,s.w);return `<path d="M${p1.x} ${p1.y-w*.5} Q${(p1.x+p2.x)/2} ${Math.min(p1.y,p2.y)-w*.9} ${p2.x} ${p2.y-w*.5}" stroke="#fff" stroke-width="${Math.max(minW*.7,w*.32)}" fill="none" stroke-linecap="round"/>`}).join('')}
  const PALC={fruehling:['#c4e87e','#98d35c','#6fbb48','#4e9a3a'],sommer:['#a5d65a','#7cc04a','#58a63c','#3e8a33'],herbst:['#ffd166','#f6a23a','#e5793a','#bf5528'],winter:null};
  const BARK='#7b5233',BARKD='#5e3d25';
const kopfTree=(x,y,s,jz,seed,kind)=>{const win=jz==='winter';
 const cols=kind==='ahorn'?({fruehling:['#ffb38a','#f08a52','#e86a38','#c94a26'],sommer:['#f0905a','#e86a38','#d9572e','#b23f22'],herbst:['#ffb04a','#F08A3D','#E5483B','#a8281f'],winter:null})[jz]:PALC[jz];
 const M=MODEL(seed)||T14.model({seed,trunk:110,w:52,depth:5,n0:3,sp0:.55,sp:.5,p3:.35,up:.38,bend:.25,droop:.6});const segs=M.segs.slice().sort((a,b)=>a.d-b.d);const tipW=q=>q.kids.length?q.we:Math.max(1.5,q.w*.3);
 let g=segs.map(q=>T14.limb({...q,we:tipW(q)},BARK,q.d===0)).join('');
 g+=cols?T14.canopy(T14.clumpsOf(M,2,75,125),cols,seed):snowCaps(M.segs,4);
 if(cols&&kind==='apfel'){const CL=T14.clumpsOf(M,2,75,125);g+=CL.slice(0,7).map((c,i)=>`<circle cx="${c.x+((i*37)%20-10)}" cy="${c.y+8}" r="12" fill="${jz==='fruehling'?'#FF9EC8':'#e53935'}"/>`).join('')}
 return `<g transform="translate(${x} ${y}) scale(${s*.13})">${g}</g>`};

  window.FPKOPFTREE = (x, y, s, jz, seed, kind) => {
    const key = [x, y, s, jz, seed, kind].join('|');
    if (!MEMO['t' + key]) {
      if (!MEMO[seed]) MEMO[seed] = T14.model({ seed, trunk: 110, w: 52, depth: 5, n0: 3, sp0: .55, sp: .5, p3: .35, up: .38, bend: .25, droop: .6 });
      MEMO['t' + key] = kopfTree(x, y, s, jz, seed, kind);
    }
    return MEMO['t' + key];
  };
  window.FPTREEKIT = { PALC, BARK, BARKD, pt, snowCaps };
})();
