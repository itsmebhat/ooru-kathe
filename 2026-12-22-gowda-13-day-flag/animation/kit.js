// Drawing kit: every function returns an SVG string. Deterministic (seeded).
(function (G) {
const C = { red:'#A6452E', green:'#2F5D3A', tur:'#E3A72F', blue:'#3C5566', cream:'#F6E7C8', ink:'#1C1A24' };
let uid = 0; const id = p => p + (++uid);
const rng = s => () => (s = (s * 16807) % 2147483647) / 2147483647;
const mix = (a, b, t) => { const p = h => [1,3,5].map(i => parseInt(h.slice(i, i+2), 16)); const A = p(a), B = p(b);
  return '#' + A.map((v, i) => Math.round(v + (B[i]-v)*t).toString(16).padStart(2,'0')).join(''); };
const f = n => (+n).toFixed(1);
const g = (inner, o = {}) => `<g ${o.id?`id="${o.id}"`:''} transform="translate(${f(o.x||0)} ${f(o.y||0)}) rotate(${o.r||0}) scale(${(o.s||1)*(o.flip?-1:1)} ${o.s||1})" ${o.f?`filter="url(#${o.f})"`:''} ${o.o!=null?`opacity="${o.o}"`:''}>${inner}</g>`;
const P = (d, fill, x = '') => `<path d="${d}" fill="${fill}" ${x}/>`;
const L = (d, st, w, x = '') => `<path d="${d}" fill="none" stroke="${st}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
const lin = (a, b, v = true, m) => { const i = id('lg'); return [i, `<linearGradient id="${i}" ${v?'x1="0" y1="0" x2="0" y2="1"':'x1="0" y1="0" x2="1" y2="0"'}><stop offset="0" stop-color="${a}"/>${m?`<stop offset=".5" stop-color="${m}"/>`:''}<stop offset="1" stop-color="${b}"/></linearGradient>`]; };
const glow = (x, y, r, c, o = 1) => { const i = id('rg'); return `<radialGradient id="${i}"><stop offset="0" stop-color="${c}" stop-opacity="${o}"/><stop offset=".45" stop-color="${c}" stop-opacity="${o*.35}"/><stop offset="1" stop-color="${c}" stop-opacity="0"/></radialGradient><circle cx="${x}" cy="${y}" r="${r}" fill="url(#${i})"/>`; };
// crescent of light/shade inside a shape
const cres = (d, dx, dy, c, o) => { const i = id('cp'); return `<clipPath id="${i}"><path d="${d}"/></clipPath><g clip-path="url(#${i})"><path transform="translate(${dx} ${dy})" fill-rule="evenodd" fill="${c}" opacity="${o}" d="M-3000-3000H3000V3000H-3000Z ${d}"/></g>`; };
const clip = (d, inner) => { const i = id('cp'); return `<clipPath id="${i}"><path d="${d}"/></clipPath><g clip-path="url(#${i})">${inner}</g>`; };

const defs = `<filter id="cut" x="-20%" y="-20%" width="140%" height="140%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="5" result="d"/><feDropShadow in="d" dx="0" dy="7" stdDeviation="7" flood-color="#120d14" flood-opacity=".45"/></filter>
<filter id="soft" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="8" stdDeviation="9" flood-color="#120d14" flood-opacity=".5"/></filter>
<filter id="tiny" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="3" stdDeviation="2.5" flood-color="#120d14" flood-opacity=".45"/></filter>
<filter id="blur8"><feGaussianBlur stdDeviation="8"/></filter><filter id="blur24" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="24"/></filter>
<filter id="grainF" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".75" numOctaves="3" seed="9"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  .9 .9 .9 0 -1.05"/></filter>
<filter id="fibreF" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".012 .09" numOctaves="3" seed="21"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 .95  0 0 0 0 .85  0 1.4 0 0 -.62"/></filter>`;
const paper = `<rect width="1080" height="1920" filter="url(#grainF)" opacity=".34" style="mix-blend-mode:overlay"/><rect width="1080" height="1920" filter="url(#fibreF)" opacity=".2" style="mix-blend-mode:soft-light"/>`;

// ---------- nature / buildings
function frond(len, droop, w, col, hi) { let up = '', dn = [], n = 15;
  const pt = t => [len*t*(1-.12*t), -len*.32*Math.sin(t*2.2)*(1-droop*.3) + droop*len*.75*t*t];
  for (let i = 0; i <= n; i++) { const t = i/n, [x,y] = pt(t), k = w*Math.sin(Math.PI*Math.min(1,t*.82+.16));
    up += `${i?'L':'M'}${f(x)} ${f(y)}L${f(x+k*.75)} ${f(y-k*.35)}`; dn.push(`L${f(x+k*.55)} ${f(y+k)}L${f(x)} ${f(y+2)}`); }
  let sp = ''; for (let i=0;i<=n;i++){const [x,y]=pt(i/n); sp += (i?'L':'M')+f(x)+' '+f(y);}
  return P(up + dn.reverse().join('') + 'Z', col) + L(sp, hi, 2.5, 'opacity=".7"'); }
function palm(h, o = {}) { const r = rng(o.seed||7), col = o.col||C.green, tr = o.trunk||'#6b4a35', lean = o.lean||30, areca = o.areca, w = areca?Math.min(6,h*.03):Math.min(11,h*.045), L0 = areca?h*.2:h*.36;
  let s = P(`M${-w} 0C${-w} ${-h*.4} ${lean-w} ${-h*.7} ${lean-w*.55} ${-h}L${lean+w*.55} ${-h}C${lean+w} ${-h*.7} ${w} ${-h*.4} ${w*1.2} 0Z`, tr);
  for (let i=1;i<9;i++) s += L(`M${-w*.8+lean*Math.pow(i/9,1.5)} ${-h*i/9}q${w*.8} 4 ${w*1.6} 0`, '#00000055', 1.6);
  const n = areca?7:10; let fr=''; for (let i=0;i<n;i++) { const a = i/(n-1), left = i%2, d = .3+a*.75+r()*.12;
    fr += `<g transform="translate(${lean} ${-h}) scale(${left?-1:1} 1) rotate(${f(-52+a*62)})">${frond(L0*(.85+r()*.3), d, L0*.15, mix(col, a<.5?C.ink:C.tur, a<.5?.28-a*.4:(a-.5)*.3), mix(col, o.hi||C.cream, o.hi?.5:.35))}</g>`; }
  s += fr; if (!areca && !o.bare) for (let i=0;i<4;i++) s += `<circle cx="${lean-13+i*9}" cy="${-h+8+(i%2)*7}" r="8" fill="${mix(C.tur,C.green,.45)}"/>`;
  return s; }
function house(w, h, o = {}) { const rd = o.roof||C.red, wall = o.wall||C.cream, e = w*.1, rh = h*.62; const [gi,gd] = lin(mix(rd,C.tur,.28), mix(rd,C.ink,.18));
  let s = gd + P(`M${-w/2} 0V${-h*.55}H${w/2}V0Z`, wall) + P(`M${-w/2} ${-h*.55}H${w/2}v${h*.13}H${-w/2}Z`, '#1C1A2455');
  const n = Math.max(2, Math.round(w/42)); for (let i=0;i<n;i++) { const x = -w/2+w*(i+.5)/n; s += P(`M${f(x-7)} ${i==(n>>1)?0:-h*.12}v${-h*(i==(n>>1)?.36:.2)}h14V${i==(n>>1)?0:-h*.12}Z`, '#4a2f2a'); }
  const rf = `M${-w/2-e} ${-h*.5}L${-w/2+w*.16} ${-h*.5-rh}H${w/2-w*.16}L${w/2+e} ${-h*.5}Z`;
  s += P(rf, `url(#${gi})`); let t=''; for (let i=1;i<5;i++) t += L(`M${-w} ${f(-h*.5-rh*i/5)}H${w}`, '#5e2217', 1.6, 'opacity=".5"'); for (let x=-w*.6;x<w*.6;x+=9) t += L(`M${f(x)} ${-h*.5}L${f(x*.72)} ${-h*.5-rh}`, '#5e2217', 1.1, 'opacity=".38"');
  return s + clip(rf, t) + L(`M${-w/2+w*.16} ${-h*.5-rh}H${w/2-w*.16}`, mix(rd,C.cream,.55), 4); }
function flag(w, h, ph = 0, o = {}) { // plain red cloth, wind-driven. returns shape with folds
  const N = 44, col = o.col||'#C23A26', T = [], B = [];
  const wave = (t, k) => Math.sin(t*8.2 - ph + k)*h*.13*Math.pow(t,.7) + Math.sin(t*15 - ph*1.6 + k)*h*.035*t;
  for (let i=0;i<=N;i++) { const t = i/N, sag = t*t*h*.1; T.push([w*t*(1-.03*Math.sin(t*8.2-ph)), wave(t,0)+sag]); B.push([w*t*(.965-.04*Math.sin(t*8.2-ph+.7)) , h + wave(t,.55)*1.1 + sag*.7]); }
  // frayed fly end
  const pts = a => a.map(p => f(p[0])+' '+f(p[1])).join('L'); const e1 = T[N], e2 = B[N]; let fr = ''; for (let i=1;i<9;i++) { const k=i/9; fr += `L${f(e1[0]+(e2[0]-e1[0])*k + (i%2?9:-9))} ${f(e1[1]+(e2[1]-e1[1])*k)}`; }
  const d = `M${pts(T)}${fr}L${pts(B.slice().reverse())}Z`; let sh = '';
  for (let i=0;i<N;i++) { const t = (i+.5)/N, s = Math.cos(t*8.2-ph+.25)*Math.min(1,t*3+.25); const c = s>0?'#2a0a10':(o.hi||'#ffb765'); sh += `<path d="M${T[i].map(f).join(' ')}L${T[i+1].map(f).join(' ')}L${B[i+1].map(f).join(' ')}L${B[i].map(f).join(' ')}Z" fill="${c}" stroke="${c}" stroke-width="1" opacity="${f(Math.abs(s)*(s>0?4.2:4))/10}"/>`; }
  if (o.plain) return P(d, col);
  return P(d, col) + clip(d, `<g filter="url(#blur8)">${sh}</g>` + L(`M${pts(T)}`, '#ffd9a0', 5, 'opacity=".55"') + L(`M${pts(B)}`, '#3b0d10', 7, 'opacity=".4"')); }
function flame(s = 1, sw = 0) { return g(glow(0,-45,150,'#ffb347',.75) + P(`M-30 0C-52 -45 -22 -62 ${-14+sw} -122C${4+sw} -98 8 -92 12 -76C22 -84 22 -92 22 -98C46 -58 42 -24 28 0C14 12 -16 12 -30 0Z`, '#D9572B') + P(`M-20 0C-34 -34 -12 -48 ${-4+sw*.7} -88C12 -58 30 -34 18 0C8 8 -12 8 -20 0Z`, C.tur) + P(`M-10 0C-18 -20 -4 -30 ${sw*.4} -52C10 -32 16 -18 9 0C4 5 -6 5 -10 0Z`, '#FFF3CF'), {s}); }
function torch(len, s = 1, sw = 0) { return P(`M-8 0L-10 ${-len}H10L8 0Z`, '#5a3826') + L(`M-4 0V${-len}`, '#b97b45', 3, 'opacity=".7"') + P(`M-20 ${-len+34}L-24 ${-len-12}Q0 ${-len-24} 24 ${-len-12}L20 ${-len+34}Q0 ${-len+42} -20 ${-len+34}Z`, '#3a2320') + L(`M-20 ${-len+22}Q0 ${-len+30} 20 ${-len+22}M-22 ${-len+4}Q0 ${-len+12} 22 ${-len+4}`, '#8c5a36', 4) + g(flame(s, sw), {y:-len-10}); }

// ---------- people. Head units: face about 200 wide, centre (0,0). t = head turn -1..1 (left..right). lit = side the light is on (-1/1)
function head(o) {
  const sk = o.skin||'#9a5f3c', t = o.t||0, lit = o.lit||1, e = Object.assign({ bi:0, bo:0, open:1, low:0, gx:0, gy:0, mo:0, mw:1, sm:0, teeth:1, frown:0 }, o.e);
  const sh = o.shade||mix(sk, C.ink, .55), hi = o.hi||mix(sk, C.tur, .5), dk = mix(sk, C.ink, .72), hair = o.hair||'#1d1716', jaw = o.jaw||1, age = o.age||0, jd = e.mo*20;
  const near = t<0?1:-1, a = Math.abs(t), X = x => x*(1-a*.1)+t*32; // near side = side turned to us
  const xl = -98 + (t<0? -2*a: 7*a), xr = 98 + (t>0? 2*a : -7*a);
  const face = `M${xl} -62C${xl-6} 8 ${xl+6} 58 ${-74*jaw+t*16} ${98}C${-56*jaw+t*20} ${134+jd*.8} ${-28+t*22} ${152+jd} ${t*22} ${152+jd}C${28+t*22} ${152+jd} ${56*jaw+t*20} ${134+jd*.8} ${74*jaw+t*16} 98C${xr-6} 58 ${xr+6} 8 ${xr} -62C${xr} -150 ${xl} -150 ${xl} -62Z`;
  let s = '';
  if (o.back) s += o.back;
  const ear = sd => g(P('M0 -26C22 -40 34 -14 26 8C22 26 10 38 0 30Z', sk) + P('M6 -14C18 -20 22 -4 16 8C12 16 8 18 5 14Z', sh, 'opacity=".6"') + (o.earring?`<circle cx="9" cy="36" r="6.5" fill="${C.tur}"/>`:''), { x: sd*(sd*near>0||a<.15? 95-a*22 : 90), y: 8, flip: sd<0 });
  if (a<.15 || near>0) s += ear(1); if (a<.15 || near<0) s += ear(-1);
  s += P(face, sk);
  // planes: shade side, cheek, jaw, eye sockets
  let pl = P(lit>0 ? `M-140 -200H${-30+t*28}C${-6+t*30} -60 ${-52+t*30} 20 ${-34+t*28} 80C${-30+t*28} 120 ${-20+t*24} 150 ${t*22-10} 190H-140Z` : `M140 -200H${30+t*28}C${6+t*30} -60 ${52+t*30} 20 ${34+t*28} 80C${30+t*28} 120 ${20+t*24} 150 ${t*22+10} 190H140Z`, sh, 'opacity=".5"');
  pl += `<g filter="url(#blur8)">` + P(`M${X(-78)} -40Q${X(-40)} -58 ${X(-10)} -30Q${X(-14)} 10 ${X(-44)} 14Q${X(-80)} 10 ${X(-78)} -40Z M${X(78)} -40Q${X(40)} -58 ${X(10)} -30Q${X(14)} 10 ${X(44)} 14Q${X(80)} 10 ${X(78)} -40Z`, sh, 'opacity=".42"') + `<ellipse cx="${X(lit*58)}" cy="40" rx="27" ry="17" fill="${hi}" opacity=".5"/><ellipse cx="${X(0)}" cy="${-62}" rx="46" ry="16" fill="${hi}" opacity=".3"/><ellipse cx="${t*22}" cy="${130+jd}" rx="30" ry="12" fill="${hi}" opacity=".22"/></g>`;
  if (o.stubble) pl += `<g filter="url(#blur8)">` + P(`M${xl} 40Q${X(-50)} 70 ${X(0)} 62Q${X(50)} 70 ${xr} 40V200H${xl}Z`, hair, `opacity="${o.stubble}"`) + '</g>';
  s += clip(face, pl) + cres(face, -lit*9, 5, hi, .85);
  // cheek folds and age lines
  const fold = .35+e.sm*.4+e.mo*.35+age*.3; s += L(`M${X(-33)} 44Q${X(-55-e.sm*6)} 62 ${X(-52)} ${88+jd*.4}M${X(33)} 44Q${X(55+e.sm*6)} 62 ${X(52)} ${88+jd*.4}`, dk, 3.4, `opacity="${Math.min(.85,fold)*(o.young?.22:1)}"`);
  if (age) s += L(`M${X(-46)} -74Q${X(0)} -82 ${X(46)} -74M${X(-40)} -88Q${X(0)} -96 ${X(40)} -88`, dk, 3, `opacity="${age*.6}"`);
  if (e.bi<-5) s += L(`M${X(-8)} -44Q${X(-5)} -34 ${X(-9)} -26M${X(8)} -44Q${X(5)} -34 ${X(9)} -26`, dk, 3.4, 'opacity=".7"');
  if (e.bi>8) s += L(`M${X(-26)} -72Q${X(0)} -80 ${X(26)} -72M${X(-18)} -84Q${X(0)} -90 ${X(18)} -84`, dk, 3, 'opacity=".55"');
  // eyes
  for (const sd of [-1,1]) { const far = sd*near<0 && a>.15, k = far? 1-a*.3 : 1, w = 25*k, op = Math.max(.05,e.open), hU = 21*op, hL = 11*(1-e.low*.6), cx = X(sd*43), cy = -4;
    const eye = `M${-w} 2C${-w*.55} ${-hU} ${w*.5} ${-hU-1} ${w} ${sd*-1}C${w*.5} ${hL} ${-w*.5} ${hL+1} ${-w} 2Z`;
    let ey = P(eye, o.eyeW||'#F3E8D2') + clip(eye, `<g transform="translate(${e.gx*11} ${-2+e.gy*7})"><circle r="13" fill="${o.iris||"#3a2015"}"/><circle r="12" fill="none" stroke="${o.iris2||"#6e4022"}" stroke-width="3"/><circle r="6.4" fill="#0d0908"/><circle cx="${lit*4.6}" cy="-5" r="4" fill="#fff"/></g>` + P(`M${-w} ${-26}H${w}V${-hU*.62+4}Q0 ${-hU*.62-3} ${-w} ${-hU*.62+7}Z`, '#1C1A24', 'opacity=".33"'));
    ey += L(`M${-w-2*(sd<0)} 3C${-w*.55} ${-hU} ${w*.5} ${-hU-1} ${w+2*(sd>0)} ${sd*-1+1}`, '#1b1010', 5.4) + L(`M${-w*.8} ${5}C${-w*.45} ${hL+1} ${w*.45} ${hL+1} ${w*.85} 4`, dk, 2.4, 'opacity=".75"') + L(`M${-w*.9} ${-hU*.72-5}Q0 ${-hU-11} ${w*.9} ${-hU*.72-6}`, dk, 2.6, 'opacity=".6"');
    if (age||e.low>.3) ey += L(`M${-w*.6} ${hL+8}Q0 ${hL+14} ${w*.7} ${hL+7}`, dk, 2.4, 'opacity=".5"');
    s += g(ey, { x: cx, y: cy, s: o.eye||1 });
    // brow: thick tapered hair shape; bi>0 lifts the inner end, bo>0 lifts the outer end
    const bx = X(sd*43), iy = -34-e.bi, oy = -34-e.bo, th = o.brow||10; const ix = -sd*30*k, ox = sd*35*k;
    s += g(P(`M${ix} ${iy+th*.5}Q${ix*.2+ox*.25} ${(iy+oy)/2-13} ${ox} ${oy+5}Q${ix*.1+ox*.35} ${(iy+oy)/2-13-th} ${ix} ${iy-th*.7}Q${ix-sd*5} ${iy} ${ix} ${iy+th*.5}Z`, o.browC||hair), { x: bx }); }
  // nose
  const nx = X(0)+t*20, ns = t||-lit*.35; s += P(`M${X(-7)} -24C${X(-7)+ns*14} 6 ${nx-20} 26 ${nx-24} 40C${nx-20} 54 ${nx-6} 54 ${nx} 57C${nx+6} 54 ${nx+20} 54 ${nx+24} 40C${nx+20} 26 ${X(7)+ns*14} 6 ${X(7)} -24Z`, mix(sk,hi,.22));
  s += P(lit>0?`M${X(-7)} -24C${X(-7)+ns*14} 6 ${nx-20} 26 ${nx-24} 40C${nx-20} 54 ${nx-6} 54 ${nx} 57C${nx-3} 40 ${nx-4} 14 ${X(-1)} -24Z`:`M${X(7)} -24C${X(7)+ns*14} 6 ${nx+20} 26 ${nx+24} 40C${nx+20} 54 ${nx+6} 54 ${nx} 57C${nx+3} 40 ${nx+4} 14 ${X(1)} -24Z`, sh, 'opacity=".6"');
  s += L(`M${nx-24} 40C${nx-24} 53 ${nx-12} 52 ${nx-9} 51M${nx+24} 40C${nx+24} 53 ${nx+12} 52 ${nx+9} 51`, dk, 3.6) + `<path d="M${X(lit*2)} -14Q${X(lit*3)+ns*10} 10 ${nx+lit*7} 33" fill="none" stroke="${hi}" stroke-width="7" stroke-linecap="round" opacity=".5"/>` + `<ellipse cx="${nx-11}" cy="51" rx="5" ry="3" fill="#1b0d0b"/><ellipse cx="${nx+11}" cy="51" rx="5" ry="3" fill="#1b0d0b"/>`;
  // mouth
  const mx = X(0)+t*8, my = e.mo>.06?88:95, mw = 32*e.mw, c = -e.sm*11+e.frown*9, mo = e.mo*34;
  if (e.mo>.06) { const m = `M${mx-mw} ${my+c}Q${mx} ${my-7+(e.sm?4:0)} ${mx+mw} ${my+c}Q${mx+mw*.8} ${my+mo+6} ${mx} ${my+mo+8}Q${mx-mw*.8} ${my+mo+6} ${mx-mw} ${my+c}Z`;
    s += P(m, '#3a100f') + clip(m, (e.teeth?P(`M${mx-mw} ${my-14}H${mx+mw}V${my+4+mo*.16}Q${mx} ${my+9+mo*.2} ${mx-mw} ${my+4+mo*.16}Z`, '#F1E3C6'):'') + `<ellipse cx="${mx}" cy="${my+mo+8}" rx="${mw*.62}" ry="${mo*.42}" fill="#a8483f"/>`) + L(`M${mx-mw*.85} ${my+mo*.62+c*.4}Q${mx} ${my+mo+17} ${mx+mw*.85} ${my+mo*.62+c*.4}`, o.lip||mix(sk,'#7a2b26',.5), 8); }
  else s += L(`M${mx-mw} ${my+c}Q${mx} ${my+3-c*.7} ${mx+mw} ${my+c-(e.smirk||0)}`, '#2c1210', 5) + L(`M${mx-mw*.55} ${my+15}Q${mx} ${my+20} ${mx+mw*.55} ${my+15}`, o.lip||mix(sk,'#7a2b26',.45), 7, 'opacity=".8"');
  if (o.beard) s += o.beard({ X, t, jd, hair, xl, xr, mx, my, mo, mw });
  if (o.mous) { const m = o.mous, u = e.sm*7-e.frown*4, w = 72*m*(t>0?1-a*.36:1), v = 72*m*(t<0?1-a*.36:1), y = 59, d = `M${mx} ${y}C${mx+16} ${y-9} ${mx+w*.6} ${y-2} ${mx+w} ${y-2-u-(o.curl||0)}C${mx+w*.86} ${y+25*m} ${mx+w*.4} ${y+30*m} ${mx} ${y+19*m}C${mx-v*.4} ${y+30*m} ${mx-v*.86} ${y+25*m} ${mx-v} ${y-2-u-(o.curl||0)}C${mx-v*.6} ${y-2} ${mx-16} ${y-9} ${mx} ${y}Z`;
    let hs=''; for (let i=1;i<8;i++) for (const q of [-1,1]) hs += L(`M${mx+q*i*8*m} ${y+1}Q${mx+q*(i*9+6)*m} ${y+14*m} ${mx+q*(i*9+12)*m} ${y+24*m}`, mix(o.mousC||hair, hi, .45), 1.8, 'opacity=".6"');
    s += `<g filter="url(#tiny)">${P(d, o.mousC||hair)}</g>` + clip(d, hs) + cres(d, -lit*2, 4, hi, .45); }
  if (o.top) s += o.top({ X, t, lit, xl, xr });
  return s; }
// wrapped head cloth (mundasu)
const turban = (col, o = {}) => ({ t, lit, xl, xr }) => { const sd = mix(col, '#3b2b33', .55), h = o.h||1, d = `M${xl-9} -50C${xl-34} -98 ${-88+t*8} ${-176*h} ${-10+t*4} ${-188*h}C${72+t*8} ${-190*h} ${xr+38} ${-108*h} ${xr+9} -48C${xr-34} ${-78+Math.abs(t)*4} ${40+t*30} -84 ${t*30} -80C${-40+t*30} -80 ${xl+34} -74 ${xl-9} -50Z`;
  let b = ''; const N = 6; for (let i=0;i<N;i++) { const k = i/N, y0 = -56-k*108*h, y1 = -102-k*88*h; b += P(`M${xl-46} ${y0+8}C${-50+t*20} ${y0-34} ${40+t*20} ${y1+4} ${xr+46} ${y1-22}V${y1-46}C${40+t*20} ${y1-26} ${-50+t*20} ${y0-54} ${xl-46} ${y0-16}Z`, i%2? sd : mix(col,sd,.35), `opacity="${i%2?.42:.26}"`) + L(`M${xl-46} ${y0+8}C${-50+t*20} ${y0-34} ${40+t*20} ${y1+4} ${xr+46} ${y1-22}`, sd, 3.5, 'opacity=".75"') + L(`M${xl-46} ${y0+13}C${-50+t*20} ${y0-29} ${40+t*20} ${y1+9} ${xr+46} ${y1-17}`, '#fffaf0', 2.5, 'opacity=".5"'); }
  const tail = o.tail===false?'':g(P('M0 0C20 14 34 60 26 118C14 126 -8 122 -18 112C-8 74 -14 34 -22 8Z', mix(col,sd,.25)) + L('M2 14C14 44 14 84 6 114M-10 14C0 50 -2 84 -8 112', sd, 3, 'opacity=".7"'), { x: lit>0?xl-2:xr+2, y: -70, flip: lit<0?false:true, r: 0 });
  return `<g filter="url(#tiny)">${tail}</g><g filter="url(#tiny)">${P(d, col)}</g>` + clip(d, b + P(lit>0?`M-300 -300H${-30}C-66 -170 -72 -90 -60 -40H-300Z`:`M300 -300H30C66 -170 72 -90 60 -40H300Z`, '#2b2030', 'opacity=".34"')) + cres(d, -lit*8, 7, '#FFF4DA', .75) + clip(`M-160 -80H160V-20H-160Z`, ''); };
// body from the neck: shoulders, chest, shawl. sw = shoulder half width
function body(o) { const sk = o.skin||'#9a5f3c', lit = o.lit||1, w = o.w||215, H = o.h||620, sh = mix(sk,C.ink,.55), hi = o.hi||mix(sk,C.tur,.5), cl = o.cloth||'#7A4E33', cd = mix(cl,C.ink,.5), ch = o.clothHi||mix(cl,C.tur,.42);
  const tor = `M-52 90C-50 150 -60 168 -100 182C${-w*.8} 196 ${-w} 220 ${-w-6} 300L${-w*.86} ${H}H${w*.86}L${w+6} 300C${w} 220 ${w*.8} 196 100 182C60 168 50 150 52 90Z`;
  let s = P(tor, sk) + clip(tor, P(lit>0?`M-400 60H-6C-24 160 -20 260 -30 ${H}H-400Z`:`M400 60H6C24 160 20 260 30 ${H}H400Z`, sh, 'opacity=".5"') + P('M-62 88H62V128C40 176 -40 176 -62 128Z', sh, 'opacity=".62"') + L('M-104 196C-60 190 -30 204 -8 214M104 196C60 190 30 204 8 214', sh, 5, 'opacity=".7"') + L('M0 236V400M-120 330C-80 362 -30 356 -4 338M120 330C80 362 30 356 4 338', sh, 4, 'opacity=".45"')) + cres(tor, -lit*9, 5, hi, .8);
  if (o.shawl!==false) { const a = `M-64 150C-120 160 ${-w-8} 178 ${-w-26} 300L${-w*1.02} ${H}H${-w*.1}C-40 ${H*.75} -34 320 -26 232C-30 196 -44 168 -64 150Z`, b = `M64 150C120 160 ${w+8} 178 ${w+26} 300L${w*1.02} ${H}H${-w*.55}C${-w*.1} ${H*.78} 40 380 44 232C46 196 52 168 64 150Z`;
    const folds = (sg) => { let q=''; for (let i=0;i<6;i++) q += L(`M${sg*(70+i*26)} ${156+i*9}C${sg*(66+i*30)} 280 ${sg*(20+i*30)} 420 ${sg*(-30+i*40)} ${H}`, i%2?cd:ch, i%2?6:3, `opacity="${i%2?.5:.45}"`); return q; };
    const hem = d => L(d, o.hem||C.tur, 7, 'opacity=".85"');
    s += `<g filter="url(#tiny)">${P(a, mix(cl,C.ink,lit>0?.25:.02))}</g>` + clip(a, folds(-1)) + `<g filter="url(#tiny)">${P(b, mix(cl,C.ink,lit<0?.25:.02))}</g>` + clip(b, folds(1)+hem(`M53 150C40 170 34 200 32 240C28 390 ${-w*.1-12} ${H*.76} ${-w*.55-12} ${H}`)) + cres(lit>0?b:a, -lit*10, 6, ch, .9); }
  return s; }
// hands
const hand = { // open palm, fingers up. thumb on +x
  open(sk, lit=1) { const sh = mix(sk,C.ink,.55), hi = mix(sk,C.tur,.55); const F = [[-34,-12,-58,-92],[-13,-22,-22,-122],[10,-24,14,-126],[32,-14,46,-104]]; let s = '';
    const fing = (c, w, dx=0) => F.map(q => L(`M${q[0]+dx} ${q[1]}L${q[2]+dx} ${q[3]}`, c, w)).join('') + L(`M${38+dx} 34Q${74+dx} 16 ${88+dx} -22`, c, w+1);
    s += fing(sh, 29) + fing(sk, 23, lit*1.5) + P('M-48 -16C-30 -36 30 -40 46 -16C56 20 46 60 30 84H-30C-46 56 -54 20 -48 -16Z', sk) + L('M-34 14Q0 -4 34 6M-32 32Q-4 18 18 44M22 -4Q2 34 16 66', sh, 3.4, 'opacity=".6"') + F.map(q=>L(`M${(q[0]*.45+q[2]*.55-8)} ${(q[1]*.45+q[3]*.55)}h16`, sh, 2.5, 'opacity=".5"')).join('');
    return s + fing('none',0) + L(`M${lit>0?48:-50} -4Q${lit>0?52:-54} 34 ${lit>0?34:-34} 76`, hi, 5, 'opacity=".8"'); },
  grip(sk, lit=1, hh) { const sh = mix(sk,C.ink,.55), hi = hh||mix(sk,C.tur,.55); let s = P('M-44 -46C-60 -20 -58 40 -40 62H20V-52Z', sk); // around a vertical rod at x=0
    for (let i=0;i<4;i++) { const y = -42+i*29; s += `<rect x="-34" y="${y-14}" width="${72-Math.abs(i-1)*5}" height="29" rx="14.5" fill="${sh}"/><rect x="-33" y="${y-12}" width="${69-Math.abs(i-1)*5}" height="24" rx="12" fill="${sk}"/>` + L(`M-6 ${y-8}q4 8 0 16`, sh, 2.5, 'opacity=".6"') + L(lit>0?`M${28-Math.abs(i-1)*5} ${y-6}q5 6 0 12`:`M-24 ${y-9}h40`, hi, 3.5, 'opacity=".8"'); }
    return s + L('M-34 60Q-2 70 26 44', sh, 27) + L('M-34 58Q-2 67 25 43', sk, 21); } };
function arm(pts, w, sk, lit=1, sleeve) { const [a,b,c] = pts, sh = mix(sk,C.ink,.5), hi = mix(sk,C.tur,.55), d = `M${a.join(' ')}Q${b.join(' ')} ${c.join(' ')}`; return L(d, sh, w) + `<g transform="translate(${lit*w*.09} 0)">${L(d, sk, w*.82)}</g><g transform="translate(${lit*w*.36} 0)">${L(d, hi, 5, 'opacity=".7"')}</g>`; }
const label = (x, y, txt, o={}) => `<g transform="translate(${x} ${y})" filter="url(#tiny)"><rect x="0" y="0" width="${o.w}" height="${o.h||44}" rx="6" fill="${o.bg||'#1C1A24'}" opacity="${o.op||.72}"/><text x="${o.w/2}" y="${(o.h||44)*.69}" text-anchor="middle" font-family="Baloo" font-size="${o.fs||27}" fill="${o.c||C.cream}">${txt}</text></g>`;
const illus = label(90, 222, 'Illustration', { w: 168 });
// captions: words = [[text, punch?], ...] per line
const caption = (lines, y = 1395, fs = 88) => lines.map((ln, i) => `<text x="540" y="${y+i*fs*1.04}" text-anchor="middle" font-family="Baloo" font-size="${fs}" paint-order="stroke" stroke="#1C1A24" stroke-width="17" stroke-linejoin="round" xml:space="preserve">${ln.map(([w,p]) => `<tspan fill="${p?C.tur:C.cream}">${w}</tspan>`).join(' ')}</text>`).join('');
const title = (x, y, txt, fs, o={}) => { const a = `x="${x}" y="${y}" text-anchor="${o.a||'middle'}" font-family="Slab" font-size="${fs}" ${o.ls?`letter-spacing="${o.ls}"`:''}`; return `<g filter="url(#soft)"><text ${a} fill="${o.edge||'#1C1A24'}" stroke="${o.edge||'#1C1A24'}" stroke-width="${o.sw||fs*.09}" stroke-linejoin="round" transform="translate(0 ${fs*.035})">${txt}</text><text ${a} fill="${o.c||C.cream}">${txt}</text></g>`; };
const svg = inner => `<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920"><defs>${defs}</defs>${inner}</svg>`;
G.K = { C, rng, mix, f, g, P, L, lin, glow, cres, clip, paper, frond, palm, house, flag, flame, torch, head, turban, body, hand, arm, label, illus, caption, title, svg, id, defs, grainDefs: defs };
})(typeof window !== 'undefined' ? window : globalThis);
