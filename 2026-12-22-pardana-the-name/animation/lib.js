// Living letters kit: glyph actors, people, props. Everything returns an SVG string and is a pure function of its inputs.
(function (G) {
const K = G.K, { mix, P, L, rng } = K, GL = G.GLYPHS;
const C = { red:'#B2452F', brick:'#A83F2C', green:'#3E7A4A', leaf:'#4F8F4E', tur:'#EDAE34', sea:'#2F7E94', cream:'#FBEBCB', ink:'#1C1A24', gold:'#F7BE3B', night:'#1B2A44', orange:'#E8743B', pink:'#E77A8A' };
const n1 = v => Math.round(v*10)/10, n3 = v => Math.round(v*1000)/1000;
const cl = (v,a=0,b=1) => Math.max(a,Math.min(b,v)), sg = (t,a,d) => cl((t-a)/d), lp = (a,b,k) => a+(b-a)*k;
const eo = k => 1-Math.pow(1-k,3), ei = k => k*k*k, io = k => k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2;
const bk = (k,s=1.9) => k<=0?0:1+(s+1)*Math.pow(k-1,3)+s*Math.pow(k-1,2);
const sq = (t,a,amp=.28,w=16,d=5) => t<a?0:amp*Math.exp(-(t-a)*d)*Math.cos((t-a)*w); // squash wobble after an impact at a
const T = (inner,x=0,y=0,o={}) => `<g transform="translate(${n1(x)} ${n1(y)})${o.r?` rotate(${n1(o.r)})`:''}${o.s!=null||o.sx!=null||o.sy!=null?` scale(${n3((o.s??1)*(o.sx??1))} ${n3((o.s??1)*(o.sy??1))})`:''}"${o.o!=null&&o.o<1?` opacity="${n3(o.o)}"`:''}>${inner}</g>`;
const CI = (x,y,r,f,e='') => `<circle cx="${n1(x)}" cy="${n1(y)}" r="${n1(r)}" fill="${f}" ${e}/>`;
const EL = (x,y,a,b,f,e='') => `<ellipse cx="${n1(x)}" cy="${n1(y)}" rx="${n1(a)}" ry="${n1(b)}" fill="${f}" ${e}/>`;
const R = (x,y,w,h,f,r=0,e='') => `<rect x="${n1(x)}" y="${n1(y)}" width="${n1(w)}" height="${n1(h)}" rx="${r}" fill="${f}" ${e}/>`;
const txt = (s,x,y,fs,f,o={}) => `<text x="${n1(x)}" y="${n1(y)}" font-family="Baloo" font-size="${fs}" text-anchor="${o.a||'middle'}" fill="${f}" ${o.st?`stroke="${o.st}" stroke-width="${o.sw||14}" stroke-linejoin="round" paint-order="stroke"`:''}>${s}</text>`;
const tag = (s,x,y,o={}) => { const fs=o.fs||40, w=o.w||s.length*fs*.56+44; return T(R(-w/2,-fs*.75,w,fs*1.4,o.bg||C.ink,fs*.7)+txt(s,0,fs*.31,fs,o.c||C.cream),x,y,o); };

// ---- letters. Cap height in glyph units ~ GL.H.b[3]
const CH = GL.H.b[3];
const code = c => 'g'+c.charCodeAt(0);
let defs = `<radialGradient id="gw"><stop offset="0" stop-color="#ffe3a0" stop-opacity=".95"/><stop offset=".4" stop-color="#ffc95c" stop-opacity=".38"/><stop offset="1" stop-color="#ffb52e" stop-opacity="0"/></radialGradient><radialGradient id="vig"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".22"/></radialGradient>`;
for (const c in GL) { const d=GL[c].d, i=code(c); defs += `<path id="${i}" d="${d}"/><clipPath id="c${i}"><path d="${d}"/></clipPath><path id="h${i}" fill-rule="evenodd" d="M-2000-2000H3000V2000H-2000Z ${d}"/>`; }
const eyes = (x,y,r,o={}) => { const op=o.open??1, g=o.gx||0, h=o.gy||0; let s='';
  for (const d of [-1,1]) { const cx=x+d*r*1.08; s += op<.15 ? L(`M${n1(cx-r*.8)} ${n1(y)}q${n1(r*.8)} ${n1(r*.6)} ${n1(r*1.6)} 0`,C.ink,r*.32) : EL(cx,y,r,r*1.12*op,'#fff')+CI(cx+g*r*.4,y+h*r*.4,r*.56*Math.min(1,op+.2),C.ink)+CI(cx+g*r*.4+r*.2,y+h*r*.4-r*.22,r*.19,'#fff');
    if (o.brow!=null) s += L(`M${n1(cx-r*.85)} ${n1(y-r*1.5-d*-o.brow*r*.5)}L${n1(cx+r*.85)} ${n1(y-r*1.5+d*-o.brow*r*.5)}`,C.ink,r*.3); } return s; };
const mouth = (x,y,w,sm,mo,col=C.ink) => mo>.05 ? P(`M${n1(x-w)} ${n1(y)}Q${n1(x)} ${n1(y-w*.25)} ${n1(x+w)} ${n1(y)}Q${n1(x+w*.8)} ${n1(y+w*(.5+mo*1.4))} ${n1(x)} ${n1(y+w*(.5+mo*1.4))}Q${n1(x-w*.8)} ${n1(y+w*(.5+mo*1.4))} ${n1(x-w)} ${n1(y)}Z`,'#5a1a1a')+EL(x,y+w*(.35+mo*1.05),w*.5,w*.28,'#e8736b')
  : L(`M${n1(x-w)} ${n1(y-sm*w*.35)}Q${n1(x)} ${n1(y+sm*w*.9)} ${n1(x+w)} ${n1(y-sm*w*.35)}`,col,Math.max(3,w*.3));
// one letter, origin = bottom centre; size = cap height px
function letter(c, x, y, size, col, o={}) { const g=GL[c]; if(!g) return ''; const k=size/CH, i=code(c), cx=(g.b[0]+g.b[2])/2, dk=o.dk||mix(col,C.ink,.5), dep=o.dep??9;
  let s=''; if(!o.flat) s+=`<use href="#${i}" fill="#120d14" opacity=".26" transform="translate(26 ${dep*7+22})"/>`;
  for(let q=dep;q>0;q--) s+=`<use href="#${i}" fill="${dk}" y="${q*7}"/>`;
  s+=`<use href="#${i}" fill="${col}"/><g clip-path="url(#c${i})"><use href="#h${i}" fill="${mix(col,'#ffffff',.55)}" opacity=".75" transform="translate(9 16)"/><use href="#h${i}" fill="${mix(col,C.ink,.4)}" opacity=".35" transform="translate(-14 -20)"/></g>`;
  if(o.eyes){ const e=o.eyes; s+=eyes(cx+(e.x||0),-CH*(e.at??.62),e.r||78,e); if(e.mouth) s+=mouth(cx+(e.x||0),-CH*(e.at??.62)+(e.my||150),e.mw||60,e.sm??1,e.mo||0); }
  return `<g transform="translate(${n1(x)} ${n1(y)}) rotate(${n1(o.r||0)}) scale(${n3(k*(o.sx??1)*(o.s??1))} ${n3(k*(o.sy??1)*(o.s??1))}) translate(${-cx} 0)"${o.o!=null&&o.o<1?` opacity="${n3(o.o)}"`:''}>${s}</g>`; }
const layout = (w,size,sp=1) => { const k=size/CH; let x=0; const p=[]; for(const c of w){ if(c===' '){x+=260*k;continue;} const g=GL[c], a=(g.b[2]-g.b[0]+58)*k*sp; p.push([c,x+a/2]); x+=a; } return [p.map(([c,q])=>[c,q-x/2]),x]; };
const fit = (w,size,max) => { const [,x]=layout(w,size); return x>max?size*max/x:size; };
// word: fn(i,n) -> {dx,dy,r,sx,sy,s,o,eyes,col}
const spots=(w,size,cx)=>layout(w,size)[0].map(([,q])=>cx+q);
function word(w,x,y,size,col,fn=()=>({}),o={}) { size=fit(w,size,o.max||880); const [p]=layout(w,size,o.sp); return p.map(([c,q],i)=>{ const a=fn(i,p.length)||{}; if(a.hide) return ''; return letter(c,x+q+(a.dx||0),y+(a.dy||0),size,a.col||(Array.isArray(col)?col[i%col.length]:col),Object.assign({},o,a)); }).join(''); }
// letters drop in one by one from a, and land with squash
const drop = (t,a,st=.055,h=700) => i => { const s=a+i*st, k=sg(t,s,.26); if(k<=0) return {hide:1}; const q=sq(t,s+.26,.3); return { dy:-h*(1-ei(k)*1)*(1-k), sy:1-(k<1?-.18*k:q), sx:1+(k<1?-.1*k:q*.7) }; };
const popIn = (t,a,st=.05) => i => { const k=sg(t,a+i*st,.34); return k<=0?{hide:1}:{ s:bk(k), r:(1-k)*(i%2?16:-16) }; };
const bob = (t,amp=8,sp=4) => i => ({ dy:Math.sin(t*sp+i*.9)*amp, r:Math.sin(t*sp*.8+i*1.3)*2.4 });
const both = (...fs) => i => { const o={}; for(const f of fs){ const a=f(i)||{}; for(const k in a) o[k] = k==='dy'||k==='dx'||k==='r' ? (o[k]||0)+a[k] : k==='s'||k==='sx'||k==='sy' ? (o[k]??1)*a[k] : a[k]; } return o; };
// The P: golden, round, with eyes, arms and little feet. Origin = feet.
function pee(x,y,size,t,o={}) { const w=size*.5, bl=(t*.37+.2)%1<.03?0:1; const st=o.walk?Math.sin(t*14)*size*.07:0;
  const lx=-size*.26, legs = o.noLegs?'':L(`M${lx-size*.06} ${-size*.05}V${n1(size*.13+Math.min(0,st))}h${-size*.06}M${lx+size*.09} ${-size*.05}V${n1(size*.13+Math.min(0,-st))}h${size*.06}`,'#8a5a12',size*.055);
  const ar = o.arms ? L(`M${n1(w*.62)} ${-size*.45}Q${n1(w*1.1)} ${n1(-size*(.45+o.arms*.1))} ${n1(w*1.25)} ${n1(-size*(.45+o.arms*.4))}M${n1(-w*.72)} ${-size*.45}Q${n1(-w*1.15)} ${n1(-size*(.42+o.arms*.1))} ${n1(-w*1.3)} ${n1(-size*(.45+o.arms*.4))}`,'#8a5a12',size*.055) : '';
  return T((o.glow?`<circle cx="0" cy="${-size*.5}" r="${size*1.25*o.glow}" fill="url(#gw)"/>`:'')+legs+ar+letter('P',0,0,size,C.gold,{dep:o.dep,dk:'#a8690f',eyes:{x:30,at:.66,r:100,open:(o.open??1)*bl,gx:o.gx||0,gy:o.gy||0,brow:o.brow,mouth:o.mouth!==0,my:190,mw:56,sm:o.sm??1,mo:o.mo||0}}),x,y-size*.13,{r:o.r,s:o.s,sx:o.sx,sy:o.sy,o:o.o}); }

// ---- the song bird, made of light. faces right
function bird(x,y,s,t,o={}) { const fl=o.fly?Math.sin(t*22)*42:Math.sin(t*3)*5, si=o.sing?(.5+.5*Math.sin(t*13)):0, b=o.fly?0:Math.sin(t*6)*3;
  let q=`<circle r="190" fill="url(#gw)" opacity="${o.glow??.9}"/>`+P('M-52 6L-118 -14L-104 14L-122 34L-48 34Z','#E08A1E')+P('M-62 0C-60 -52 -20 -70 14 -62C60 -52 70 -10 58 22C44 60 -40 62 -62 0Z','#FFD25E')+P('M-40 22C-14 52 34 48 54 24C44 62 -30 60 -40 22Z','#fff0bd','opacity=".8"');
  q+=T(P('M20 -14C-10 -34 -56 -22 -70 12C-40 26 4 24 20 -14Z','#F09A2A')+L('M-52 8Q-24 10 -4 -6','#C86F14',5),-4,4,{r:fl});
  q+=CI(30,-26,12,'#fff')+CI(33,-26,7.5,C.ink)+CI(35.5,-29,2.6,'#fff')+T(P('M0 -9L34 -2L0 4Z','#E3572B'),58,-16,{r:-si*24})+P('M58 -14L86 -8L58 -4Z','#B93F1C',`transform="rotate(${n1(si*22)} 58 -12)"`)+CI(20,-6,9,'#F5876A','opacity=".6"');
  if(!o.fly) q+=L('M-6 54v16M14 54v16','#B96A14',6);
  return T(q,x,y+b*s,{sx:s*(o.flip?-1:1),sy:s,r:o.r,o:o.o}); }
const note = (x,y,s,c,r=0,o=1) => T(EL(-10,20,15,11,c,'transform="rotate(-20 -10 20)"')+L('M3 17V-34Q22 -30 24 -10',c,8),x,y,{s,r,o});
function notes(t,x,y,a,n=5,o={}) { let s=''; for(let i=0;i<n;i++){ const p=((t-a)*.55+i/n)%1; if((t-a)*.55+i/n<1&&(t-a)<i/n*1.6) continue; s+=note(x+Math.sin(p*7+i*2)*50+(o.dx||0)*p+(i%2?60:-60)*p,y-p*(o.h||330),.8+.5*p,[C.cream,C.gold,C.orange][i%3],Math.sin(t*4+i)*14,Math.sin(p*Math.PI)); } return s; }
function lamp(x,y,s,t,o={}) { const f=o.f??1, sw=Math.sin(t*7)*4+Math.sin(t*12.3)*3; // small brass bowl lamp
  return T(`<circle cy="-90" r="${n1(330*(o.g??1)*(.94+.06*Math.sin(t*9)))}" fill="url(#gw)"/>`+T(P(`M-26 0C-44 -40 -16 -66 ${n1(sw)} -118C16 -70 44 -40 26 0Q0 14 -26 0Z`,'#E8622B')+P(`M-16 0C-28 -28 -8 -46 ${n1(sw*.7)} -80C12 -46 28 -28 16 0Q0 8 -16 0Z`,'#FFC44A')+P(`M-8 0C-13 -16 -3 -26 ${n1(sw*.4)} -42C6 -26 13 -16 8 0Z`,'#fff6d8'),0,-34,{s:f})+P('M-88 -40Q0 -14 88 -40Q100 -46 98 -34C86 12 42 30 0 30C-42 30 -86 12 -98 -34Q-100 -46 -88 -40Z','#C98A25')+P('M-88 -40Q0 -14 88 -40Q0 -56 -88 -40Z','#7a4a12')+L('M-76 -14C-56 10 -26 19 -4 20','#FFE09A',7,'opacity=".8"')+P('M-34 26H34L48 48H-48Z','#A66C18'),x,y,{s}); }

// ---- people: thick rounded shapes. origin = ground centre, about 520 tall
const SK=['#9A5F3C','#8A5233','#B07A50','#7C4A2E','#A96C45'];
const half = (a,c,b,u=.5) => { const p=[lp(a[0],c[0],u),lp(a[1],c[1],u)], q=[lp(c[0],b[0],u),lp(c[1],b[1],u)]; return [p,[lp(p[0],q[0],u),lp(p[1],q[1],u)]]; };
function limb(a,b,bend,sk,sl,w=42) { const m=[(a[0]+b[0])/2,(a[1]+b[1])/2], dx=b[0]-a[0], dy=b[1]-a[1], l=Math.hypot(dx,dy)||1, c=[m[0]-dy/l*bend,m[1]+dx/l*bend], [p,q]=half(a,c,b,.5), S=v=>n1(v[0])+' '+n1(v[1]);
  const d=`M${S(a)}Q${S(c)} ${S(b)}`; return L(d,mix(sk,C.ink,.3),w+3,'transform="translate(3 5)" opacity=".5"')+L(d,sk,w)+CI(b[0],b[1],w*.62,sk)+L(`M${S(a)}Q${S(p)} ${S(q)}`,sl,w+9); }
function face(o,t) { const e=Object.assign({sm:.8,mo:0,bi:0,bo:0,gx:0,gy:0,open:1},o.e), sk=o.skin, dk=mix(sk,C.ink,.6); const bl=((t+1.3+(o.seed||0)*.7)*.31)%1<.035?0.05:1, op=e.open*bl, tx=e.gx*9, ty=e.gy*6;
  let s=EL(-58+tx,34+ty,19,13,'#E2664F','opacity=".32"')+EL(58+tx,34+ty,19,13,'#E2664F','opacity=".32"');
  for(const d of [-1,1]){ const x=d*37+tx,y=-4+ty; s+= op<.15?L(`M${x-20} ${y+2}Q${x} ${y+(e.happy?-16:14)} ${x+20} ${y+2}`,C.ink,7):EL(x,y,23,26*op,'#fff')+CI(x+e.gx*9,y+e.gy*9,14.5*Math.min(1,op+.25),'#2a1712')+CI(x+e.gx*9+5,y+e.gy*9-6,5,'#fff')+L(`M${x-23} ${n1(y-10*op)}Q${x} ${n1(y-34*op)} ${x+23} ${n1(y-10*op)}`,C.ink,6);
    s+=L(`M${x-d*22} ${n1(y-42-e.bi)}Q${x} ${n1(y-52-(e.bi+e.bo)/2)} ${x+d*24} ${n1(y-40-e.bo)}`,o.browC||o.hair,o.brow||10); }
  s+=L(`M${tx*1.3-9} ${26+ty}Q${tx*1.3} ${35+ty} ${tx*1.3+10} ${25+ty}`,dk,6.5);
  if(o.mous) s+=P(`M${tx} ${40+ty}C-22 30 -46 44 -52 58C-30 56 -12 58 ${tx} 52C12 58 30 56 52 58C46 44 22 30 ${tx} ${40+ty}Z`,o.hair);
  s+=mouth(tx,(o.mous?66:56)+ty,e.mw||24,e.sm,e.mo,dk);
  if(o.age) s+=L(`M-72 14q-12 -4 -16 -12M72 14q12 -4 16 -12M-46 ${46+ty}q-10 10 -8 24M46 ${46+ty}q10 10 8 24M-26 -72Q0 -80 26 -72`,dk,4,'opacity=".55"');
  return s; }
function person(o,x,y,s,t) { const sk=o.skin||SK[0], hair=o.hair||'#231917', top=o.top||C.red, bot=o.bot||top, bd=o.bord||C.gold, br=Math.sin(t*2.2+(o.seed||0))*3; o.skin=sk;o.hair=hair;
  const hx=(o.lean||0)*1.2, hy=-404+br+(o.hy||0), hr=o.hr||0; let s0='',s1='';
  s0+=EL(0,6,120,18,'#120d14','opacity=".28"');
  const st=o.walk?Math.sin(t*(o.wsp||9)+(o.seed||0)):0;
  s0+=L(`M-34 -60V${n1(-6-Math.max(0,st)*26)}`,sk,34)+L(`M34 -60V${n1(-6-Math.max(0,-st)*26)}`,sk,34)+EL(-38,n1(-2-Math.max(0,st)*26),27,13,mix(sk,C.ink,.25))+EL(38,n1(-2-Math.max(0,-st)*26),27,13,mix(sk,C.ink,.25));
  const kid=o.kind; let bodyD = kid==='saree'?'M-104 -26C-112 -150 -88 -210 -84 -262C-80 -318 -50 -334 0 -334C50 -334 80 -318 84 -262C88 -210 112 -150 104 -26Q0 -4 -104 -26Z': kid==='frock'?'M-122 -58C-96 -150 -76 -200 -74 -262C-72 -318 -44 -332 0 -332C44 -332 72 -318 74 -262C76 -200 96 -150 122 -58Q0 -30 -122 -58Z':'M-90 -52C-94 -150 -90 -220 -86 -268C-80 -322 -50 -334 0 -334C50 -334 80 -322 86 -268C90 -220 94 -150 90 -52Q0 -36 -90 -52Z';
  let inner=''; const lt=mix(top,'#ffffff',.22), dkT=mix(top,C.ink,.32);
  if(kid==='saree') inner=R(-130,-64,260,26,bd)+R(-130,-30,260,8,bd)+P('M-100 -340L-34 -340C10 -240 70 -190 130 -170V-96C30 -120 -60 -190 -100 -340Z',lt)+L('M-34 -338C10 -238 70 -190 130 -168M-100 -330C-60 -190 30 -118 130 -96',bd,11)+L('M-40 -150Q-52 -90 -50 -30M0 -130Q-4 -80 0 -30M44 -110Q50 -70 52 -30',dkT,6,'opacity=".5"');
  else if(kid==='frock') inner=R(-140,-86,280,20,bd)+R(-100,-216,200,18,bd)+L('M-46 -190Q-66 -120 -74 -60M0 -190V-60M46 -190Q66 -120 74 -60',dkT,7,'opacity=".45"')+CI(-60,-120,9,bd)+CI(28,-140,9,bd)+CI(70,-104,9,bd)+CI(-20,-108,9,bd);
  else inner=R(-140,-186,280,180,bot)+R(-140,-74,280,14,bd)+R(-140,-192,280,12,mix(bot,C.ink,.25))+L('M10 -180Q22 -120 14 -50M-30 -180Q-38 -110 -30 -50',mix(bot,C.ink,.35),6,'opacity=".5"')+L('M0 -330V-196',dkT,5,'opacity=".7"')+CI(0,-290,5,bd)+CI(0,-250,5,bd)+CI(0,-214,5,bd);
  s1+=P(bodyD,top)+K.clip(bodyD,inner+P('M40 -360C70 -240 60 -120 50 20H160V-360Z',C.ink,'opacity=".16"')+P('M-140 -360V20H-100C-116 -120 -90 -240 -60 -340Z','#fff','opacity=".13"'));
  if(kid!=='shirt') s1+=P('M-34 -336Q0 -296 34 -336Z',sk); else s1+=P('M-30 -336L0 -296L30 -336Z',sk);
  s1+=R(-20,-352,40,34,mix(sk,C.ink,.22),12);
  // head
  let h='', hd=''; const hs=o.hs||'short', hdk=mix(hair,'#ffffff',.18);
  if(hs==='bun') h+=CI(0,-104,46,hair)+L('M-28 -116Q0 -96 26 -118',mix(hair,C.ink,.3),5)+P('M-100 -6C-112 -110 -50 -124 0 -124C50 -124 112 -110 100 -6Z',hair);
  if(hs==='plait') h+=P('M-104 10C-116 -110 -50 -126 0 -126C50 -126 116 -110 104 10Z',hair)+L('M88 10Q128 70 104 150',hair,36)+CI(103,156,15,o.rib||C.red)+(o.jas?[0,1,2,3,4].map(i=>CI(84+i*7,-40+i*17,11,'#FFF6DE')).join(''):'');
  if(hs==='girl') h+=P('M-108 26C-120 -110 -50 -128 0 -128C50 -128 120 -110 108 26C110 60 86 66 78 40H-78C-86 66 -110 60 -108 26Z',hair);
  if(hs==='short'||hs==='boy') h+=P('M-98 -2C-108 -104 -50 -120 0 -120C50 -120 108 -104 98 -2Z',hair);
  h+=CI(-94,4,19,sk)+CI(94,4,19,sk)+(o.ear?CI(-96,24,8,C.gold)+CI(96,24,8,C.gold):'');
  const hdD='M-94 -30C-98 40 -76 92 0 96C76 92 98 40 94 -30C92 -92 50 -106 0 -106C-50 -106 -92 -92 -94 -30Z'; h+=P(hdD,sk)+K.clip(hdD,P('M34 -120C66 -40 60 60 20 110H120V-120Z',C.ink,'opacity=".13"')+EL(-48,-60,34,18,'#fff','opacity=".14"'));
  if(hs==='boy') h+=P('M-98 -26C-104 -112 -40 -130 4 -124C62 -124 104 -96 97 -30C84 -52 74 -66 62 -74C50 -58 36 -58 22 -76C8 -56 -12 -56 -24 -76C-40 -56 -76 -58 -98 -26Z',hair)+L('M-6 -122Q-2 -152 24 -150',hair,13);
  else if(hs==='girl') h+=P('M-98 -14C-108 -118 -40 -130 0 -128C40 -130 108 -118 98 -14C90 -50 74 -62 50 -66Q0 -54 -50 -66C-74 -62 -90 -50 -98 -14Z',hair)+T(P('M0 0C-20 -34 -62 -34 -58 -4C-60 28 -20 26 0 0C20 26 60 28 58 -4C62 -34 20 -34 0 0Z','#E0322B')+CI(0,0,12,'#A61D1B')+L('M-6 10L-22 46M6 10L22 46','#E0322B',11),46,-118,{r:14+Math.sin(t*5)*4,s:.95});
  else if(hs==='short') h+=P('M-97 -20C-104 -112 -40 -124 0 -122C50 -124 104 -104 97 -20C90 -58 70 -74 40 -76Q-20 -66 -60 -78C-82 -66 -92 -48 -97 -20Z',hair);
  else h+=P('M-98 -16C-106 -116 -40 -126 0 -124C40 -126 106 -116 98 -16C88 -62 50 -82 0 -98C-50 -82 -88 -62 -98 -16Z',hair)+L('M0 -122V-98',mix(hair,C.ink,.3),4);
  h+=face(o,t)+(o.nose?CI(16+(o.e?.gx||0)*12,24,5,C.gold):'');
  if(o.stole) h=h; hd=T(h,hx,hy,{r:hr+(o.lean||0)*.05,s:o.hsz||1});
  if(o.bend){ const A=o.bend*Math.PI/180, loc=(p)=>{ const X=p[0],Y=p[1]+150; return [X*Math.cos(A)+Y*Math.sin(A),-X*Math.sin(A)+Y*Math.cos(A)-150]; }, w=40, sl=o.bl||mix(top,C.ink,.32), sk1='M-88 -20C-104 -90 -92 -190 0 -206C92 -190 104 -90 88 -20Q0 -4 -88 -20Z';
    const up=limb([-60,-282],loc(o.hL||[150,-20]),-10,mix(sk,C.ink,.12),sl,w)+K.clip('M-200 -500H200V-128H-200Z',s1)+T(h,8,hy,{r:-o.bend*.45})+limb([66,-276],loc(o.hR||[190,-14]),10,sk,sl,w);
    return T(s0+P(sk1,top)+K.clip(sk1,R(-120,-52,240,24,bd)+P('M30 -220V0H120V-220Z',C.ink,'opacity=".15"'))+T(T(up,0,150),0,-150,{r:o.bend})+(o.front||''),x,y,{s}); }
  const AL=o.aL||[-104,-130+br], AR=o.aR||[104,-130-br], w=o.aw||40, sl=kid==='saree'?(o.bl||dkT):top;
  const al=limb([-72,-282],AL,o.bL??-26,sk,sl,w), ar=limb([72,-282],AR,o.bR??26,sk,sl,w);
  return T(s0+(o.back||'')+(o.aLb?al:'')+(o.aRb?ar:'')+s1+(o.mid||'')+hd+(o.aLb?'':al)+(o.aRb?'':ar)+(o.front||''),x,y,{s,sx:o.flip?-1:1,r:o.r,sy:o.sy}); }
const cast = { // our own invented family
  gran:(o={})=>Object.assign({kind:'saree',hs:'bun',hair:'#D9D6D0',browC:'#B9B4AC',skin:SK[0],top:'#F1E3C4',bord:C.red,bl:C.red,age:1,ear:1,nose:1,seed:0},o),
  tamil:(o={})=>Object.assign({kind:'saree',hs:'plait',jas:1,skin:SK[1],top:'#7D3C98',bord:C.gold,ear:1,seed:1},o),
  malayalam:(o={})=>Object.assign({kind:'shirt',hs:'short',mous:1,skin:SK[4],top:'#3E9C8F',bot:'#F6ECD6',bord:C.gold,seed:2},o),
  telugu:(o={})=>Object.assign({kind:'saree',hs:'bun',skin:SK[0],top:'#D2493A',bord:'#2F7E94',ear:1,seed:3},o),
  kannada:(o={})=>Object.assign({kind:'shirt',hs:'boy',skin:SK[1],top:'#F0A93A',bot:'#5B4636',bord:'#5B4636',seed:4},o),
  tulu:(o={})=>Object.assign({kind:'frock',hs:'girl',skin:SK[4],top:'#2C8C7C',bord:C.gold,seed:5,hsz:1.08},o),
  ajji:(o={})=>Object.assign({kind:'saree',hs:'bun',hair:'#EEEAE2',browC:'#C9C3B8',skin:SK[3],top:'#8E3B52',bord:C.gold,age:1,ear:1,seed:6},o) };
const bundle = (x,y,s=1) => T(P('M-46 10C-58 -40 -20 -46 0 -46C20 -46 58 -40 46 10C40 44 -40 44 -46 10Z',C.cream)+L('M-34 -14Q0 6 34 -14M-40 12Q0 34 40 12',C.red,7)+P('M0 -40C-18 -76 -40 -70 -30 -48ZM0 -40C18 -76 40 -70 30 -48Z',C.cream)+CI(0,-42,9,C.red),x,y,{s});
const grass = (y,col,n,seed,h=60) => { const r=rng(seed); let s=''; for(let i=0;i<n;i++){ const x=r()*1120-20,q=h*(.5+r()*.8),b=(r()-.5)*30; s+=`M${n1(x-7)} ${y}Q${n1(x)} ${n1(y-q*.6)} ${n1(x+b)} ${n1(y-q)}Q${n1(x+9)} ${n1(y-q*.5)} ${n1(x+8)} ${y}Z`; } return P(s,col); };
const hill = (y,a,ph,col) => { let d=`M-20 1940V${y}`; for(let x=-20;x<=1100;x+=40) d+=`L${x} ${n1(y+Math.sin(x*.0055+ph)*a+Math.sin(x*.013+ph*2)*a*.3)}`; return P(d+'V1940Z',col); };
const rays = (x,y,col,r,o=.5,n=14) => { let d=''; for(let i=0;i<n;i++){ const a=(i/n)*Math.PI*2+r, b=a+Math.PI/n; d+=`M${x} ${y}L${n1(x+Math.cos(a)*2200)} ${n1(y+Math.sin(a)*2200)}L${n1(x+Math.cos(b)*2200)} ${n1(y+Math.sin(b)*2200)}Z`; } return P(d,col,`opacity="${o}"`); };
const cloud = (x,y,s,c,o=1) => T(P('M-150 40C-190 40 -190 -10 -140 -12C-140 -60 -70 -80 -40 -44C-10 -100 80 -86 84 -30C130 -44 170 0 140 40Z',c),x,y,{s,o});
const dots = (col,o=.12,st=90) => { let s=''; for(let y=0,j=0;y<1960;y+=st,j++) for(let x=(j%2)*st/2;x<1120;x+=st) s+=`M${x-7} ${y}a7 7 0 1 0 14 0a7 7 0 1 0 -14 0`; return P(s,col,`opacity="${o}"`); };
const leaves = (col,seed=3) => once('lv'+col+seed,()=>{ const r=rng(seed); let a='',b=''; for(let i=0;i<9;i++){ const g=(x,y,rot,s,c)=>T(P('M0 0C50 -70 150 -80 230 0C150 70 50 60 0 0Z',c)+L('M10 0H205',mix(c,'#000',.25),6)+L('M70 0l30 -30M120 0l32 -30M70 0l30 28M120 0l32 28',mix(c,'#000',.18),4),x,y,{r:rot,s}); a+=g(-30+i*22,1950-i*4,-88+i*11+r()*8,1.35-i*.05,mix(col,i%2?'#ffffff':'#000000',r()*.12)); b+=g(1110-i*22,1950-i*4,-92-i*11-r()*8,1.35-i*.05,mix(col,i%2?'#ffffff':'#000000',r()*.12)); } return a+b; });
const bg = c => R(-10,-10,1100,1940,c);
const memo = {}; const once = (k,fn) => memo[k]||(memo[k]=fn());
Object.assign(G,{ LV:{ C,GL,CH,n1,cl,sg,lp,eo,ei,io,bk,sq,T,CI,EL,R,txt,tag,defs,eyes,mouth,letter,layout,fit,spots,word,drop,popIn,bob,both,pee,bird,note,notes,lamp,person,cast,bundle,grass,hill,rays,cloud,dots,leaves,bg,once,limb,SK } });
})(typeof window!=='undefined'?window:globalThis);
