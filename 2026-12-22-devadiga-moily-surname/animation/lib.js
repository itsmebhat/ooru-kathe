// "Sound you can see": glowing lamp-gold lines, dark rich fills, rings of light from every drum hit. Pure functions of time T.
const cv=document.createElement('canvas'); cv.width=1080; cv.height=1920; let x=cv.getContext('2d'), T=0;
const INK='#0a0716', CREAM='#FFF3D2', TUR='#FFB92E', N0='#050818', N1='#0c1638', N2='#1a2a66';
const NIGHT={g:'#FFC45A',hot:'#FFF2C4',ring:'255,205,110',bg:['#040614','#0b1436','#1c2a62']}, WED={g:'#FFB938',hot:'#FFF0C0',ring:'255,170,190',bg:['#4a0f3d','#a32c52','#f0872e']}, DAWN={g:'#FFD071',hot:'#FFF4D0',ring:'255,225,170',bg:['#3b1a55','#c04a5a','#f7a64a']};
let P=NIGHT; const PI=Math.PI, D=PI/180, S=Math.sin, C=Math.cos;
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)), lp=(a,b,k)=>a+(b-a)*k, sg=(t,a,d)=>cl((t-a)/d);
const eo=k=>1-(1-k)**3, io=k=>k<.5?4*k*k*k:1-(2-2*k)**3/2, ei=k=>k*k*k, bk=k=>1+2.7*(k-1)**3+1.7*(k-1)**2, sm=k=>{k=cl(k);return k*k*(3-2*k);};
const pop=(t,a,d=.28)=>t<=a?0:bk(sg(t,a,d));
const rng=s=>()=>{ s|=0; s=s+0x6D2B79F5|0; let q=Math.imul(s^s>>>15,1|s); q=q+Math.imul(q^q>>>7,61|q)^q; return ((q^q>>>14)>>>0)/4294967296; };
const at=(X,Y,s,r,f)=>{ const [a,b]=Array.isArray(s)?s:[s,s]; if(Math.abs(a)<.004||Math.abs(b)<.004) return; x.save(); x.translate(X,Y); r&&x.rotate(r*D); x.scale(a,b); f(); x.restore(); };
const al=(a,f)=>{ if(a<=0) return; x.save(); x.globalAlpha*=cl(a); f(); x.restore(); };
const PP=d=>typeof d==='string'?new Path2D(d):d;
const ell=(X,Y,a,b=a,r=0)=>{ const p=new Path2D(); p.ellipse(X,Y,Math.abs(a),Math.abs(b),r,0,2*PI); return p; };
const rr=(X,Y,w,h,r=0)=>{ const p=new Path2D(); p.roundRect(X,Y,w,h,r); return p; };
const pl=(...n)=>{ const p=new Path2D(); for(let i=0;i<n.length;i+=2) i?p.lineTo(n[i],n[i+1]):p.moveTo(n[0],n[1]); p.closePath(); return p; };
function F(d,fill,lw=5,inner,line){ const p=PP(d); if(fill){ x.fillStyle=fill; x.fill(p); } if(inner){ x.save(); x.clip(p); inner(); x.restore(); } if(lw){ x.lineWidth=lw; x.lineJoin='round'; x.strokeStyle=line||P.g; x.stroke(p); } }
function L(d,c,lw=5){ x.lineWidth=lw; x.lineCap='round'; x.lineJoin='round'; x.strokeStyle=c||P.g; x.stroke(PP(d)); }
const lg=(x0,y0,x1,y1,...s)=>{ const g=x.createLinearGradient(x0,y0,x1,y1); s.forEach((c,i)=>g.addColorStop(i/(s.length-1),c)); return g; };
const rg=(X,Y,r,...s)=>{ const g=x.createRadialGradient(X,Y,0,X,Y,r); s.forEach((c,i)=>g.addColorStop(i/(s.length-1),c)); return g; };
const glow=(X,Y,r,c='255,205,110',a=.6)=>{ if(a<=0) return; x.save(); x.globalCompositeOperation='lighter'; x.fillStyle=rg(X,Y,r,`rgba(${c},${a})`,`rgba(${c},${a*.35})`,`rgba(${c},0)`); x.fillRect(X-r,Y-r,2*r,2*r); x.restore(); };
// side shading inside a clipped body part: dark on the left, warm on the right
const shade=(a,b,k=.5)=>{ x.fillStyle=lg(a,0,b,0,`rgba(12,6,34,${k})`,'rgba(12,6,34,0)','rgba(255,180,90,.16)'); x.fillRect(-900,-1400,1800,2000); };
// ---- beats
const BE=window.BEATS; const V=1250, LIFE=1.25;
const near=(t,k)=>BE.filter(b=>b[0]<=t&&b[0]>t-LIFE&&(!k||b[2]===k));
const pulse=(t=T)=>{ let a=0; for(const b of BE) if(b[0]<=t&&b[0]>t-.8) a=Math.max(a,b[1]*Math.exp(-(t-b[0])*8)); return a; };
let SX=540,SY=1100; const src=(a,b)=>{ SX=a; SY=b; };
// push that a passing ring gives to a point
function wob(X,Y){ let a=0,b=0; const dx=X-SX,dy=Y-SY,d=Math.hypot(dx,dy)||1; for(const q of near(T)){ const r=60+(T-q[0])*V, k=q[1]*Math.exp(-(((d-r)/130)**2))*(1-(T-q[0])/LIFE)*15; a+=dx/d*k; b+=dy/d*k; } return [a,b]; }
const wat=(X,Y,s,r,f,m=1)=>{ const [a,b]=wob(X,Y); at(X+a*m,Y+b*m,s,(r||0)+a*.12*m,f); };
function rings(k=1,front){ x.save(); x.globalCompositeOperation='lighter'; for(const q of near(T)){ const age=(T-q[0])/LIFE, r=60+(T-q[0])*V, a=(1-age)**1.4*q[1]*k, bell=q[2]==='b'; const c=bell?'190,220,255':P.ring; if(front){ const w=190; const g=x.createRadialGradient(SX,SY,Math.max(0,r-w),SX,SY,r+w*.4); g.addColorStop(0,`rgba(${c},0)`); g.addColorStop(.75,`rgba(${c},${a*.17})`); g.addColorStop(1,`rgba(${c},0)`); x.fillStyle=g; x.fillRect(0,0,1080,1920); x.lineWidth=2.5; x.strokeStyle=`rgba(${c},${a*.35})`; x.stroke(ell(SX,SY,r)); }
  else { for(const [w,o] of [[38,.16],[14,.35],[5,.95]]){ x.lineWidth=w*(.5+.7*q[1]); x.strokeStyle=`rgba(${c},${a*o})`; x.stroke(ell(SX,SY,r)); } x.lineWidth=2.5; x.strokeStyle=`rgba(${c},${a*.4})`; x.stroke(ell(SX,SY,r*.86)); } } x.restore(); }
// stick height above the drum for hand 0/1: 0 = touching
const HB=[0,1].map(h=>BE.filter(b=>b[2]!=='b').filter((b,i)=>i%2===h));
function strike(t,h){ let p=-9,n=999; for(const b of HB[h]){ if(b[0]<=t) p=b[0]; else { n=b[0]; break; } } const amp=.45+.55*cl((n-p)/1.1); return amp*Math.min(sm((t-p)/Math.min(.2,(n-p)*.5)),1-Math.exp(-(((n-t)/.1)**1.5))); }
const anyhit=t=>{ let p=-9,n=999; for(const b of BE){ if(b[1]<.75) continue; if(b[0]<=t) p=b[0]; else { n=b[0]; break; } } return Math.min(sm((t-p)/.18),1-Math.exp(-(((n-t)/.09)**1.5))); };
// ---- sky and light
function night(o={}){ const [a,b,c]=o.bg||P.bg; x.fillStyle=lg(0,0,0,1920,a,b,c); x.fillRect(0,0,1080,1920); if(o.stars!==0){ const R=rng(8); for(let i=0;i<90;i++){ const X=R()*1080,Y=R()*1000,r=1+R()*2.2; x.globalAlpha=.25+.5*Math.abs(S(T*1.3+i)); x.fillStyle='#ffe9b8'; x.fill(ell(X,Y,r)); } x.globalAlpha=1; } glow(SX,SY,820,P.ring,.12+.3*pulse()*(o.p??1)); }
function embers(n=36,c='255,205,110'){ const R=rng(21); x.save(); x.globalCompositeOperation='lighter'; for(let i=0;i<n;i++){ const X0=R()*1080,sp=40+R()*90,ph=R()*2000,r=2+R()*4; const Y=1950-((T*sp+ph)%2000), X=X0+S(T*.8+i)*30; const [a,b]=wob(X,Y); x.fillStyle=`rgba(${c},${.25+.4*Math.abs(S(T*2+i*1.7))})`; x.fill(ell(X+a*2,Y+b*2,r)); } x.restore(); }
function shafts(X,Y,n,a,c='255,205,110',sp=.05){ if(a<=0) return; x.save(); x.globalCompositeOperation='lighter'; for(let i=0;i<n;i++){ const g=i/n*2*PI+T*sp; x.fillStyle=rg(X,Y,1500,`rgba(${c},${a})`,`rgba(${c},0)`); x.beginPath(); x.moveTo(X,Y); x.lineTo(X+1600*C(g),Y+1600*S(g)); x.lineTo(X+1600*C(g+PI/n*.8),Y+1600*S(g+PI/n*.8)); x.fill(); } x.restore(); }
// ---- lettering
const FT=(z,f='Righteous')=>x.font=`${z}px ${f}`;
function word(s,z,o={}){ FT(z,o.f); x.textAlign='center'; x.textBaseline='alphabetic'; x.lineJoin='round'; x.lineWidth=z*.24; x.strokeStyle=INK; x.strokeText(s,0,0); x.lineWidth=z*.085; x.strokeStyle=o.line||P.g; x.strokeText(s,0,0); x.fillStyle=o.c||CREAM; x.fillText(s,0,0); }
const tw=(s,z,f)=>{ FT(z,f); return x.measureText(s).width; };
// title: lands with a ring-like overshoot, letters shake with each hit
function title(s,X,Y,z,a,o={}){ if(T<a) return; const w=tw(s,z,o.f); if(w>860) z*=860/w; const k=o.now?1:eo(sg(T,a,.22)); const cs=o.f==='Kan'?[s]:[...s]; FT(z,o.f); let q=-x.measureText(s).width/2; const ws=cs.map(c=>x.measureText(c).width); al(k*2.5,()=>at(X,Y,lp(1.5,1,k)*(1+pulse()*.05*(o.sh??1)),o.r||0,()=>{ for(const m of [0,1]) { let u=q; cs.forEach((c,i)=>{ const j=(o.sh??1)*pulse()*z*.05, dx=S(T*70+i*2)*j, dy=C(T*63+i*3)*j; at(u+ws[i]/2+dx,dy,1,0,()=>{ FT(z,o.f); x.textAlign='center'; x.textBaseline='alphabetic'; x.lineJoin='round'; if(!m){ x.lineWidth=z*.26; x.strokeStyle=INK; x.strokeText(c,0,0); } else { x.lineWidth=o.f?.1:z*.08; x.strokeStyle=o.line||P.g; x.strokeText(c,0,0); x.fillStyle=o.c||CREAM; x.fillText(c,0,0); } }); u+=ws[i]; }); } })); }
// a small lit sign
function tag(s,X,Y,a,o={}){ const k=pop(T,a); if(!k) return; const z=o.z||56, w=tw(s,z)+64, h=z*1.55; wat(X,Y,k,o.r||0,()=>{ F(rr(-w/2,-h/2,w,h,h*.28),o.c||'#1a1140',6); FT(z); x.textAlign='center'; x.textBaseline='middle'; x.fillStyle=o.tc||CREAM; x.fillText(s,0,z*.05); }); }
// ---- props
function flame(X,Y,s,o={}){ const f=1+.12*S(T*11+X)+.35*pulse(); at(X,Y,s,S(T*6+X*.3)*4,()=>{ x.save(); x.globalCompositeOperation='lighter'; x.fillStyle=rg(0,-14,90,`rgba(255,180,70,${.5*(o.a??1)})`,'rgba(255,150,50,.12)','rgba(255,150,50,0)'); x.fillRect(-90,-104,180,180); x.restore(); at(0,0,[1,f],0,()=>{ x.fillStyle='#ff9a2e'; x.fill(PP('M0,-46 C20,-18 13,0 0,0 C-13,0 -20,-18 0,-46Z')); x.fillStyle='#fff3c0'; x.fill(PP('M0,-27 C10,-11 6,-2 0,-2 C-6,-2 -10,-11 0,-27Z')); }); }); }
function diya(X,Y,s,on=1){ wat(X,Y,s,0,()=>{ F('M-34,-8 Q0,8 34,-8 Q26,26 0,26 Q-26,26 -34,-8Z','#5a2a18',4); if(on>0) at(0,-6,on,0,()=>flame(0,0,1)); }); }
function standlamp(X,Y,s){ wat(X,Y,s,0,()=>{ F('M-70,0 Q-60,-26 -16,-32 L-11,-300 H11 L16,-32 Q60,-26 70,0Z','#6a3d12',5); for(const [y,w] of [[-300,74],[-190,56]]){ F(`M${-w},${y-6} Q0,${y+34} ${w},${y-6} Q0,${y-20} ${-w},${y-6}Z`,'#8a5316',5); for(const q of [-.8,0,.8]) flame(q*w,y-8,.8); } F('M-9,-318 L0,-372 L9,-318Z','#8a5316',4); }); }
function palm(X,Y,h,s=1,l=0,c='#0f3b3a'){ const w=S(T*1.1+X)*2; const [a,b]=wob(X+l,Y-h); at(X,Y,1,0,()=>{ const tx=l+a*1.6,ty=-h+b; F(`M${-17*s},0 Q${l*.2-14*s},${-h*.5} ${tx-9*s},${ty} L${tx+9*s},${ty} Q${l*.2+14*s},${-h*.5} ${17*s},0Z`,'#2a1c3a',4); for(const g of [-168,-140,-108,-72,-40,-12,14,192]) at(tx,ty,s,g+w*(1+Math.abs(g+90)/90)+a*.6,()=>{ const n=g+90, u=n>0?1:-1, dr=(Math.abs(n)>150?44:58)*u; F(`M0,0 Q95,${-34*u} 215,${dr} Q188,${dr*.75} 178,${dr*.95} Q160,${dr*.5} 146,${dr*.74} Q126,${dr*.25} 108,${dr*.55} Q90,${dr*.05} 70,${dr*.4} Q48,0 0,${8*u}Z`,c,3.5); }); }); }
// string of festival bulbs between two points; on = 0..1 how many are lit
function bulbs(x0,y0,x1,y1,sag,n,on=1,cs=['#ffcf5a','#ff8a5c','#7fe0d0']){ L(`M${x0},${y0} Q${(x0+x1)/2},${(y0+y1)/2+sag*2} ${x1},${y1}`,'rgba(255,196,90,.35)',3); for(let i=0;i<=n;i++){ const k=i/n, X=(1-k)**2*x0+2*k*(1-k)*(x0+x1)/2+k*k*x1, Y=(1-k)**2*y0+2*k*(1-k)*((y0+y1)/2+sag*2)+k*k*y1, [a,b]=wob(X,Y), lit=k<=on, c=cs[i%cs.length]; if(lit){ x.save(); x.globalCompositeOperation='lighter'; x.globalAlpha=.3+.5*pulse(); x.fillStyle=c; x.fill(ell(X+a*1.5,Y+12+b*1.5,20)); x.restore(); } F(ell(X+a*1.5,Y+12+b*1.5,9,11),lit?c:'#1a1c3c',2); } }
// marigold garland
function garland(x0,y0,x1,y1,sag,r=13,cs=['#ff9d1e','#ffc531']){ const n=Math.max(4,Math.round((Math.hypot(x1-x0,y1-y0)+Math.abs(sag)*1.2)/(r*1.7))); for(let i=0;i<=n;i++){ const k=i/n, X=(1-k)**2*x0+2*k*(1-k)*(x0+x1)/2+k*k*x1, Y=(1-k)**2*y0+2*k*(1-k)*((y0+y1)/2+sag*2)+k*k*y1; const [a,b]=wob(X,Y); F(ell(X+a,Y+b,r),cs[i%2],2.5,null,'#7c2c10'); x.fillStyle='rgba(255,240,180,.6)'; x.fill(ell(X+a-r*.25,Y+b-r*.3,r*.35)); } }
const tiles=(x0,x1,y0,y1,g=30)=>{ for(let j=0,y=y0;y<y1;y+=g*.8,j++) for(let X=x0+(j%2)*g/2;X<x1;X+=g) L(`M${X},${y} q${g/2},${g*.6} ${g},0`,'rgba(255,196,90,.4)',2.5); };
// temple front: tiled sloping roofs, bright empty doorway full of lamps, steps. Y = foot of the steps. lit 0..1
function temple(X,Y,s,lit=1,o={}){ at(X,Y,s,0,()=>{ const st=o.steps??7;
 F('M-430,-640 H430 V-230 H-430Z','#1d1238',5,()=>{ for(let j=0;j<8;j++) for(let i=-7;i<8;i++) L(`M${i*64+(j%2)*32},${-640+j*54} v54 M-430,${-640+j*54} h860`,'rgba(255,196,90,.13)',2.5); });
 for(const q of [-1,1]) for(let j=0;j<4;j++) for(let i=0;i<4;i++) if(((i*3+j*5)%16)/16<lit) flame(q*(215+i*54),-300-j*78,.62);
 for(const q of [-1,1]) F(rr(q*165-24,-640,48,410),'#3a2050',5);
 // roofs
 F('M-560,-610 L-360,-800 H360 L560,-610 Q0,-575 -560,-610Z','#5a1f2a',6,()=>tiles(-560,560,-800,-590)); F('M-330,-800 L-190,-940 H190 L330,-800 Q0,-775 -330,-800Z','#5a1f2a',6,()=>tiles(-340,340,-940,-780)); F('M-22,-940 Q-34,-975 0,-1000 Q34,-975 22,-940Z M0,-1000 V-1040','#c98a34',5);
 // doorway: only light
 F('M-140,-230 V-540 Q-140,-610 0,-610 Q140,-610 140,-540 V-230Z',rg(0,-400,330,'#fffbe6','#ffdf8e','#f59a34'),8); for(let i=0;i<3;i++) for(const q of [-1,1]) flame(q*(28+i*38),-240-(i%2)*8,.7*lit); glow(0,-400,520,'255,214,130',.55*lit+.25*pulse());
 garland(-140,-560,140,-560,34,11); L(`M0,-606 L${S(T*3)*pulse()*20},-540`,P.g,4); at(S(T*3)*pulse()*20,-540,1,S(T*9)*pulse()*14,()=>F('M-22,30 C-20,-20 20,-20 22,30Z','#c98a34',4));
 // steps
 for(let i=0;i<st;i++){ const y=-230+i*(230/st), w=190+i*46; F(pl(-w,y,w,y,w+20,y+230/st,-w-20,y+230/st),`rgb(${52+i*5},${34+i*3},${82+i*3})`,4); x.fillStyle='rgba(255,205,110,.10)'; x.fillRect(-w*.6,y,w*1.2,230/st); if(o.lamps!==0) for(const q of [-1,1]) if(i/st<lit) diya(q*(w-26),y+6,.62); } }); }
// chende. origin = centre of the top skin
function chende(X,Y,s,r=0,o={}){ at(X,Y,s,r,()=>{ const h=o.h||330, w=120, e=34; F(`M${-w},0 L${-w+6},${h} A${w-6},${e} 0 0 0 ${w-6},${h} L${w},0Z`,lg(-w,0,w,0,'#3a1420','#8a3a22','#4a1a24'),5,()=>{ for(let i=-4;i<5;i++) L(`M${i*32-16},0 L${i*32},${h+30} L${i*32+16},0`,'#c9a468',4.5); x.fillStyle='rgba(8,4,24,.4)'; x.fillRect(-w,-40,46,h+90); });
 F(`M${-w-6},${h-20} A${w+6},${e} 0 0 0 ${w+6},${h-20} V${h+4} A${w+6},${e} 0 0 1 ${-w-6},${h+4}Z`,'#c07a2c',4); F(`M${-w-8},0 V26 A${w+8},${e} 0 0 0 ${w+8},26 V0Z`,'#c07a2c',4.5); F(ell(0,0,w+8,e),'#cfa468',5,()=>{ x.fillStyle=rg(0,0,130,'rgba(110,50,24,.55)','rgba(110,50,24,.05)'); x.fillRect(-140,-40,280,80); for(const q of near(T)){ const k=(T-q[0])/.35; if(k<1) L(ell(0,0,k*w,k*e),`rgba(200,90,30,${(1-k)*q[1]})`,6); } }); }); }
// hoarding: heads of people from behind, gold rim, bobbing
function crowd(Y,s=1,o={}){ const R=rng(o.sd||5), n=o.n||9; for(let i=0;i<n;i++){ const X=(i+.5+(R()-.5)*.4)/n*1180-50, y=Y+R()*50, z=s*(.85+R()*.3), c=['#141233','#1b1540','#10173a'][i%3], kind=R(); if(o.gap&&Math.abs(X-540)<o.gap) continue; const [a,b]=wob(X,y); at(X+a,y+b-pulse()*10,z,o.bow?S(i)*3:0,()=>{ F('M-130,260 C-130,120 -90,96 -34,84 L-30,50 H30 L34,84 C90,96 130,120 130,260Z',c,4); for(const q of [-1,1]) F(ell(q*60,16,11,18),c,3.5); F('M-60,14 C-66,-86 66,-86 60,14 C58,50 34,66 0,66 C-34,66 -58,50 -60,14Z',c,4,()=>L('M-40,40 Q-20,-20 0,-44 Q20,-20 40,40','rgba(255,196,90,.18)',4)); if(kind>.72){ F(ell(0,30,36,32),c,4); for(let j=0;j<11;j++){ const g=j/11*2*PI; F(ell(42*C(g),30+38*S(g),8),'#a39ab4',2,null,'#4a4468'); } } }); } }
function house(X,Y,s,o={}){ wat(X,Y,s,0,()=>{ F(rr(-170,-200,340,200),o.w||'#5b2540',5,()=>{ x.fillStyle=lg(-170,0,170,0,'rgba(20,6,40,.45)','rgba(255,190,110,.18)'); x.fillRect(-170,-200,340,200); }); F(rr(-38,-124,76,124),'#2a1030',4); (o.win||[[-118,0],[82,0]]).forEach(([a,k],i)=>{ F(rr(a,-130,44,54),k>0?'#ffe09a':'#2a1030',4); if(k>.02){ if(o.face) at(a+22,-98,.17*k,0,()=>head(o.face[i])); for(const q of [0,1]) F(pl(a+q*44,-130,a+q*44+(q?1:-1)*26*k,-138,a+q*44+(q?1:-1)*26*k,-68,a+q*44,-76),'#7a3a30',3); } }); F('M-228,-176 L-122,-316 H122 L228,-176 Q0,-156 -228,-176Z','#7c2a30',5,()=>tiles(-240,240,-316,-160,28)); }); }
function hen(X,Y,s,t){ const b=S(t*16)*7; at(X,Y,s,0,()=>{ L(`M-14,-40 L${-18+S(t*16)*20},0 h18 M12,-40 L${8-S(t*16)*20},0 h18`,P.g,6); at(0,b*.6,1,S(t*16)*4,()=>{ F('M-96,-150 C-130,-120 -70,-40 0,-38 C70,-38 82,-100 66,-160 C70,-210 20,-216 18,-168 C10,-110 -50,-110 -96,-150Z','#8a2f24',5); F(`M-50,-120 q-20,${-50-b*4} -60,${-60-b*5} q10,50 20,70Z`,'#b0482c',4); F('M-104,-156 C-150,-190 -120,-220 -96,-196 C-90,-226 -60,-206 -70,-150Z','#1d3b4a',5); F('M28,-206 q4,-30 16,-10 q12,-26 18,4 q14,-6 4,18Z','#ff4a4a',4); F('M66,-180 l34,2 l-30,12 l26,12 l-32,-4Z','#ffc53a',4); F(ell(50,-180,11),'#fff',0); F(ell(53,-179,5),INK,0); }); }); }
const ground=(Y,a,b)=>{ F(`M-20,${Y} Q300,${Y-14} 620,${Y+4} T1100,${Y-6} V2000 H-20Z`,lg(0,Y,0,1920,a,b),5); };
