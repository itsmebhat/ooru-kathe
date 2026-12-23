// Heads, bodies, Manjanna. Local origin of a body = between the feet; of a head = its centre.
const HAIR='#1f1822';
// o: skin, sd(shade), hair, must, lid 0..1, look [x,y], brow -1 sad..1 angry, by brow lift, mouth, blush, specs, wr(wrinkles)
function head(o){ const c=o.skin||SKIN, d=o.sd||SKD, lk=o.look||[0,0], lid=o.lid??.12, h=o.hair||'short', hc=o.hc||HAIR, X=lk[0]*7, Y=lk[1]*5;
 if(h==='bun'||h==='oldbun') F(ell(o.bx??70,-112,46,42),hc,8); if(h==='braid') F('M70,-40 C150,0 130,120 110,180 C90,190 84,170 86,150 C90,90 90,40 50,20Z',hc,8);
 for(const q of [-1,1]) F(ell(q*106,6,24,28),c,8,()=>L(`M${q*110},-6 q${q*-14},12 0,24`,d,6));
 F(o.shape||'M-104,-30 C-108,-128 108,-128 104,-30 C108,50 84,128 0,130 C-84,128 -108,50 -104,-30Z',c,9,()=>{ x.fillStyle=d; x.globalAlpha=.32; x.fill(PP('M50,-140 H140 V140 H-60 C70,110 96,10 50,-140Z')); x.globalAlpha=1; HT('M64,-140 H140 V140 H-40 C80,110 104,10 64,-140Z',d,4.5,15);
  if(o.blush!==0) for(const q of [-1,1]) HT(ell(q*68+X,42,24,17),'#e2543a',3.6,12,o.blush||.7);
  if(o.beard) F('M-110,20 C-80,60 -50,50 0,54 C50,50 80,60 110,20 V140 H-110Z',hc,0); });
 const m=o.mouth||'smile', my=o.must==='big'?92:74; at(X*.8,Y*.6,1,0,()=>{
  if(m==='smile') L(`M-32,${my-4} Q0,${my+22} 32,${my-4}`,INK,8); else if(m==='smirk') L(`M-22,${my+6} Q14,${my+14} 38,${my-10}`,INK,8); else if(m==='flat') L(`M-26,${my+4} H26`,INK,8); else if(m==='sad') L(`M-28,${my+14} Q0,${my-10} 28,${my+14}`,INK,8); else if(m==='wavy') L(`M-34,${my+6} q11,-14 22,0 t22,0 t22,0`,INK,8);
  else if(m==='whistle') F(ell(0,my+6,11,12),'#5a1a1e',7); else if(m==='o') F(ell(0,my+8,19,23),'#5a1a1e',8); else if(m==='jaw') F(`M-34,${my-16} H34 L30,${my+66} Q0,${my+92} -30,${my+66}Z`,'#5a1a1e',9,()=>{ F(ell(0,my+76,30,26),'#e8606a',0); F(rr(-40,my-20,80,17),'#fff',0); });
  else if(m==='open'||m==='grin') F(`M-46,${my-12} H46 Q42,${my+36} 0,${my+38} Q-42,${my+36} -46,${my-12}Z`,m==='grin'?'#fff':'#5a1a1e',8,()=>{ if(m==='grin'){ L(`M-50,${my+10} H50 M-22,${my-14} V${my+40} M0,${my-14} V${my+40} M22,${my-14} V${my+40}`,INK,4); } else { F(ell(0,my+38,30,20),'#e8606a',0); F(rr(-46,my-14,92,13),'#fff',0); } });
  else if(m==='chew') L(`M-20,${my+4+S((o.t||0)*18)*5} Q0,${my+14} 20,${my+4-S((o.t||0)*18)*5}`,INK,8); });
 // eyes
 for(const q of [-1,1]) at(q*42+X*.7,-12+Y*.6,1,0,()=>{ if(lid>=.95){ L(o.happy?'M-24,4 Q0,-22 24,4':'M-24,0 Q0,16 24,0',INK,8); return; } const e=ell(0,0,o.ew||25,(o.ew||25)*1.12), r=o.pr||12.5; F(e,'#fff',0,()=>{ F(ell(lk[0]*11,lk[1]*11+2,r),INK,0); F(ell(lk[0]*11+4.5,lk[1]*11-3,r*.34),'#fff',0); if(lid>0){ const Yl=-30+lid*58; F(pl(-40,-40,40,-40,40,Yl+q*(o.lidA||0)*8,-40,Yl-q*(o.lidA||0)*8),c,0,()=>0); L(`M-40,${Yl-q*(o.lidA||0)*8} L40,${Yl+q*(o.lidA||0)*8}`,INK,8); } }); L(e,INK,7); });
 for(const q of [-1,1]){ const b=o.brow||0, y=-56-(o.by||0)*16+Y*.6; L(`M${q*66+X*.7},${y-b*13+4} Q${q*42+X*.7},${y-12} ${q*20+X*.7},${y+b*15}`,o.bc||hc,o.must==='big'?15:11); }
 F(`M${-17+X},20 C${-26+X},42 ${26+X},42 ${17+X},20`,c,0); L(`M${-15+X},16 C${-26+X},40 ${26+X},40 ${15+X},16`,d,7);
 if(o.must==='big') at(X,Y*.5+3,1,0,()=>F('M0,46 C-18,30 -50,34 -74,52 C-90,62 -108,54 -106,32 C-128,64 -104,92 -72,86 C-44,84 -18,78 0,64 C18,78 44,84 72,86 C104,92 128,64 106,32 C108,54 90,62 74,52 C50,34 18,30 0,46Z',hc,5,()=>L('M-86,72 Q-50,72 -20,54 M86,72 Q50,72 20,54','#5a5a86',5)));
 if(o.must==='thin') at(X,Y*.5,1,0,()=>F('M0,52 C-20,42 -44,48 -56,64 C-30,62 -14,64 0,60 C14,64 30,62 56,64 C44,48 20,42 0,52Z',hc,0));
 if(o.wr) L('M-86,22 q12,10 26,10 M86,22 q-12,10 -26,10 M-30,-84 q30,-9 60,0',d,5);
 // hair
 if(h==='curly'){ for(const [a,b,r] of [[-100,-46,30],[-92,-88,34],[-58,-118,38],[-14,-130,40],[34,-128,40],[74,-106,36],[98,-70,32],[102,-38,24],[-34,-100,30],[14,-104,32],[52,-96,28]]) F(ell(a,b,r),hc,0); L('M-70,-128 q18,-20 40,-14 M6,-152 q22,-8 40,8 M66,-124 q18,4 22,20','#5a5a86',7); }
 else if(h==='short'||h==='boy') { F(h==='boy'?'M-110,-14 C-124,-150 124,-160 110,-14 C100,-50 88,-66 72,-74 C60,-56 40,-60 30,-76 C10,-54 -14,-58 -24,-76 C-44,-56 -74,-70 -80,-72 C-94,-56 -102,-40 -110,-14Z':'M-110,-10 C-122,-150 122,-150 110,-10 C104,-50 90,-78 50,-84 C10,-88 -50,-92 -80,-66 C-98,-50 -104,-30 -110,-10Z',hc,7); L('M-60,-112 q34,-24 72,-18','#5a5a86',7); }
 else if(h==='modern'){ F('M-110,-10 C-116,-60 -112,-90 -104,-104 C-110,-160 -40,-186 40,-174 C110,-170 134,-120 112,-86 C112,-60 112,-30 110,-10 C102,-40 100,-60 88,-78 C30,-70 -50,-74 -84,-88 C-98,-70 -104,-40 -110,-10Z',hc,7); L('M-60,-134 q50,-30 110,-14','#5a5a86',7); }
 else if(h==='bun'||h==='oldbun'||h==='braid'){ F('M-110,0 C-122,-150 122,-150 110,0 C104,-50 70,-84 0,-100 C-70,-84 -104,-50 -110,0Z',hc,7); L('M0,-126 V-102',o.old?'#8d8794':'#5a5a86',5); }
 else if(h==='bald') { F('M-112,0 C-124,-30 -116,-62 -100,-76 C-98,-50 -102,-30 -98,-6Z',hc,6); F('M112,0 C124,-30 116,-62 100,-76 C98,-50 102,-30 98,-6Z',hc,6); L('M-40,-98 q24,-14 46,-10','#ffffff',8); }
 if(o.wrap){ F('M-114,-44 C-124,-150 124,-150 114,-44 C60,-78 -60,-78 -114,-44Z',o.wrap,8,()=>{ HT('M0,-160 H130 V-30 H20Z',INK,3,15,.5); L('M-100,-70 Q0,-128 100,-84 M-80,-104 Q0,-140 70,-118',INK,5); }); F('M96,-70 q50,-24 54,14 q-26,-6 -48,8Z',o.wrap,7); }
 if(o.specs) for(const q of [-1,1]){ L(ell(q*43+X*.7,-10,35),'#7a4b1e',7); if(q>0) L('M-9,-12 Q0,-20 9,-12','#7a4b1e',7); }
 if(o.sweat) for(const [a,b] of [[-124,-60],[122,-84],[134,-30]]) F(`M${a},${b-20} q14,20 0,28 q-14,-8 0,-28Z`,'#bfe8f5',5); }
// two-bone arm. bend=+1/-1 elbow side. hand: fist open flat point none
function arm(sx,sy,hx,hy,bend,w,u,f,c,hand='fist',sl,lw=9){ let dx=hx-sx,dy=hy-sy,d=Math.hypot(dx,dy)||1; const m=u+f; if(d>m*.995){ const k=m*.995/d; hx=sx+dx*k; hy=sy+dy*k; dx*=k; dy*=k; d=m*.995; } if(!bend){ const up=Math.abs(dx)>Math.abs(dy)*1.2; bend=up?(dx>0?1:-1):((dy>0?1:-1)*(sx<0?1:-1)); } const a=Math.acos(cl((u*u+d*d-f*f)/(2*u*d),-1,1)), g=Math.atan2(dy,dx)+bend*a, ex=sx+u*Math.cos(g), ey=sy+u*S(g), fa=Math.atan2(hy-ey,hx-ex)/D;
 const P=`M${sx},${sy} L${ex},${ey} L${hx},${hy}`; L(P,INK,w+lw*2); L(P,c,w); { x.save(); x.globalAlpha=.35; L(`M${ex},${ey+w*.26} L${hx},${hy+w*.26}`,'#6b3318',w*.3); x.restore(); }
 if(sl){ const k=.62, qx=lp(sx,ex,k),qy=lp(sy,ey,k); x.lineCap='butt'; L(`M${sx},${sy} L${qx},${qy}`,INK,w*1.24+lw*2); L(`M${sx},${sy} L${qx},${qy}`,sl,w*1.24); }
 const z=w*.62; at(hx,hy,z/40,fa,()=>{ if(hand==='none') return; if(hand==='fist'){ F('M-18,-36 C16,-48 50,-38 50,0 C50,38 16,48 -18,36 C-30,20 -30,-20 -18,-36Z',c,lw*40/z); L('M24,-18 h22 M26,2 h24 M22,20 h22',INK,5); } else if(hand==='point'){ F('M-18,-34 C10,-44 30,-36 34,-20 L92,-20 Q102,-8 92,2 L42,4 C46,34 16,44 -18,34 C-30,20 -30,-20 -18,-34Z',c,lw*40/z); } else { F('M-20,-32 L10,-40 L14,-66 Q28,-72 32,-60 L34,-36 L84,-34 Q94,-26 84,-18 L46,-14 L94,-6 Q102,4 92,10 L46,8 L84,22 Q88,32 78,36 L40,30 L-20,34Z',c,lw*40/z); } }); return [hx,hy,fa]; }
function checks(c1,c2,c3,X0,Y0,X1,Y1,g=46){ x.fillStyle=c2; for(let X=X0;X<X1;X+=g) x.fillRect(X,Y0,g*.34,Y1-Y0); x.globalAlpha=.75; for(let Y=Y0;Y<Y1;Y+=g) x.fillRect(X0,Y,X1-X0,g*.34); x.globalAlpha=1; x.fillStyle=c3; for(let X=X0+g*.62;X<X1;X+=g) x.fillRect(X,Y0,4,Y1-Y0); for(let Y=Y0+g*.62;Y<Y1;Y+=g) x.fillRect(X0,Y,X1-X0,4); }
const foot=(X,Y,q,c)=>F(`M${X-34*q},${Y-44} C${X-46*q},${Y+2} ${X-30*q},${Y+6} ${X},${Y+6} H${X+60*q} C${X+92*q},${Y+4} ${X+84*q},${Y-26} ${X+50*q},${Y-34} L${X+30*q},${Y-50}Z`,c,9,()=>L(`M${X+60*q},${Y+6} v-14 M${X+42*q},${Y+6} v-12`,INK,5));
// Manjanna. o: walk(phase or null), L/R hands [x,y], bL/bR bends, hand, f(face), sq squash, sit, tw belly wobble, head [dx,dy,r]
function manj(X,Y,s,o={}){ const st=o.walk!=null, w=o.walk||0, bob=st?Math.abs(S(w))*16:0, br=S((o.t||0)*2.4)*5, hd=o.head||[0,0,0]; at(X,Y,[s*(o.flip?-1:1)*(1+(o.sq||0)*.5),s*(1-(o.sq||0))],o.r||0,()=>{
 if(!o.noshadow) { x.globalAlpha=.32; F(ell(0,8,o.sit?420:290,o.sit?44:34),INK,0); x.globalAlpha=1; }
 const la=st?S(w)*70:0, l1=st?Math.max(0,S(w+PI/2))*46:0, l2=st?Math.max(0,-S(w+PI/2))*46:0; if(!o.sit){ for(const [bx,a,l,q] of [[-92,la,l1,-1],[92,-la,l2,1]]){ const q2=o.face?1:q; L(`M${bx},-190 L${bx+a},${-50-l}`,INK,112); L(`M${bx},-190 L${bx+a},${-50-l}`,SKIN,94); foot(bx+a,-l,q2,SKIN); } }
 at(0,-bob,1,0,()=>{ const cu=o.cu||'#2d86b8', cw=o.cw||'#f3e6c4', cd=o.cd||'#123c5c'; if(o.sit){ for(const q of [-1,1]) { F(`M${q*30},-200 C${q*200},-210 ${q*400},-140 ${q*390},-60 C${q*380},10 ${q*200},6 ${q*20},0Z`,cu,10,()=>{ checks(cu,cw,cd,-420,-230,420,20); HT('M-420,-60 H420 V20 H-420Z','#123c5c',5,17); }); } for(const q of [-1,1]) at(q*110,-14,1,q*-8,()=>foot(0,0,-q,SKIN)); }
  else F(`M-215,-440 C-250,-330 ${-262+la*.3},-240 ${-250+la*.4},-140 Q-120,-112 0,-128 T${250-la*.4},-140 C${262-la*.3},-240 250,-330 215,-440Z`,cu,10,()=>{ checks(cu,cw,cd,-280,-450,280,-100); HT('M40,-450 H290 V-100 H-40 Q100,-250 40,-450Z','#123c5c',5,17); L('M-10,-430 Q-40,-260 -20,-120',INK,7); o.apron&&o.apron(); });
  at(0,o.sit?200:0,1,0,()=>{ const bx=250+br*.6;
  const back=o.back||[]; for(const q of back) q();
  F(`M-80,-800 C-150,-790 -262,-786 -288,-700 C-300,-640 -250,-610 ${-bx},-540 C-268,-470 -240,-420 -190,-404 Q0,-376 190,-404 C240,-420 268,-470 ${bx},-540 C250,-610 300,-640 288,-700 C262,-786 150,-790 80,-800Z`,SKIN,11,()=>{ x.fillStyle=SKD; x.globalAlpha=.3; x.fill(PP('M120,-820 H320 V-380 H-60 C160,-420 210,-600 120,-820Z')); x.globalAlpha=1; HT('M150,-820 H320 V-380 H-20 C190,-430 230,-600 150,-820Z',SKD,6,19); L('M-150,-640 Q-70,-596 -8,-642 Q70,-596 150,-640',SKD,8); L('M0,-690 V-650',SKD,7); F(ell(0,-470+br*.5,11,15),SKD,0); L('M-120,-430 Q0,-400 120,-430',SKD,6); o.vest&&o.vest(); });
  F('M-210,-424 Q0,-380 210,-424 L214,-392 Q0,-346 -214,-392Z','#f3e6c4',8);
  // towel on the shoulder
  if(!o.noTowel) F(`M96,-806 C150,-826 224,-800 236,-760 L${226+S((o.t||0)*3)*6},-520 L124,-528 L112,-740Z`,'#fff4dc',9,()=>{ for(const q of [-560,-590]) x.fillStyle='#d9412b', x.fillRect(90,q,190,16); L('M176,-790 L172,-520','#d8c49a',6); HT('M170,-820 H260 V-500 H190Z','#d8b98a',4,15); }); if(!o.noTowel) for(let i=0;i<6;i++) L(`M${130+i*18},-524 v20`,INK,5);
  const c=()=>{ for(const [q,h,b,hn] of [[-1,o.L||[-330,-400],o.bL,o.hL],[1,o.R||[330,-400],o.bR,o.hR]]) arm(q*258,-706,h[0],h[1],b,104,232,236,SKIN,hn||'fist',null,10); };
  if(o.armsBack) c(); o.mid&&o.mid(); 
  F('M-66,-840 V-790 Q0,-752 66,-790 V-840Z',SKIN,0); L('M-66,-812 V-792 Q0,-750 66,-792 V-812',SKD,7);
  if(!o.noHead) at(hd[0],-900+hd[1]+br*.4,1.12,hd[2],()=>head({hair:'curly',must:'big',lid:.36,by:.3,t:o.t,...o.f}));
  if(!o.armsBack) c(); o.front&&o.front(); }); }); }); }
// other people. o: skin, sh(shirt), lun(lower), dress: lungi saree pants kid, f(head opts), L/R hands, walk, bust
function person(X,Y,s,o={}){ const c=o.skin||'#a9683c', d=o.sd||'#7a4426', st=o.walk!=null,w=o.walk||0,la=st?S(w)*46:0,l1=st?Math.max(0,S(w+PI/2))*34:0,l2=st?Math.max(0,-S(w+PI/2))*34:0,bob=st?Math.abs(S(w))*12:S((o.t||0)*3+X)*1.5; const dr=o.dress||'lungi', kid=dr==='kid'; at(X,Y,[s*(o.flip?-1:1),s],o.r||0,()=>{ if(!o.noshadow){ x.globalAlpha=.3; F(ell(0,6,130,18),INK,0); x.globalAlpha=1; }
 if(o.legs){ for(const [a,b,e,g] of o.legs) { L(`M${a},-190 L${b},${e} L${g[0]},${g[1]}`,INK,62); L(`M${a},-190 L${b},${e} L${g[0]},${g[1]}`,dr==='pants'?(o.lun||'#34507e'):c,46); at(g[0],g[1]+22,.62,g[2]||0,()=>foot(0,0,1,dr==='pants'?'#f4f4f4':c)); } } else for(const [bx,a,l,q] of [[-38,la,l1,-1],[38,-la,l2,1]]){ const pc=dr==='pants'?(o.lun||'#34507e'):c; L(`M${bx},-170 L${bx+a},${-26-l}`,INK,62); L(`M${bx},-170 L${bx+a},${-26-l}`,pc,46); at(bx+a,-l,.62,0,()=>foot(0,0,st?1:q,dr==='pants'?'#f4f4f4':c)); }
 at(0,-bob,1,o.lean||0,()=>{ const lc=o.lun||'#e8dcc0', sh=o.sh||'#e9a23b';
  if(dr==='saree') F(`M-84,-270 C-110,-180 -124,-70 ${-126+la*.2},-14 Q0,10 ${126-la*.2},-14 C124,-70 110,-180 84,-270Z`,lc,8,()=>{ for(let i=-2;i<3;i++) L(`M${i*20},-270 L${i*46},0`,o.l2||INK,4); x.fillStyle=o.b||'#f5c542'; x.fillRect(-140,-34,280,20); HT('M20,-280 H140 V10 H0Z',INK,3.4,14,.5); });
  else if(dr==='pants'||kid) F('M-88,-270 H88 L84,-150 H8 L0,-190 L-8,-150 H-84Z',lc,8); else F(`M-88,-270 C-104,-200 -106,-140 -100,-84 Q0,-66 100,-84 C106,-140 104,-200 88,-270Z`,lc,8,()=>{ if(o.chk) checks(lc,o.chk,INK,-120,-290,120,-60,38); L('M-6,-270 Q-20,-160 -10,-80',INK,5); HT('M20,-280 H130 V-60 H0Z',INK,3.2,14,.45); });
  const T='M-40,-452 C-90,-446 -112,-420 -108,-380 L-92,-256 Q0,-236 92,-256 L108,-380 C112,-420 90,-446 40,-452Z'; F(T,o.bare?c:sh,8,()=>{ HT('M36,-470 H130 V-230 H0 Q60,-340 36,-470Z',o.bare?d:INK,3.6,14,o.bare?1:.45); if(o.bare) L('M-60,-352 q30,16 54,0 M6,-352 q26,16 54,0',d,5); else if(dr!=='saree'&&!o.tee) L('M0,-450 V-250 M-22,-452 L0,-420 L22,-452',INK,5); if(dr==='saree') F('M-112,-420 L-30,-456 C30,-400 90,-320 100,-240 L-20,-240 C-40,-320 -70,-380 -112,-400Z',lc,6,()=>L('M-104,-414 C-30,-390 20,-300 30,-240',o.b||'#f5c542',13)); });
  if(o.towel) F('M34,-456 C60,-464 88,-450 92,-430 L90,-320 L44,-322Z',o.towel,6);
  L('M0,-470 V-446',INK,58); L('M0,-470 V-440',c,44); o.mid&&o.mid();
  const c1=()=>{ for(const [q,h,b,hn] of [[-1,o.L||[-128,-230],o.bL,o.hL],[1,o.R||[128,-230],o.bR,o.hR]]) arm(q*96,-412,h[0],h[1],b,40,o.al||118,o.al||118,c,hn||'fist',o.bare?null:sh,8); }; if(o.armsBack) c1(); const H=o.head||[0,0,0]; at(H[0],-556+H[1],o.hs||.86,H[2],()=>head({skin:c,sd:d,t:o.t,...o.f})); if(!o.armsBack) c1(); o.front&&o.front(); }); }); }
const mix=(a,b)=>({...a,...b,f:{...a.f,...(b.f||{})}});
// ---- cast of this reel, all invented
const THIN='M-92,-34 C-96,-128 96,-128 92,-34 C94,40 62,142 0,144 C-62,142 -94,40 -92,-34Z';
const CALM={lid:.32,lidA:-.7,brow:.3};
const KEEP={lun:'#f0e0b8',sh:'#2b4a9e',skin:'#9c6238',sd:'#6e3f22',f:{hair:'short',must:'thin',wrap:'#8a2233',shape:THIN,...CALM}};
// the treasury keeper: thin, gold belt, huge key on it (nokey hides it)
function keeper(X,Y,s,o={}){ const fr=o.front; at(X,Y,[.84,1],0,()=>person(0,0,s,mix(KEEP,{...o,front:()=>{ F('M-96,-282 Q0,-258 96,-282 L98,-248 Q0,-222 -98,-248Z','#f5b93a',7,()=>HT('M10,-290 H110 V-220 H0Z','#a8661a',3.4,13)); if(!o.nokey) key(62+S((o.t||0)*4)*3,-160,.25,10+S((o.t||0)*4)*7); fr&&fr(); }}))); }
const AUNTY={dress:'saree',lun:'#8a2233',sh:'#e0a32e',b:'#f5c542',skin:'#a96a3e',sd:'#774425',f:{hair:'bun',...CALM}};
const BOY={dress:'kid',lun:'#2b4a9e',sh:'#f5b93a',tee:1,skin:'#a9683c',hs:1.02,f:{hair:'boy'}};
const YM={dress:'pants',lun:'#22305f',sh:'#f0f0f0',tee:1,skin:'#a9683c',f:{hair:'modern'}};
const GIRL={dress:'pants',lun:'#22305f',sh:'#c23a4f',tee:1,skin:'#b77a4c',sd:'#86512f',f:{hair:'braid'}};
const SAIL=[{dress:'pants',lun:'#e6d7b2',sh:'#2b4a9e',skin:'#8f5a38',sd:'#643a22',f:{hair:'short',must:'thin',wrap:'#f0e0b8'}},{dress:'pants',lun:'#3c5566',sh:'#f0e4cc',skin:'#a9683c',f:{hair:'curly'}},{dress:'pants',lun:'#7d5a3a',sh:'#8a2233',skin:'#b77a4c',sd:'#86512f',f:{hair:'short',beard:1,wrap:'#f5b93a'}}];
// big men share one body: the cook (striped vest, scarf, apron) and the wrestler (bare, maroon cloth)
const cook=(X,Y,s,o={})=>manj(X,Y,s,{cu:'#22305f',cw:'#22305f',cd:'#141c3d',noTowel:1,vest:()=>{ F('M-170,-830 L-150,-600 Q-262,-560 -280,-380 H280 Q262,-560 150,-600 L170,-830 H90 Q0,-640 -90,-830Z','#f7ecd0',8,()=>{ for(let i=0;i<8;i++) L(`M-300,${-690+i*44} Q0,${-660+i*44} 300,${-690+i*44}`,'#2b4a9e',15); HT('M120,-830 H320 V-370 H0 Q190,-500 120,-830Z',INK,4,17,.35); }); },apron:()=>F('M-130,-450 H130 L150,-150 Q0,-120 -150,-150Z','#f7ecd0',8,()=>{ HT('M20,-450 H170 V-120 H0Z','#c9a86a',4,16); F(ell(-60,-250,26,18),'#e2743a',0); }),...o,f:{hair:'short',must:'big',beard:1,wrap:'#8a2233',lid:.2,...o.f}});
const wrestler=(X,Y,s,o={})=>manj(X,Y,s,{cu:'#8a2233',cw:'#a83245',cd:'#5a1220',noTowel:1,...o,f:{hair:'bald',must:'big',lid:.2,brow:.5,...o.f}});
