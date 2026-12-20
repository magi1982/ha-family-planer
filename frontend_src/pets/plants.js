// Garden plants (Tierchen part 2): 7 kinds × 5 stages, all the same size (max 110 high, 90 wide), origin = ground.
// Drawn in the decision rounds 18/19 (sources outside the repo). window.FPPLANTS.svg(kind, stage 1..5) -> SVG markup.
(() => {
  const lf=(x,y,r,len,w,c)=>`<path transform="translate(${x} ${y}) rotate(${r})" d="M0 0 Q${len*.5} ${-w} ${len} 0 Q${len*.5} ${w} 0 0Z" fill="${c}"/>`;
  const mound=`<ellipse cy="2" rx="22" ry="6" fill="#6d4c35"/><ellipse cy="0" rx="16" ry="4" fill="#8d6e4f"/>`;
  const sign=(c)=>`<rect x="14" y="-26" width="3" height="26" fill="#a1704a"/><rect x="6" y="-34" width="20" height="13" rx="2" fill="#f3e0c3" stroke="#a1704a"/><circle cx="16" cy="-27.5" r="4" fill="${c}"/>`;
  const sprout=c=>`<path d="M0 0 v-16" stroke="#558b2f" stroke-width="3"/>${lf(0,-14,-150,14,6,c)}${lf(0,-14,-30,14,6,c)}`;
  const glow=(y,r)=>`<circle cy="${y}" r="${r}" fill="#fff59d" opacity=".35"/><circle cy="${y}" r="${r*.7}" fill="#fff59d" opacity=".35"/>`;
  const sp=(x,y,s=1)=>`<path transform="translate(${x} ${y}) scale(${s})" d="M0 -6 l1.6 4.4 l4.4 1.6 l-4.4 1.6 l-1.6 4.4 l-1.6 -4.4 l-4.4 -1.6 l4.4 -1.6z" fill="#fff"/>`;
  const face=(y,s=1)=>`<g transform="translate(0 ${y}) scale(${s})"><circle cx="-4" cy="-1" r="1.6" fill="#3e2723"/><circle cx="4" cy="-1" r="1.6" fill="#3e2723"/><path d="M-3 3 q3 3 6 0" stroke="#3e2723" stroke-width="1.4" fill="none" stroke-linecap="round"/><circle cx="-7" cy="2" r="1.8" fill="#ff8a80" opacity=".7"/><circle cx="7" cy="2" r="1.8" fill="#ff8a80" opacity=".7"/></g>`;
  const G1='#7cb342',G2='#558b2f',G3='#9ccc65';
  const PL={
   sonne:{c:'#fdd835',st:[
    ()=>'',
    ()=>sprout(G1),
    ()=>`<path d="M0 0 C-2 -20 2 -40 0 -56" stroke="${G2}" stroke-width="4" fill="none"/>${lf(0,-18,-160,22,8,G1)}${lf(0,-30,-20,22,8,G3)}${lf(0,-44,-150,18,7,G1)}<circle cy="-60" r="7" fill="#9ccc65"/>`,
    ()=>`<path d="M0 0 C-3 -30 3 -60 0 -88" stroke="${G2}" stroke-width="5" fill="none"/>${lf(0,-22,-160,28,10,G1)}${lf(0,-38,-20,28,10,G3)}${lf(0,-58,-155,24,9,G1)}${lf(0,-70,-25,20,8,G3)}<circle cy="-94" r="10" fill="#c0ca33"/>${[...Array(10)].map((_,i)=>lf(0,-94,i*36,16,5,'#fff176')).join('')}<circle cy="-94" r="8" fill="#8d6e4f"/>`,
    ()=>glow(-92,30)+`<path d="M0 0 C-3 -30 3 -60 0 -84" stroke="${G2}" stroke-width="5" fill="none"/>${lf(0,-22,-160,28,10,G1)}${lf(0,-38,-20,28,10,G3)}${lf(0,-58,-155,24,9,G1)}${[...Array(14)].map((_,i)=>lf(0,-92,i*25.7,24,7,i%2?'#fdd835':'#fbc02d')).join('')}<circle cy="-92" r="13" fill="#6d4c41"/><circle cy="-92" r="10" fill="#8d6e4f"/>${face(-92)}`]},
   kuerbis:{c:'#fb8c00',st:[
    ()=>'',()=>sprout(G1),
    ()=>`<path d="M-30 -2 Q0 -12 30 -2" stroke="${G2}" stroke-width="3" fill="none"/>${lf(-18,-6,-120,20,10,G1)}${lf(14,-6,-60,20,10,G3)}${lf(0,-8,-90,16,9,G1)}<circle cx="24" cy="-6" r="5" fill="#fdd835"/>`,
    ()=>`<path d="M-38 -2 Q0 -14 38 -2" stroke="${G2}" stroke-width="3.5" fill="none"/>${lf(-26,-6,-125,26,12,G1)}${lf(26,-6,-55,26,12,G3)}${lf(-8,-10,-100,24,12,G3)}${lf(8,-10,-80,24,12,G1)}<ellipse cx="0" cy="-12" rx="14" ry="11" fill="#c0ca33"/><path d="M-6 -22 v20 M6 -22 v20" stroke="#9e9d24" stroke-width="1.5"/>`,
    ()=>glow(-24,34)+`<path d="M-40 -2 Q0 -14 40 -2" stroke="${G2}" stroke-width="3.5" fill="none"/>${lf(-30,-6,-130,24,11,G1)}${lf(30,-6,-50,24,11,G3)}<g transform="translate(0 -2)"><ellipse cx="-14" cy="-20" rx="14" ry="20" fill="#f57c00"/><ellipse cx="14" cy="-20" rx="14" ry="20" fill="#f57c00"/><ellipse cy="-21" rx="16" ry="22" fill="#fb8c00"/><path d="M0 -42 q-2 -8 4 -12" stroke="#5d4037" stroke-width="4" fill="none" stroke-linecap="round"/>${lf(3,-46,-30,12,5,G1)}</g>${face(-20,1.3)}`]},
   edelweiss:{c:'#eceff1',st:[
    ()=>'',()=>sprout('#a5c4a0'),
    ()=>`${[-40,-90,-140].map(r=>lf(0,-2,r,20,6,'#b0c4a8')).join('')}<path d="M0 0 v-30" stroke="#90a48a" stroke-width="3"/>`,
    ()=>`${[-30,-60,-120,-150].map(r=>lf(0,-2,r,22,7,'#b0c4a8')).join('')}${[[-12,-46],[0,-56],[12,-44]].map(([x,y])=>`<path d="M0 0 Q${x*.5} ${y*.5} ${x} ${y}" stroke="#90a48a" stroke-width="3" fill="none"/><circle cx="${x}" cy="${y}" r="5" fill="#cfd8dc"/>`).join('')}`,
    ()=>glow(-56,32)+`${[-30,-60,-120,-150].map(r=>lf(0,-2,r,22,7,'#b0c4a8')).join('')}${[[-16,-50,.8],[0,-64,1],[16,-48,.8]].map(([x,y,s])=>`<path d="M0 0 Q${x*.5} ${y*.5} ${x} ${y}" stroke="#90a48a" stroke-width="3" fill="none"/><g transform="translate(${x} ${y}) scale(${s})">${[...Array(7)].map((_,i)=>lf(0,0,i*51.4,13,5,'#fff')).join('')}<circle r="5" fill="#fff59d"/>${[[-2,-1],[2,1],[1,-2]].map(([a,b])=>`<circle cx="${a}" cy="${b}" r="1" fill="#fbc02d"/>`).join('')}</g>`).join('')}${face(-64,.8)}`]},
   palme:{c:'#8d6e4f',st:[
    ()=>'',()=>sprout(G1),
    ()=>`<path d="M0 0 q2 -14 0 -24" stroke="#a1704a" stroke-width="7" fill="none"/>${[-150,-115,-65,-30].map(r=>lf(0,-24,r,24,6,'#43a047')).join('')}`,
    ()=>`<path d="M0 0 Q4 -30 0 -62" stroke="#a1704a" stroke-width="9" fill="none"/>${[-14,-28,-42,-56].map(y=>`<path d="M-4 ${y} h8" stroke="#8d6e4f" stroke-width="2"/>`).join('')}${[-170,-140,-110,-70,-40,-10].map((r,i)=>`<path transform="translate(0 -62) rotate(${r})" d="M0 0 Q20 -8 40 6 Q20 2 0 0Z" fill="${i%2?'#43a047':'#2e7d32'}"/>`).join('')}`,
    ()=>glow(-64,34)+`<path d="M0 0 Q4 -34 0 -70" stroke="#a1704a" stroke-width="9" fill="none"/>${[-14,-28,-42,-56].map(y=>`<path d="M-4 ${y} h8" stroke="#8d6e4f" stroke-width="2"/>`).join('')}${[-170,-140,-110,-70,-40,-10].map((r,i)=>`<path transform="translate(0 -70) rotate(${r})" d="M0 0 Q22 -10 44 6 Q22 2 0 0Z" fill="${i%2?'#43a047':'#2e7d32'}"/>`).join('')}${[[-7,-64],[7,-64],[0,-58]].map(([x,y])=>`<circle cx="${x}" cy="${y}" r="7" fill="#6d4c41"/><circle cx="${x-2}" cy="${y-2}" r="2" fill="#a1887f"/>`).join('')}${face(-61,.7)}`]},
   eiche:{c:'#795548',st:[
    ()=>'',()=>sprout(G1),
    ()=>`<path d="M0 0 v-26" stroke="#795548" stroke-width="4"/>${[[-8,-24],[8,-28],[0,-34]].map(([x,y])=>`<circle cx="${x}" cy="${y}" r="9" fill="${G1}"/>`).join('')}`,
    ()=>`<path d="M-3 0 Q-2 -26 -8 -46 M3 0 Q4 -30 10 -50 M0 -30 v-26" stroke="#795548" stroke-width="6" fill="none" stroke-linecap="round"/>${[[-22,-54,16],[20,-56,16],[0,-72,20],[-10,-62,15],[12,-68,15]].map(([x,y,r],i)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${i%2?'#689f38':'#7cb342'}"/>`).join('')}<circle cx="-6" cy="-76" r="7" fill="#9ccc65" opacity=".7"/>`,
    ()=>glow(-62,40)+`<path d="M-3 0 Q-2 -26 -8 -46 M3 0 Q4 -30 10 -50 M0 -30 v-26" stroke="#795548" stroke-width="6" fill="none" stroke-linecap="round"/>${[[-24,-58,17],[22,-60,17],[0,-78,22],[-11,-66,16],[13,-72,16]].map(([x,y,r],i)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${i%2?'#689f38':'#7cb342'}"/>`).join('')}${[[-24,-52],[20,-50],[-4,-62],[10,-82],[-16,-78]].map(([x,y])=>`<g transform="translate(${x} ${y})"><ellipse cy="2" rx="4.5" ry="6" fill="#ffca28"/><path d="M-5 -2 h10 q0 -5 -5 -5 q-5 0 -5 5z" fill="#a1704a"/></g>`).join('')}${face(-66,.9)}`]},
   kristall:{c:'#4dd0e1',st:[
    ()=>'',()=>sprout('#80cbc4'),
    ()=>`<path d="M0 0 v-30" stroke="#4db6ac" stroke-width="3"/>${lf(0,-10,-150,14,5,'#80cbc4')}${lf(0,-18,-30,14,5,'#80cbc4')}<path d="M-4 -30 l4 -12 l4 12z" fill="#b2ebf2"/>`,
    ()=>`<path d="M0 0 C-2 -24 2 -44 0 -60" stroke="#4db6ac" stroke-width="3.5" fill="none"/>${lf(0,-14,-155,18,6,'#80cbc4')}${lf(0,-26,-25,18,6,'#80cbc4')}${lf(0,-40,-150,15,5,'#80cbc4')}<g transform="translate(0 -60)">${[-30,0,30].map(r=>`<path transform="rotate(${r})" d="M-5 0 l5 -18 l5 18z" fill="#b2ebf2" stroke="#4dd0e1"/>`).join('')}</g>`,
    ()=>glow(-66,32)+`<circle cy="-66" r="26" fill="#ce93d8" opacity=".25"/><path d="M0 0 C-2 -24 2 -44 0 -60" stroke="#4db6ac" stroke-width="3.5" fill="none"/>${lf(0,-14,-155,18,6,'#80cbc4')}${lf(0,-26,-25,18,6,'#80cbc4')}<g transform="translate(0 -60)">${[-60,-30,0,30,60].map((r,i)=>`<path transform="rotate(${r})" d="M-6 0 l6 -24 l6 24z" fill="${i%2?'#e1bee7':'#b2ebf2'}" stroke="${i%2?'#ba68c8':'#26c6da'}" stroke-width="1.5"/>`).join('')}<circle r="7" fill="#fff59d"/></g>${face(-60,.7)}${sp(-22,-86)}${sp(24,-78,.8)}`]},
   seerose:{c:'#f48fb1',st:[
    ()=>'',()=>`<ellipse cy="-2" rx="12" ry="4" fill="#43a047"/>`,
    ()=>`<ellipse cx="-8" cy="-2" rx="16" ry="5" fill="#43a047"/><path d="M-8 -2 L8 -3 L6 1Z" fill="#4fb3e8"/><ellipse cx="12" cy="-1" rx="10" ry="3.5" fill="#66bb6a"/>`,
    ()=>`<ellipse cx="-10" cy="-2" rx="20" ry="6" fill="#43a047"/><path d="M-10 -2 L10 -3 L8 2Z" fill="#4fb3e8"/><ellipse cx="16" cy="-1" rx="12" ry="4" fill="#66bb6a"/><path d="M2 -4 q-4 -10 0 -16 q4 6 0 16" fill="#f8bbd0"/>`,
    ()=>glow(-14,30)+`<ellipse cx="-12" cy="-2" rx="22" ry="6.5" fill="#43a047"/><path d="M-12 -2 L10 -3 L8 2Z" fill="#4fb3e8"/><ellipse cx="18" cy="-1" rx="12" ry="4" fill="#66bb6a"/><g transform="translate(0 -6)">${[-70,-35,0,35,70].map((r,i)=>`<path transform="rotate(${r})" d="M0 0 Q-6 -10 0 -22 Q6 -10 0 0Z" fill="${i%2?'#f48fb1':'#f8bbd0'}"/>`).join('')}<circle cy="-4" r="4" fill="#ffd54f"/></g>${face(-14,.8)}`]}};
  function P18(k,st){const p=PL[k];return (k==='seerose'?'':mound)+(st===1?sign(p.c):'')+(p.st[st-1]?p.st[st-1]():'')+(st===5?sp(-26,-40)+sp(28,-56,.8):'')}
  const spike=(n,h,c1,c2)=>[...Array(n)].map((_,i)=>{const a=-90+(i-(n-1)/2)*(140/(n-1));return `<path transform="rotate(${a+90})" d="M-4 0 Q-2 ${-h*.6} 0 ${-h} Q2 ${-h*.6} 4 0Z" fill="${i%2?c1:c2}"/>`}).join('');
  PL.ananas={c:'#fbc02d',st:[()=>'',()=>`<g>${spike(3,14,'#66bb6a','#43a047')}</g>`,()=>`<g>${spike(7,30,'#66bb6a','#43a047')}</g>`,
   ()=>`<g>${spike(9,42,'#66bb6a','#43a047')}</g><g transform="translate(0 -34)"><ellipse rx="11" ry="14" fill="#c0ca33"/>${[-6,0,6].map(x=>[-6,0,6].map(y=>`<path d="M${x-2} ${y} l2 -2 l2 2 l-2 2z" fill="#9e9d24"/>`).join('')).join('')}<g transform="translate(0 -12)">${spike(5,12,'#66bb6a','#43a047')}</g></g>`,
   ()=>glow(-50,34)+`<g>${spike(9,42,'#66bb6a','#43a047')}</g><g transform="translate(0 -42)"><ellipse rx="16" ry="21" fill="#fbc02d"/><ellipse rx="16" ry="21" fill="url(#none)"/>${[-9,0,9].map(x=>[-12,-4,4,12].map(y=>`<path d="M${x-3} ${y} l3 -3 l3 3 l-3 3z" fill="#f57f17" opacity=".7"/>`).join('')).join('')}<g transform="translate(0 -19)">${spike(7,22,'#66bb6a','#2e7d32')}</g></g>${face(-40,1)}`]};
  PL.erdbeere={c:'#e53935',st:[()=>'',()=>sprout(G1),
   ()=>[[-14,-10],[0,-16],[14,-10]].map(([x,y])=>`<path d="M0 0 Q${x*.4} ${y*.5} ${x} ${y}" stroke="${G2}" stroke-width="2.5" fill="none"/>${[0,120,240].map(r=>lf(x,y,r-90,9,5,G1)).join('')}`).join(''),
   ()=>[[-22,-14],[-8,-24],[8,-26],[22,-14]].map(([x,y])=>`<path d="M0 0 Q${x*.4} ${y*.5} ${x} ${y}" stroke="${G2}" stroke-width="2.5" fill="none"/>${[0,120,240].map(r=>lf(x,y,r-90,12,6,G1)).join('')}`).join('')+[[-26,-4],[24,-2],[0,-6]].map(([x,y])=>`<g transform="translate(${x} ${y})">${[0,72,144,216,288].map(r=>`<ellipse rx="2.6" ry="4" cy="-3" fill="#fff" transform="rotate(${r})"/>`).join('')}<circle r="2" fill="#fdd835"/></g>`).join(''),
   ()=>glow(-16,34)+[[-24,-18],[-8,-28],[8,-30],[24,-18]].map(([x,y])=>`<path d="M0 0 Q${x*.4} ${y*.5} ${x} ${y}" stroke="${G2}" stroke-width="2.5" fill="none"/>${[0,120,240].map(r=>lf(x,y,r-90,13,6,G1)).join('')}`).join('')+[[-28,-6,1],[26,-4,1],[-12,-4,.85],[12,-6,.9]].map(([x,y,k])=>`<g transform="translate(${x} ${y}) scale(${k})"><path d="M-9 -10 Q-10 4 0 10 Q10 4 9 -10Z" fill="#e53935"/>${[[-4,-4],[3,-6],[0,2],[5,0],[-5,3]].map(([a,b2])=>`<ellipse cx="${a}" cy="${b2}" rx=".9" ry="1.3" fill="#fff59d"/>`).join('')}<path d="M-8 -10 l4 -4 l4 3 l4 -3 l4 4z" fill="#43a047"/></g>`).join('')+face(-6,.75)]};
  const KEY = { sonnenblume: 'sonne', walderdbeere: 'erdbeere' };
  window.FPPLANTS = { svg: (k, st) => (PL[KEY[k] || k] ? P18(KEY[k] || k, Math.max(1, Math.min(5, st))) : ''), color: (k) => (PL[KEY[k] || k] || {}).c || '#8bc34a' };
})();
