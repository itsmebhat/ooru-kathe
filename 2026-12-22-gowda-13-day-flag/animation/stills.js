// Gate 1 stills, built from kit.js
(function (G) { const { C, rng, mix, f, g, P, L, lin, glow, cres, clip, paper, palm, house, flag, torch, flame, head, turban, body, hand, arm, label, illus, caption, title, svg } = K;
const R = { skin:'#9C6040', jaw:1.12, mous:1.12, curl:8, brow:12, stubble:.28, earring:true, top:turban('#F1E6CF') };
const ramaiah = o => g(body({ skin:R.skin, lit:o.lit, w:228, h:o.h||900, cloth:'#7A4B30' }), {}) + (o.mid||'') + g(head({ ...R, t:o.t, lit:o.lit, e:o.e }), { r:o.hr||0, y:0 });
const grass = (y, n, seed, col, h) => { const r = rng(seed); let s=''; for (let i=0;i<n;i++) { const x = r()*1120-20, k = h*(.5+r()), b = (r()-.3)*k*.7; s += `<path d="M${f(x-4)} ${f(y(x)+6)}Q${f(x+b*.3)} ${f(y(x)-k*.6)} ${f(x+b)} ${f(y(x)-k)}Q${f(x+b*.3+7)} ${f(y(x)-k*.5)} ${f(x+6)} ${f(y(x)+6)}Z" fill="${r()<.25?mix(col,C.tur,.45):mix(col,r()<.5?C.ink:C.tur,.16)}"/>`; } return s; };
const cloud = (x, y, s, c, o=1) => g(P('M-190 30C-200 -6 -150 -24 -120 -10C-110 -58 -40 -66 -16 -30C10 -76 90 -66 96 -18C130 -36 190 -10 180 30Z', c), { x, y, s, f:'tiny', o });

function opener() { const [s1,d1] = lin('#5fb0c4','#F2A06C',true,'#FCE3B2'), [s2,d2] = lin('#ffd9a0','#2a6a80',true,'#5f97a0'), [h1,e1] = lin('#7d9445','#1f4430');
  let s = d1 + d2 + e1 + `<rect width="1080" height="1920" fill="url(#${s1})"/>`;
  s += cloud(220,560,1.35,'#f3c79a',.9) + cloud(880,640,1.6,'#f0b98c',.85) + cloud(560,740,1.2,'#f9dcae',.9) + cloud(80,790,1,'#f6cf9f',.9);
  // sea (west) with dawn light on it
  s += `<rect y="775" width="1080" height="420" fill="url(#${s2})"/>`; const r = rng(5); for (let i=0;i<70;i++) { const y = 783+Math.pow(r(),1.4)*180, w = 14+(y-775)*.35*r()+10; s += `<rect x="${f(r()*1080)}" y="${f(y)}" width="${f(w)}" height="${f(2+(y-775)*.014)}" rx="2" fill="#FBE3B4" opacity="${f(.25+r()*.5)}"/>`; }
  const boat = (x,y,k) => g(P('M-60 0Q0 22 64 -6L50 16H-44Z','#3b2a2c') + P('M-6 -4V-92L52 -22Z', C.cream) + P('M-12 -4V-76L-46 -14Z', '#e6cfa4') + L('M-8 2V-98','#3b2a2c',4), { x,y,s:k,f:'tiny' }); s += boat(1010,868,.62) + boat(905,812,.34) + boat(75,850,.5);
  // sand spit with palms
  let sp = P('M-20 965C160 936 380 944 560 960S900 950 1100 938V1000H-20Z','#cdaa74') + P('M-20 972C160 950 380 958 560 970S900 962 1100 950V1010H-20Z','#55703f'); const r2 = rng(12); for (let i=0;i<20;i++) sp += g(palm(40+r2()*26,{bare:true,seed:i+3,lean:(r2()-.5)*24,col:'#3f6a42'}),{x:20+i*56,y:968}); s += g(sp,{f:'tiny'});
  // old town, three rows
  const row = (y, n, sc, seed, tint) => { const r = rng(seed); let a=''; for (let i=0;i<n;i++) { const x = (i+.5)*1130/n-25+(r()-.5)*24, yy = y+(r()-.5)*20*sc; if (r()<.42) a += g(palm(175*sc*(.8+r()*.4),{bare:sc<1,seed:i+seed,lean:(r()-.5)*50*sc,col:mix(C.green,'#d9a067',tint)}),{x:x+50*sc,y:yy}); a += g(house((104+r()*46)*sc,(74+r()*26)*sc,{roof:mix(mix(C.red,r()<.5?C.tur:'#7d2f22',r()*.25),'#e0a87c',tint),wall:mix(r()<.4?'#b9694a':C.cream,'#e0a87c',tint)}),{x,y:yy}); } return g(a,{f:'tiny'}); };
  s += P('M-20 1010C260 990 700 1000 1100 990V1400H-20Z','#4d6b40') + row(1046,14,.62,31,.34) + row(1112,11,.86,47,.18) + P('M-20 1150C300 1120 700 1160 1100 1130V1500H-20Z','#355b39') + row(1204,8,1.18,64,.04);
  s += g(palm(300,{seed:3,lean:-46}),{x:560,y:1330,f:'tiny'}) + g(palm(250,{seed:9,areca:true,lean:12}),{x:470,y:1330,f:'tiny'}) + g(palm(270,{seed:4,areca:true,lean:-8}),{x:425,y:1340,f:'tiny'});
  // hill crest
  const hy = x => 1330 - 78*Math.exp(-Math.pow((x-170)/260,2)) + x*.05; let hd = 'M-20 '+hy(-20); for (let x=0;x<=1100;x+=20) hd += `L${x} ${f(hy(x))}`; hd += 'V1960H-20Z';
  s += g(grass(hy,130,77,'#6c8a42',42) + P(hd,`url(#${h1})`) + cres(hd,-3,9,'#F4C766',.75),{f:'soft'});
  for (let k=0;k<4;k++) s += grass(x=>1450+k*130+Math.sin(x/140+k)*26,75,90+k,mix('#4f7440',C.ink,k*.14),60+k*14);
  // laterite cairn, pole, flag
  let st=''; [[-78,0,70],[-4,0,76],[70,0,64],[-42,-34,72],[34,-34,70],[-4,-66,66]].forEach(([x,y,w],i)=>{ const c = mix(C.red,i%2?C.tur:C.ink,.2); st += P(`M${x-w/2} ${y}l3 -32h${w-8}l5 32Z`,c) + L(`M${x-w/2+5} ${y-30}h${w-12}`,'#F0B070',4,'opacity=".8"') + `<circle cx="${x-8}" cy="${y-14}" r="3" fill="#5e2217"/><circle cx="${x+12}" cy="${y-10}" r="2.4" fill="#5e2217"/>`; });
  s += g(P('M-10 10L-7 -738H7L11 10Z','#5b3a28') + L('M4 0L3 -734','#E9B878',4) + L('M-16 -706H16M-15 -424H15','#d9b47a',7) + g(flag(600,285,3.3),{x:6,y:-710,r:-1}) + P('M-13 -738L0 -764L13 -738Z','#5b3a28'),{x:158,y:1300,f:'soft'}) + g(st,{x:158,y:1326,f:'tiny'});
  // Ramaiah
  s += g(ramaiah({ t:-.72, lit:-1, h:900, hr:-3, e:{ gx:-.85, gy:.3, open:.84, low:.35, bi:-1, bo:4, sm:1, mw:1.15 } }) + g(P('M-9 -430L-7 900H9L8 -430Z','#4a2f22') + L('M4 -424V900','#c98f55',3.5) + g(hand.grip(R.skin,-1),{s:.98}),{x:-172,y:470,r:3,f:'tiny'}),{ x:812, y:1090, s:1.14, f:'soft' });
  s += label(720,1512,'as we imagine him',{w:270});
  s += title(540,470,'13 DAYS',206,{c:C.cream,edge:'#7d2a1c',sw:24}) + caption([[['For'],['THIRTEEN',1],['days']]],1400,92) + illus + paper;
  return svg(s); }

const farmer = (o) => g(body({ skin:o.skin, lit:o.lit, w:o.w||190, h:760, cloth:o.cloth, hem:o.hem }),{}) + (o.mid||'') + g(head(o),{ r:o.hr||0 });
function torchlight() { const [s1,d1] = lin('#141726','#5b3426',true,'#2a2c3d'); const r = rng(8); let s = d1 + `<rect width="1080" height="1920" fill="url(#${s1})"/>`;
  for (let i=0;i<60;i++) s += `<circle cx="${f(r()*1080)}" cy="${f(r()*620)}" r="${f(1+r()*2)}" fill="${C.cream}" opacity="${f(.2+r()*.6)}"/>`;
  s += P('M-20 760C140 690 300 740 460 700S820 660 1100 740V1200H-20Z','#26313f');
  for (let i=0;i<9;i++) s += g(palm(250+r()*140,{seed:i+2,lean:(r()-.5)*70,col:'#22393a',trunk:'#231f29',areca:i%3==0,bare:true,hi:'#8a6a3c'}),{x:20+i*130,y:900});
  s += P('M-20 960H1100V1920H-20Z','#33211f') + glow(540,760,760,'#E3872F',.75);
  // banyan
  const tr = '#3a2622'; let b = P('M400 1300C450 1100 380 900 430 700C400 560 280 480 60 430L70 390C260 400 380 440 450 520C440 420 420 340 370 220L420 210C480 330 510 400 530 500C560 380 620 300 700 210L740 230C660 330 620 430 620 530C720 440 860 400 1030 400V440C860 470 700 540 660 700C700 900 640 1100 700 1300Z',tr);
  for (let i=0;i<16;i++) { const x = 90+i*61+r()*20; if (x>380&&x<700) continue; b += L(`M${f(x)} 420Q${f(x+(r()-.5)*40)} ${f(560+r()*60)} ${f(x+(r()-.5)*30)} ${f(640+r()*260)}`,mix(tr,'#8a5030',r()*.5),f(3+r()*6)); }
  let lv=''; for (let i=0;i<230;i++) { const x = r()*1160-40, y = 200+r()*250*(1-.35*Math.cos((x-540)/300)) - 60, a = r()*360, w = 20+r()*24, lit = Math.max(0,1-Math.hypot(x-250,y-560)/560); lv += `<path transform="translate(${f(x)} ${f(y)}) rotate(${f(a)})" d="M${f(-w)} 0Q0 ${f(-w*.8)} ${f(w)} 0Q0 ${f(w*.8)} ${f(-w)} 0Z" fill="${mix(mix('#1f3a30',C.ink,r()*.45),C.tur,lit*.6*r()+.02)}"/>`; }
  s += g(b,{f:'cut'}) + g(P('M-20 -20H1100V330C980 400 860 330 760 370C640 300 460 300 330 370C220 330 90 410 -20 340Z','#182a28') + lv,{f:'tiny'});
  // far crowd with torches
  let fc=''; for (let i=0;i<26;i++) { const x = 10+i*43+r()*14, y = 925+r()*42; if (x>330&&x<760) continue; const c = mix('#7a4128',C.ink,.25+r()*.45); fc += `<ellipse cx="${f(x)}" cy="${f(y)}" rx="19" ry="23" fill="${c}"/>` + P(`M${f(x-21)} ${f(y-4)}Q${f(x)} ${f(y-42)} ${f(x+21)} ${f(y-6)}Q${f(x)} ${f(y-16)} ${f(x-21)} ${f(y-4)}Z`,mix(C.cream,'#6b3d2a',.35+r()*.3)) + P(`M${f(x-40)} ${f(y+110)}Q${f(x-36)} ${f(y+22)} ${f(x)} ${f(y+24)}Q${f(x+36)} ${f(y+22)} ${f(x+40)} ${f(y+110)}Z`,mix(c,C.ink,.3)); if (i%4==1) fc += g(torch(120,.42,(r()-.5)*16),{x:x+26,y:y+40,s:.9}); }
  s += g(fc,{f:'tiny'});
  // platform (katte)
  let kt = P('M190 1160H890V1500H190Z','#7b3524') + P('M170 1140H910V1172H170Z','#c0704a'); for (let y=0;y<4;y++) for (let x=0;x<8;x++) kt += `<rect x="${196+x*88-(y%2)*30}" y="${1180+y*44}" width="82" height="38" rx="3" fill="${mix('#8f3d29',r()<.5?C.ink:C.tur,r()*.22)}"/>`; 
  // Ramaiah speaking: torch high in one hand, other palm open to the people
  const sk = R.skin, up = arm([[-196,300],[-330,330],[-318,96]],92,sk,-1) , dn = arm([[196,300],[350,350],[312,96]],88,sk,-1);
  s += g(g(up,{f:'tiny'}) + g(dn,{f:'tiny'}) + ramaiah({ t:.12, lit:-1, h:560, hr:2, e:{ gx:.25, gy:.1, open:1.08, bi:-3, bo:9, mo:.62, mw:.98 } }) + g(g(torch(250,1.15,14),{y:120}) + g(hand.grip(sk,-1),{s:.92,flip:true}),{x:-318,y:62,r:-5,f:'tiny'}) + g(hand.open(sk,-1),{x:322,y:18,r:10,s:.98,f:'tiny'}),{ x:540,y:690,s:1.02,f:'soft' });
  s += g(kt,{f:'soft'});
  // people in front
  const beard = c => ({X,t,jd,xl,xr,mx,my,mo}) => { const d = `M${xl+2} 20C${xl+14} 60 ${X(-56)} 74 ${mx-40} 78Q${mx} 66 ${mx+40} 78C${X(56)} 74 ${xr-14} 60 ${xr-2} 20C${xr+6} 110 ${X(50)} ${186+jd} ${t*24} ${204+jd}C${X(-50)} ${186+jd} ${xl-6} 110 ${xl+2} 20ZM${mx-30} 90Q${mx} 84 ${mx+30} 90Q${mx+24} ${106+mo} ${mx} ${108+mo}Q${mx-24} ${106+mo} ${mx-30} 90Z`; let q=''; for (let i=-6;i<7;i++) q += L(`M${X(i*13)} 96Q${X(i*12)} 140 ${X(i*8)} 200`,mix(c,'#4a3830',.5),2.4,'opacity=".6"'); return P(d,c,'fill-rule="evenodd"') + clip(d,q); };
  s += g(farmer({ skin:'#7f4a30', t:-.62, lit:-1, cloth:'#4b5a4a', hem:'#d9b47a', top:turban('#B5573A',{h:.86}), age:.9, hair:'#d8cbb8', browC:'#d8cbb8', brow:11, mous:1.02, mousC:'#e2d6c2', beard:beard('#dccfba'), w:190, e:{ gx:-.55, gy:-.55, open:.95, bi:-7, bo:4, frown:.2 } }),{ x:940,y:1092,s:.9,r:2,f:'soft' });
  s += g(farmer({ skin:'#a4683f', t:.6, lit:1, cloth:'#8d3b2b', top:turban(C.tur,{h:.8}), brow:9, jaw:.92, mous:.62, w:172, e:{ gx:.6, gy:-.6, open:1.3, bi:15, bo:-3, mo:.26, mw:.62, teeth:0 } }),{ x:142,y:1092,s:.9,r:-3,f:'soft' });
  // backs of heads, framing
  const back = (x,y,k,c,seed) => g(P('M-190 420C-180 190 -120 150 -60 140C60 140 170 180 190 420Z','#241a20') + P('M-88 40C-90 110 -50 150 0 150S90 110 88 40Z','#33211f') + P('M-104 40C-130 -110 -40 -140 0 -140S130 -110 104 40C60 66 -60 66 -104 40Z',c) + L('M-108 10C-50 -20 40 -50 106 -60M-100 -40C-40 -70 30 -100 78 -104M-104 40C-40 26 50 0 112 -10',mix(c,C.ink,.5),5,'opacity=".7"') + cres('M-104 40C-130 -110 -40 -140 0 -140S130 -110 104 40C60 66 -60 66 -104 40Z',0,11,'#F2A650',.95) + cres('M-190 420C-180 190 -120 150 -60 140C60 140 170 180 190 420Z',0,10,'#c96f35',.8),{x,y,s:k,f:'soft'});
  s += back(330,1610,1.02,'#5a4a48') + back(760,1600,1.05,'#6a4438') + back(545,1730,1.2,'#4a3d44') + back(90,1720,1.15,'#5b3a33') + back(1000,1735,1.2,'#4f4a4a');
  s += g(torch(330,.95,-12),{x:1020,y:1700,r:4,f:'tiny'});
  for (let i=0;i<46;i++) { const a = r()*1080, y = 380+r()*1100; s += `<circle cx="${f(a)}" cy="${f(y)}" r="${f(1.5+r()*3.4)}" fill="${r()<.5?'#FFD27A':'#F08A3C'}" opacity="${f(.4+r()*.6)}"/>`; }
  s += glow(215,440,520,'#FFB04A',.4);
  s += title(540,400,'RAMAIAH GOWDA',85,{edge:'#5a1d14',sw:16}) + label(405,424,'as we imagine him',{w:270}) + caption([[['one'],['man',1]],[['brought them'],['together',1]]],1390,82) + illus + paper;
  return svg(s); }

function twist() { const [w1,d1] = lin('#2b4256','#0f1420'); const r = rng(19); let s = d1 + `<rect width="1080" height="1920" fill="url(#${w1})"/>`;
  let br=''; for (let y=0;y<26;y++) for (let x=0;x<7;x++) br += `<rect x="${x*180-(y%2)*90+3}" y="${y*76+3}" width="173" height="69" rx="5" fill="${mix('#2f4759',C.ink,.15+r()*.4)}" opacity=".75"/>`; s += br;
  // moonlit patch on the wall: the shadow in it is a marching leader
  const pd = 'M330 420L1010 330L1050 960L390 1010Z'; s += `<g filter="url(#blur24)">${P(pd,'#9fc3d6','opacity=".45"')}</g>` + g(P(pd,'#a9c9d6'),{o:.92}) + clip(pd, br.replace(/opacity=".75"/g,'opacity=".12"'));
  s += clip(pd, P('M300 930C560 890 800 900 1080 850V1050H300Z','#1b2836') +
    g(P('M-20 -238C-38 -246 -46 -262 -48 -280L-54 -228C-64 -222 -76 -224 -84 -232C-74 -262 -72 -288 -64 -312C-62 -356 -30 -376 2 -376C40 -376 62 -350 58 -308L46 -296C52 -284 58 -276 56 -272L46 -268C44 -252 36 -242 18 -240C70 -224 96 -150 110 -40C118 10 126 40 150 66C70 90 -60 92 -130 60C-104 10 -104 -60 -92 -130C-84 -190 -60 -236 -20 -250Z','#1b2836') + L('M60 -150L118 -210','#1b2836',30) + L('M122 90V-372','#1b2836',9) + g(flag(150,86,1.2,{col:'#1b2836',plain:true}),{x:122,y:-366}),{x:778,y:846,s:.98}) +
    [[632,.56],[574,.5],[520,.45]].map(([x,k],i)=>g(P('M-16 -250C-34 -258 -42 -274 -44 -292L-50 -240C-60 -236 -70 -238 -76 -246C-68 -274 -66 -300 -58 -320C-56 -362 -26 -380 4 -380C40 -380 58 -354 54 -316L44 -304C50 -290 54 -286 52 -282L42 -278C40 -264 34 -254 16 -250C70 -230 74 -120 70 60H-70C-74 -120 -66 -230 -16 -250Z','#25384a') + L('M66 60V-400','#25384a',13) + P('M44 -396H88L82 -430C104 -470 78 -500 70 -540C52 -506 32 -470 50 -430Z','#25384a'),{x,y:900-(x-690)*.09,s:k})).join(''));
  const bar = (x,w,a,b) => P(`M${x} 330L${x+w} 326L${x+w+34} 1010H${x+34}Z`,'#14202c','opacity=".55"'); s += clip(pd, bar(480,16)+bar(842,18));
  // beam
  const [bi,bd] = lin('#bfe0ec','#3C5566'); s += bd + P('M1080 40L1080 330L340 1500H-40V1000Z',`url(#${bi})`,'opacity=".13"');
  for (let i=0;i<40;i++) { const t = r(); s += `<circle cx="${f(1060-t*880+r()*120)}" cy="${f(230+t*1000+(r()-.5)*240)}" r="${f(1+r()*2.6)}" fill="#dff0f5" opacity="${f(.2+r()*.5)}"/>`; }
  // prisoner: in shadow, one band of moonlight across the eyes
  const sk = '#46586a', hair = '#121620', hi = '#a8cbd8';
  const hairB = P('M-112 -40C-140 60 -150 170 -128 260C-60 290 60 290 128 260C150 170 140 60 112 -40C100 -150 -100 -150 -112 -40Z',hair) + L('M-120 40C-134 120 -132 190 -118 250M118 40C132 120 130 190 116 250','#3a4c5e',4,'opacity=".7"');
  const beard = ({X,t,jd,xl,xr,mx,my,mo}) => { const d = `M${xl} 14C${xl+16} 60 ${X(-58)} 72 ${mx-40} 78Q${mx} 66 ${mx+40} 78C${X(58)} 72 ${xr-16} 60 ${xr} 14C${xr+6} 100 ${X(52)} 184 ${t*24} 200C${X(-52)} 184 ${xl-6} 100 ${xl} 14ZM${mx-28} 91Q${mx} 86 ${mx+28} 91Q${mx+20} 108 ${mx} 109Q${mx-20} 108 ${mx-28} 91Z`; let q=''; for (let i=-6;i<7;i++) q += L(`M${X(i*13)} 92Q${X(i*12)} 140 ${X(i*8)} 196`,'#46586a',2.4,'opacity=".55"'); return P(d,hair,'fill-rule="evenodd"')+clip(d,q); };
  const top = ({X,t,xl,xr}) => { const d = `M${xl-10} 20C${xl-34} -80 -90 -168 4 -170C96 -168 ${xr+34} -80 ${xr+10} 20C${xr-2} -30 ${xr-10} -66 ${X(40)} -96Q${X(6)} -108 ${X(-4)} -112Q${X(-20)} -100 ${X(-46)} -88C${xl+12} -62 ${xl+2} -30 ${xl-10} 20Z`; let q=''; for (let i=0;i<7;i++) q += L(`M${X(-2)} -166Q${xl+18+i*6} ${-130+i*10} ${xl-14+i*5} ${10-i*8}M${X(2)} -166Q${xr-18-i*6} ${-130+i*10} ${xr+14-i*5} ${10-i*8}`,'#3f5264',2.6,'opacity=".6"'); return P(d,hair)+clip(d,q)+cres(d,-9,8,hi,.55); };
  const man = head({ skin:sk, shade:'#141a26', hi, t:.22, lit:1, hair, iris:'#1d2c39', iris2:'#557487', brow:11, back:hairB, beard, top, mous:.95, eyeW:'#d3e3e8', lip:'#33414f', e:{ gx:-.15, gy:.05, open:.98, low:.2, bi:11, bo:-3, frown:.55 } });
  s += g(body({ skin:sk, lit:1, w:214, h:900, cloth:'#33414f', clothHi:'#7fa3b5', hem:'#6d8ea0', hi }) + man + `${clip('M0 -176C-100 -172 -126 -90 -112 10C-104 110 -60 210 6 206C70 200 112 110 114 10C126 -90 96 -172 0 -176Z', P('M-170 -200H170V-52L-170 -30Z','#0f1420','opacity=".5"')+P('M-170 44L170 18V230H-170Z','#0f1420','opacity=".4"'))}`,{ x:470,y:1010,s:1.34,f:'soft' });
  // bars in front, hands on them
  const bars = [60,250,690,880,1050]; let ir=''; bars.forEach(x => { ir += P(`M${x-21} -20H${x+21}V1940H${x-21}Z`,'#161a24') + `<rect x="${x+9}" y="-20" width="7" height="1960" fill="#7fa3b5" opacity=".75"/><rect x="${x-15}" y="-20" width="5" height="1960" fill="#3C5566" opacity=".6"/>`; }); ir += P('M-20 1560H1100V1612H-20Z','#161a24') + `<rect y="1564" width="1080" height="6" fill="#7fa3b5" opacity=".7"/>`; bars.forEach(x => ir += `<circle cx="${x}" cy="1588" r="12" fill="#3C5566"/><circle cx="${x+3}" cy="1584" r="5" fill="#9fc3d6"/>`);
  const ar = g(arm([[150,1480],[90,1700],[214,1262]],0,sk),{}); s += g(ir,{f:'soft'});
  s += g(hand.grip(sk,1,'#a8cbd8'),{x:250,y:1190,s:1.22,f:'tiny'}) + g(hand.grip(sk,1,'#a8cbd8'),{x:690,y:1215,s:1.22,flip:true,f:'tiny'});
  const v = K.id('vg'); s += `<radialGradient id="${v}" cx=".5" cy=".5" r=".75"><stop offset=".55" stop-color="#0b0e18" stop-opacity="0"/><stop offset="1" stop-color="#0b0e18" stop-opacity=".8"/></radialGradient><rect width="1080" height="1920" fill="url(#${v})"/>`;
  s += title(540,410,'THE TWIST',138,{c:C.cream,edge:'#101624',sw:20}) + caption([[['already in a']],[['British',0],['jail',1]]],1400,90) + illus + paper;
  return svg(s); }
G.STILLS = { '1-flag-opener':opener, '2-ramaiah-torchlight':torchlight, '3-prisoner-twist':twist };
})(typeof window !== 'undefined' ? window : globalThis);
