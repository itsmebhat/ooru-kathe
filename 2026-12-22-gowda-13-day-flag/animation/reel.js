// Everything on screen is a pure function of t (seconds), so every render is identical.
(function () {
const { C, rng, mix, f, g, P, L, lin, glow, cres, clip, flag, flame, head, turban, body, hand, arm, title, label } = K, T = TIMING, A = T.at;
const cl = (x, a=0, b=1) => Math.min(b, Math.max(a, x)), pr = (t, a, b) => cl((t-a)/(b-a)), lerp = (a, b, k) => a+(b-a)*k;
const io = k => k<.5 ? 4*k*k*k : 1-Math.pow(-2*k+2,3)/2, out = k => 1-Math.pow(1-k,4), back = (k, s=1.4) => 1+(s+1)*Math.pow(k-1,3)+s*Math.pow(k-1,2);
const blink = (t, ...ts) => ts.reduce((m, b) => { const d = Math.abs(t-b)/.09; return d<1 ? Math.min(m, .06+.94*d*d) : m; }, 1);
const $ = i => document.getElementById(i), live = (el, s) => { el.innerHTML = `<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920" style="overflow:visible">${s}</svg>`; };
const tf = (i, x, y, z=1, r=0) => { $(i).style.transform = `translate(${x.toFixed(2)}px,${y.toFixed(2)}px) scale(${z.toFixed(4)}) rotate(${r.toFixed(2)}deg)`; };
const slam = (t, at, end) => { if (t<at || t>end+.25) return null; const k = pr(t,at,at+.3), e = pr(t,end,end+.22); return { s: lerp(1.75,1,back(k,1.9))*(1-e*.08), o: Math.min(1,k*4)*(1-e), y: -e*e*160, r: (1-out(k))*-5 }; };
const slamT = (m, y, txt, fs, o) => m ? `<g opacity="${m.o.toFixed(3)}" transform="translate(540 ${y-fs*.35+m.y}) rotate(${m.r}) scale(${m.s})">${title(0, fs*.35, txt, fs, o)}</g>` : '';

// ---------- scene 1: the hill
const DEPTH = { sky:.05, cloudB:.09, cloudA:.13, sea:.2, spit:.3, rowA:.4, rowB:.5, rowC:.65, mids:.8, hill:1, cairn:1 };
const R = { skin:'#9C6040', jaw:1.12, mous:1.12, curl:8, brow:12, stubble:.28, earring:true, top:turban('#F1E6CF') };
function hillScene(t) {
  const rise = out(pr(t,-.12,1.35)), push = io(pr(t,1.7,3.4)), rel = io(pr(t,3.75,5.1));
  const hit = [A.thirteen+.16, A.gowda+.16].reduce((s,h)=> t>h&&t<h+.35 ? s+Math.sin((t-h)*70)*9*(1-(t-h)/.35) : s, 0);
  const z = 1+.35*(1-rise)+.2*(push-rel)+.05*pr(t,5.1,7.7), dx = 18*(push-rel)-8*pr(t,4.9,7.7), dy = -390*(1-rise)+60*(push-rel)+hit;
  for (const k in DEPTH) { const d = DEPTH[k]; let ex = 0; if (k=='cloudA') ex = t*9; if (k=='cloudB') ex = -t*7; tf(k, dx*d+ex, dy*d, 1+(z-1)*d); }
  [['boat1',1010,868,.62,5],['boat2',905,812,.34,3],['boat3',75,850,.5,6]].forEach(([i,x,y,s,v],n) => { const zz = 1+(z-1)*.2; tf(i, (x+t*v-540)*zz+540+dx*.2, (y-1000)*zz+1000+dy*.2+Math.sin(t*2+n)*2, s*zz, Math.sin(t*1.7+n*2)*2.5); });
  // the plain grey flag in the town goes down on "NOT"
  const fall = pr(t,A.not,A.not+.42), b = Math.pow(fall,2.4), gz = 1+(z-1)*.55; $('grey').style.opacity = 1-pr(t,A.not+.42,A.not+.75); tf('grey', dx*.55, dy*.55, gz);
  live($('grey'), g(P('M-4 0L-3 -205H3L4 0Z','#3b2f33')+g(flag(108,64,t*7,{col:'#8f9799',hi:'#dfe6e6'}),{x:3,y:-202}),{x:628,y:1130,r:b*98,s:1.15,f:'tiny'}));
  // birds lift off after it falls
  const bk = t-A.not-.25; let bs=''; if (bk>0&&bk<4) for (let i=0;i<6;i++) { const x = 640+i*24+bk*(120+i*34), y = 1010-i*14-bk*(120+i*16)-Math.sin(bk*2+i)*10, w = Math.sin(bk*17+i*1.7)*13; bs += L(`M${f(x-20)} ${f(y-w)}Q${f(x-8)} ${f(y-6)} ${f(x)} ${f(y)}Q${f(x+8)} ${f(y-6)} ${f(x+20)} ${f(y-w)}`,'#2c2530',5); } live($('birds'), bs);
  // red flag, live wind with gusts
  tf('flag', dx, dy, z); live($('flag'), g(g(flag(600,285,3.3+t*8.4+Math.sin(t*1.9)*.8),{x:6,y:-710,r:-1+Math.sin(t*3.1)*1.3}) + L('M-16 -706H16M-15 -424H15','#d9b47a',7),{x:158,y:1300,f:'soft'}));
  // Ramaiah steps in, looks over the town, then turns to us
  const inn = pr(t,A.men,A.men+1), step = out(inn), look = io(pr(t,A.gowda-.22,A.gowda+.28)), bob = -Math.abs(Math.sin(inn*Math.PI*2))*20*(1-inn*.5), br = Math.sin(t*2.3);
  if (inn>0) { const hh = 1.06; const e = { gx:lerp(-.85,.1,io(pr(t,A.gowda-.3,A.gowda))), gy:lerp(.3,.02,look), open:lerp(.84,.96,look)*blink(t,5.35,6.5,7.25), low:.3, bi:lerp(-1,1,look), bo:lerp(4,10,look), sm:lerp(.55,1.1,look), mw:lerp(1.02,1.2,look) };
    const w = Math.sin(t*6)*2.4; const rg = g(body({ skin:R.skin, lit:-1, w:228+br*1.6, h:900, cloth:'#7A4B30' }),{y:-br*1.5}) + g(head({ ...R, t:lerp(-.72,-.24,look), lit:-1, e }),{ y:-br*2.6+Math.sin(look*Math.PI)*7, r:lerp(-3,1.5,look)+Math.sin(t*1.3)*.5 }) + g(P('M-9 -430L-7 900H9L8 -430Z','#4a2f22')+L('M4 -424V900','#c98f55',3.5)+g(hand.grip(R.skin,-1),{s:.98}),{x:-172,y:470,r:3+(1-step)*7,f:'tiny'});
    live($('ram'), g(rg,{ x:812+(1-step)*640, y:1090+bob, s:1.14*hh/1.06, r:(1-step)*3, f:'soft' })); } else $('ram').innerHTML='';
  tf('ram', dx*1.25*.5, hit*1.2, 1+(z-1)*.6);
  tf('fg', -120*rise, lerp(860,2150,out(pr(t,-.05,1.5))), 1.1); $('fg').style.opacity = t<1.6?1:0;
  const lb = pr(t,5.2,5.45); live($('t1'), slamT(slam(t,A.thirteen,3.7),470,'13 DAYS',206,{edge:'#7d2a1c',sw:24}) + slamT(slam(t,A.gowda,9),470,'GOWDA',200,{c:C.tur,edge:'#5a1d14',sw:23}) + (lb>0?`<g opacity="${lb}" transform="translate(0 ${(1-out(lb))*26})">${label(710,1512,'as we imagine him',{w:270})}</g>`:'')); }

// ---------- scene 2: the grandfather's lantern
const cap = (o={}) => ({xl,xr,X,t}) => { const c = o.c||'#17110f', d = `M${xl-9} 14C${xl-30} -90 ${-96+t*10} -166 ${t*12} -168C${98+t*10} -166 ${xr+30} -90 ${xr+9} 14C${xr-2} -22 ${xr-8} -50 ${X(62)} -74Q${X(34)} -84 ${X(20)} -${o.part?100:72}Q${X(-4)} -${o.part?84:88} ${X(-30)} -${o.part?82:66}Q${X(-62)} -78 ${xl+8} -48C${xl+2} -22 ${xl} -4 ${xl-9} 14Z`; let q=''; for (let i=0;i<9;i++) q += L(`M${X(20)} -160Q${X(-90+i*22)} -140 ${X(-104+i*26)} -40`, mix(c,'#c98a50',.4), 2.6, 'opacity=".55"'); return P(d,c)+clip(d,q)+cres(d,(o.lit||-1)*-9,8,'#E3A052',.6); };
const oldHair = ({xl,xr,X,t}) => { const c = '#e9dfcf', d = `M${xl-8} 34C${xl-32} -10 ${xl-20} -150 ${t*10-6} -160C${xr-6} -160 ${xr+28} -70 ${xr+8} 20C${xr-6} -10 ${xr-6} -52 ${X(70)} -80Q${X(30)} -118 ${X(-20)} -112Q${X(-66)} -100 ${xl+12} -48C${xl+6} -20 ${xl+6} 10 ${xl-8} 34Z`; let q=''; for (let i=0;i<11;i++) q += L(`M${X(-70+i*16)} -96Q${X(-90+i*18)} -140 ${X(-60+i*10)} -166`,'#a89a88',2.6,'opacity=".7"'); q += L(`M${xl-6} 20C${xl-14} -20 ${xl-8} -60 ${xl+18} -96`,'#a89a88',3,'opacity=".7"');
  let gl=''; for (const s of [-1,1]) gl += `<circle cx="${X(s*43)}" cy="-3" r="35" fill="#fff3d0" fill-opacity=".09" stroke="#2b1a14" stroke-width="5.5"/>` + L(`M${X(s*43)+6} -30Q${X(s*43)+24} -24 ${X(s*43)+26} -6`,'#fff6dc',3.5,'opacity=".7"'); return P(d,c)+clip(d,q)+cres(d,-9,8,'#fff1cf',.9)+gl+L(`M${X(-9)} -8Q${X(0)} -15 ${X(9)} -8M${X(-78)} -6L${xl} -12`,'#2b1a14',5); };
const shirt = (w, H, c, lit) => { const d = `M-60 148C-110 160 ${-w} 186 ${-w-8} 300L${-w*.95} ${H}H${w*.95}L${w+8} 300C${w} 186 110 160 60 148Q30 210 0 214Q-30 210 -60 148Z`; let q=''; for (let i=-3;i<4;i++) q += L(`M${i*36} 220Q${i*42} 400 ${i*40} ${H}`,mix(c,C.ink,.35),4,'opacity=".45"'); return `<g filter="url(#tiny)">${P(d,c)}</g>`+clip(d,q)+cres(d,-lit*10,6,mix(c,'#ffd58a',.6),.9)+L('M-60 148Q-30 210 0 214Q30 210 60 148',mix(c,C.cream,.5),6); };
const kid = o => g(shirtedBody(o) + (o.behind||''),{}) + g(head({ skin:o.skin, t:o.t, lit:-1, young:true, jaw:.84, brow:7, eye:1.22, top:o.top, lip:'#a5524a', e:o.e, earring:o.ear }),{ r:o.hr||0, y:o.hy||0 });
const shirtedBody = o => body({ skin:o.skin, lit:-1, w:o.w||150, h:1400, shawl:false }) + shirt(o.w||150, 1400, o.cloth, -1);
const sh = '#2a110b';
const shadowGrand = P('M10 -238C-6 -250 -16 -258 -20 -268C-52 -270 -78 -292 -76 -326C-74 -366 -40 -384 -4 -382C34 -380 56 -356 54 -322L64 -296L52 -290C54 -272 50 -254 28 -250C78 -226 108 -150 120 60H-170C-168 -60 -150 -190 -70 -228Z',sh);
const shadowFarmer = ph => P('M-20 -238C-38 -246 -46 -262 -48 -280L-54 -228C-64 -222 -76 -224 -84 -232C-74 -262 -72 -288 -64 -312C-62 -356 -30 -376 2 -376C40 -376 62 -350 58 -308L46 -296C52 -284 58 -276 56 -272L46 -268C44 -252 36 -242 18 -240C70 -224 96 -150 110 -40C118 10 126 40 150 66C70 90 -60 92 -130 60C-104 10 -104 -60 -92 -130C-84 -190 -60 -236 -20 -250Z',sh)+L('M60 -150L122 -206',sh,30)+L('M122 66V-372',sh,9)+g(flag(168,92,ph,{col:sh,plain:true}),{x:122,y:-368});
const lantern = (t) => { const fl = Math.sin(t*13)*4+Math.sin(t*21)*3; return L('M-46 -112C-60 -200 60 -200 46 -112','#4a3b36',7) + P('M-34 -120H34L46 -96H-46Z','#8a5a34') + P('M-40 -96C-66 -60 -66 -20 -42 10H42C66 -20 66 -60 40 -96Z','#ffd98a','opacity=".38"') + g(flame(.62,fl),{y:0}) + L('M-40 -96C-66 -60 -66 -20 -42 10M40 -96C66 -60 66 -20 42 10','#fff0c8',3.5,'opacity=".8"') + L('M-54 -44H54','#6b4a34',5) + P('M-54 10H54L62 44Q0 58 -62 44Z','#8a5a34') + L('M-50 16H50','#e0a860',4); };
function lampScene(t) {
  const u = t-A.scene2, z = 1.04+.07*pr(u,0,4.6), m = pr(t,A.story-.25,A.story+.25), mb = back(m,1.6), fl = Math.sin(t*13)*.5+Math.sin(t*21.7)*.35, talk = T.cap.some(c => t>c[0]&&t<c[1]-.12) ? Math.abs(Math.sin(t*11.5))*.5+.1 : 0;
  tf('wall',0,0,1+(z-1)*.5); tf('eave',0,-20*pr(u,0,4.6),1+(z-1)*1.6); tf('lamp',0,0,z);
  let s = glow(560,1130,900+fl*14,'#FFB04A',.62);
  s += `<g filter="url(#blur3)" opacity="${.78+fl*.03}">` + (m<1?`<g opacity="${1-m}">${g(shadowGrand,{x:590,y:1020,s:1.62+fl*.012+m*.25})}</g>`:'') + (m>0?`<g opacity="${Math.min(1,m*1.6)}">${g(shadowFarmer(t*7),{x:570,y:1030,s:lerp(1.15,1.76,mb)+fl*.012})}</g>`:'') + '</g>';
  const wow = io(pr(t,A.story-.05,A.story+.25)), br = Math.sin(t*2.2);
  // girl and boy: they lean in, then their eyes go up to the shadow
  const braid = sd => { let q=''; for (let i=0;i<7;i++) q += `<ellipse cx="${sd*(100+i*2+Math.sin(t*2+i*.5)*2)}" cy="${40+i*30}" rx="${20-i*1.3}" ry="19" fill="${i%2?'#241917':'#17110f'}"/>`; return q + `<circle cx="${sd*113}" cy="246" r="13" fill="${C.red}"/><circle cx="${sd*104}" cy="26" r="13" fill="#FFF6E0"/><circle cx="${sd*116}" cy="40" r="10" fill="#FFF6E0"/>`; };
  s += g(kid({ skin:'#a4683f', cloth:'#C9572F', t:lerp(-.5,-.42,wow), ear:true, top:o=>cap({part:1})(o), e:{ gx:lerp(-.7,-.5,wow), gy:lerp(-.1,-.85,wow), open:lerp(1.05,1.34,wow)*blink(t,8.3,9.7,11.3), bi:lerp(3,12,wow), bo:lerp(3,8,wow), mo:wow*.4, mw:lerp(.75,.6,wow), sm:lerp(.6,.2,wow), teeth:0 }, hr:-4+wow*-3, hy:-br*2 })+braid(1),{ x:930+lerp(0,-14,wow), y:1100-wow*12, s:.78, f:'soft' });
  s += g(kid({ skin:'#8d5636', cloth:'#2F6A5E', w:142, t:lerp(-.46,-.3,wow), top:cap(), e:{ gx:lerp(-.65,-.55,wow), gy:lerp(-.25,-.9,wow), open:lerp(1,1.38,wow)*blink(t,8.75,11.65), bi:lerp(5,14,wow), bo:lerp(2,9,wow), mo:lerp(0,.62,out(pr(t,A.story+.05,A.story+.3))), mw:lerp(.8,.72,wow), sm:.5, teeth:1 }, hr:3-wow*4, hy:-br*1.6 }),{ x:735+lerp(6,-6,wow), y:1215-wow*10, s:.7, f:'soft' });
  // grandfather
  const tl = Math.sin(t*2.6)*2, sk = '#a86c46';
  s += g(arm([[392,1400],[440,1230],[508,1092+tl]],72,sk,1),{f:'tiny'});
  s += g(body({ skin:sk, lit:1, w:206, h:900, cloth:'#E8DAB9', hem:C.red, clothHi:'#fff3d6' }) + g(head({ skin:sk, t:.5, lit:1, age:.9, hair:'#e9dfcf', browC:'#efe6d6', brow:10, mous:.98, mousC:'#efe6d6', top:oldHair, e:{ gx:.6, gy:lerp(.15,.05,wow), open:lerp(.86,1.05,wow)*blink(t,8.05,9.4,11.0), low:.4, bi:lerp(2,7,wow), bo:lerp(4,13,wow), sm:.8, mo:talk, mw:1.05 } }),{ r:tl-2+wow*3, y:-br*2 }),{ x:262, y:1035, s:.98, f:'soft' });
  s += g(lantern(t)+g(hand.grip(sk,1),{y:-172,r:90,s:.62,flip:false}),{ x:512, y:1262+tl, r:Math.sin(t*1.9)*2.5, s:1, f:'tiny' });
  s += glow(512,1220,330+fl*12,'#FFC766',.5);
  for (let i=0;i<16;i++) { const k = ((t*.16+i*.137)%1), x = 420+((i*97)%420)+Math.sin(t+i)*26; s += `<circle cx="${f(x)}" cy="${f(1240-k*760)}" r="${2+(i%3)}" fill="#FFD98A" opacity="${f(Math.sin(k*Math.PI)*.7)}"/>`; }
  live($('lamp'), s); }

function captions(t) { const c = T.cap.find(c => t>=c[0] && t<c[1]); if (!c) return ''; let i = 0; const n = c[2].length, span = Math.min(.42, (c[1]-c[0])*.45);
  const txt = c[2].map(([w,p,at]) => { const s = at!=null ? at : c[0]+span*i++/n, k = pr(t,s,s+.13); return `<tspan fill="${p?C.tur:C.cream}" fill-opacity="${k>0?1:0}" stroke-opacity="${k>0?1:0}">${w}</tspan>`; }).join(' '), k = pr(t,c[0],c[0]+.2);
  return `<g transform="translate(540 1420) scale(${lerp(.84,1,back(k,2.2)).toFixed(4)})"><text x="0" y="0" text-anchor="middle" font-family="Baloo" font-size="${Math.min(100,1800/c[2].map(w=>w[0]).join(" ").length).toFixed(1)}" paint-order="stroke" stroke="#1C1A24" stroke-width="19" stroke-linejoin="round" xml:space="preserve">${txt}</text></g>`; }
window.H = { cl, pr, lerp, io, out, back, blink, $, live, tf, slam, slamT, hillScene, lampScene, captions, R, oldHair, cap, shirt, braidKid: kid, lantern, DEPTH };
})();
