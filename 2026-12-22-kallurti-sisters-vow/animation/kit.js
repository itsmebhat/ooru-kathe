// Lamp-lit shadow play engine. Canvas 2D, every frame is a pure function of time.
const W=1080,H=1920,INK='#100604',CREAM='#FBEBCB',GOLD='#F7B53B',RED='#6B1414';
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),sg=(t,a,d)=>cl((t-a)/d),lp=(a,b,k)=>a+(b-a)*k,eo=k=>1-Math.pow(1-k,3),ei=k=>k*k*k,io=k=>k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2;
const rd=a=>a*Math.PI/180,S=Math.sin,C=Math.cos,TAU=Math.PI*2;
const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c.getContext('2d',{willReadFrequently:true})};
const flick=t=>1+.025*S(t*9.1)+.02*S(t*14.7+1)+.015*S(t*23.3+2);
const Q=3,big=mk(W,H),sm=mk(W/Q,H/Q),sm2=mk(W/Q,H/Q);
// one shadow layer: draw(g) paints black shapes; blur = distance from the cloth; rim = light edge towards the lamp
function layer(M,o,draw){ const b=o.blur||0,g=b>0?sm:big; g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.clearRect(0,0,W,H);g.save();if(b>0)g.scale(1/Q,1/Q);
  g.fillStyle=g.strokeStyle=o.col||INK;g.lineCap=g.lineJoin='round';draw(g);g.restore();
  M.save();M.globalAlpha=o.a??1;
  if(b>0){sm2.clearRect(0,0,W,H);sm2.filter=`blur(${b/Q}px)`;sm2.drawImage(sm.canvas,0,0);sm2.filter='none';M.drawImage(sm2.canvas,0,0,W,H);}
  else{ if(o.rim!==0){const r=o.rim||[5,-3];M.shadowColor=o.rimc||'rgba(255,214,130,.95)';M.shadowOffsetX=r[0];M.shadowOffsetY=r[1];M.shadowBlur=2;} M.drawImage(big.canvas,0,0);} M.restore(); }
const cam=(g,c,d=1)=>{const z=1+((c.z||1)-1)*d;g.translate(540,900);g.scale(z,z);g.translate(-540-(c.x||0)*d,-900-(c.y||0)*d)};
const MOOD={lamp:['#FFE9B4','#F6B04A','#C65F20','#5E1A0E','#1A0705'],dim:['#F3B050','#B9601F','#6B2110','#2A0B07','#0C0403'],day:['#FFF9E2','#FFE9B4','#F8CF84','#DCA24E','#96602A'],dawn:['#FFF1C4','#FBBE5A','#DB6A24','#7E2413','#220A07'],red:['#FFDFA0','#EE8F34','#A8301A','#4A100C','#160504']};
function cloth(M,m,x,y,p,t){const f=flick(t)*(p||1),r=1450*f,g=M.createRadialGradient(x,y,0,x,y,r);M.fillStyle=MOOD[m][4];M.fillRect(0,0,W,H);[0,.2,.48,.8,1].forEach((s,i)=>g.addColorStop(s,MOOD[m][i]));M.fillStyle=g;M.fillRect(0,0,W,H);}
const WEAVE=(()=>{const g=mk(W,H),d=g.createImageData(W,H),r=rng(7),row=[...Array(H)].map(()=>r()),col=[...Array(W)].map(()=>r());for(let y=0,i=0;y<H;y++)for(let x=0;x<W;x++,i+=4){
  const th=((x>>1)+(y>>1))%2?6:-6,fold=S(x*.011+S(y*.0021)*1.6)*9+S(x*.027+y*.002)*5,v=234+th+(row[y]-.5)*20+(col[x]-.5)*20+(r()-.5)*16+fold;d.data[i]=v;d.data[i+1]=v-3;d.data[i+2]=v-8;d.data[i+3]=255}g.putImageData(d,0,0);return g.canvas})();
const VIG=(()=>{const g=mk(W,H),q=g.createRadialGradient(540,860,620,540,900,1240);q.addColorStop(0,'rgba(10,3,2,0)');q.addColorStop(1,'rgba(10,3,2,.72)');g.fillStyle=q;g.fillRect(0,0,W,H);return g.canvas})();
function finish(M,t,v=1){M.save();M.globalAlpha=.8+.2*flick(t);M.drawImage(BORDER,0,0);M.globalAlpha=1;M.globalCompositeOperation='multiply';M.drawImage(WEAVE,0,0);M.globalCompositeOperation='lighter';M.globalAlpha=.055;M.drawImage(WEAVE,0,0);M.globalCompositeOperation='source-over';M.globalAlpha=v;M.drawImage(VIG,0,0);M.restore()}
// ---- light
function glow(M,x,y,r,a=1,c='255,172,74'){const g=M.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,`rgba(${c},${a})`);g.addColorStop(.35,`rgba(${c},${a*.35})`);g.addColorStop(1,`rgba(${c},0)`);M.save();M.globalCompositeOperation='screen';M.fillStyle=g;M.fillRect(x-r,y-r,2*r,2*r);M.restore()}
function flame(M,x,y,s,t,h=1,gl=1){glow(M,x,y-60*s*h,330*s*(.8+.2*h)*flick(t),.55*gl);const w=S(t*7)*5+S(t*12.3)*4;for(const[k,c]of[[1,'#D9531E'],[.74,'#F9A72F'],[.46,'#FFF3CF']]){M.save();M.translate(x,y);M.scale(s*k,s*k);M.beginPath();M.moveTo(0,8);M.bezierCurveTo(-46,-6,-30,-60*h,w*1.4,-150*h);M.bezierCurveTo(26,-66*h,46,-6,0,8);M.fillStyle=c;M.fill();M.restore()}}
function ribbon(M,pts,k0,k1,t,w=1){const n=90,P=[];for(let i=0;i<=n;i++){const k=lp(k0,k1,i/n);P.push(pts(k))}M.save();M.globalCompositeOperation='lighter';M.lineCap=M.lineJoin='round';
  for(const[lw,a]of[[70,.05],[40,.09],[20,.16]]){M.strokeStyle=`rgba(255,190,90,${a})`;M.lineWidth=lw*w;M.beginPath();P.forEach((p,i)=>i?M.lineTo(p[0],p[1]):M.moveTo(p[0],p[1]));M.stroke()}
  for(let j=-2;j<=2;j++){M.strokeStyle=j?'rgba(255,214,140,.55)':'rgba(255,246,214,.95)';M.lineWidth=(j?3:6)*w;M.beginPath();P.forEach((p,i)=>{const q=i/n,o=j*13*w*S(q*Math.PI)*(1+.5*S(q*9-t*3));i?M.lineTo(p[0]+o*.3,p[1]+o):M.moveTo(p[0],p[1])});M.stroke()}
  M.fillStyle='rgba(255,240,200,.9)';for(let i=0;i<34;i++){const q=(i*.137+t*.06)%1,p=P[Math.floor(q*n)],r=S(i*7+t*2);M.beginPath();M.arc(p[0]+S(i*3.1)*40,p[1]+r*46,2+1.6*S(i+t*4)**2,0,TAU);M.fill()}M.restore()}
function motes(M,t,x,y,w,h,n,seed,a=.7){const r=rng(seed);M.save();M.globalCompositeOperation='lighter';for(let i=0;i<n;i++){const p=(r()+t*(.03+.05*r()))%1,q=x+(r()-.5)*w+S(t*.8+i)*20;M.fillStyle=`rgba(255,214,140,${a*S(p*Math.PI)*(.4+.6*r())})`;M.beginPath();M.arc(q,y+h/2-p*h,1.5+2.5*r(),0,TAU);M.fill()}M.restore()}
function sparks(M,t,t0,x,y,n,seed,pw=1,dir=-90){const u=t-t0;if(u<0||u>1.1)return;const r=rng(seed);M.save();M.globalCompositeOperation='lighter';M.lineCap='round';for(let i=0;i<n;i++){const a=rd(dir+(r()-.5)*170),v=(260+r()*620)*pw,p=k=>[x+C(a)*v*k,y+S(a)*v*k+700*k*k],A=p(u),B=p(Math.max(0,u-.035));M.strokeStyle=`rgba(255,${200+r()*50|0},${120+r()*80|0},${(1-u/1.1)})`;M.lineWidth=2+3*r();M.beginPath();M.moveTo(...B);M.lineTo(...A);M.stroke()}M.restore()}
function dust(M,t,t0,x,y,seed,s=1){const u=t-t0;if(u<0||u>1.6)return;const r=rng(seed);for(let i=0;i<9;i++){const a=(r()-.5)*2;const k=eo(u/1.6);M.save();const X=x+a*260*k*s,Y=y-(30+r()*110)*k*s,R=(50+90*k*r())*s,g=M.createRadialGradient(X,Y,0,X,Y,R);g.addColorStop(0,`rgba(255,224,170,${.3*(1-u/1.6)})`);g.addColorStop(1,'rgba(255,224,170,0)');M.fillStyle=g;M.fillRect(X-R,Y-R,2*R,2*R);M.restore()}}
function rain(M,t,a,n=130){const r=rng(5);M.save();M.lineCap='round';M.strokeStyle=`rgba(255,226,170,${a})`;for(let i=0;i<n;i++){const v=1500+r()*900,x=r()*1300-100,l=50+r()*70,y=(r()*2200+t*v)%2200-140;M.lineWidth=1.2+1.8*r();M.beginPath();M.moveTo(x-y*.12,y);M.lineTo(x-(y+l)*.12,y+l);M.stroke()}M.restore()}
// ---- leather parts
const cut=(g,f)=>{g.save();g.globalCompositeOperation='destination-out';f(g);g.restore()};
const part=(g,d,w=5)=>{const p=new Path2D(d);cut(g,()=>{g.lineWidth=w;g.stroke(p)});g.fill(p);return p};
const hole=(g,x,y,r)=>cut(g,()=>{g.beginPath();g.arc(x,y,r,0,TAU);g.fill()});
const dots=(g,x1,y1,x2,y2,n,r)=>cut(g,()=>{for(let i=0;i<n;i++){const k=n>1?i/(n-1):0;g.beginPath();g.arc(lp(x1,x2,k),lp(y1,y2,k),r,0,TAU);g.fill()}});
const line=(g,d,w)=>cut(g,()=>{g.lineWidth=w;g.stroke(new Path2D(d))});
function tap(g,x1,y1,r1,x2,y2,r2,sep=5){const a=Math.atan2(y2-y1,x2-x1);const p=new Path2D();p.arc(x1,y1,r1,a+Math.PI/2,a+Math.PI*1.5);p.arc(x2,y2,r2,a-Math.PI/2,a+Math.PI/2);p.closePath();if(sep)cut(g,()=>{g.lineWidth=sep;g.stroke(p)});g.fill(p)}
const HEAD='M-20 6C-24 -30 -46 -50 -48 -90C-48 -136 -12 -154 14 -150C42 -147 55 -126 53 -104L64 -80Q63 -74 54 -72L56 -62L51 -56Q55 -42 45 -34Q30 -28 21 -24L23 6Z';
// side-view jointed puppet, faces right. pose p: lean, head, aN/eN near arm+elbow, aF/eF far arm, tN/kN near leg+knee, tF/kF
function fig(g,x,y,s,p,o={}){const TH=190,SH=185,k=o.kind,saree=k==='woman'||k==='ajji',md=o.mode||'stand';g.save();g.translate(x,y);g.rotate(rd(o.r||0));g.scale(s*(o.flip?-1:1)*(o.sx??1),s);
  const leg=(a,kn)=>{const ax=S(rd(a))*TH,ay=C(rd(a))*TH,b=rd(a-kn);return[ax,ay,ax+S(b)*SH,ay+C(b)*SH,b]},N=leg(p.tN||0,p.kN||0),F=leg(p.tF||0,p.kF||0);
  const hip=md==='kneel'?200:md==='sit'?92:Math.max(N[3],F[3])+16;g.translate(0,-hip+(p.dy||0));
  const foot=L=>{g.save();g.translate(L[2],L[3]);g.rotate(cl(-(L[4])*.5,-.5,.7));part(g,'M-20 -14C-26 4 -20 16 -8 16H50C60 16 58 4 44 0C28 -4 16 -10 14 -20Z');g.restore()};
  const arm=(a,e,far)=>{const A=rd(a),B=rd(a+e),ex=S(A)*122,ey=C(A)*122,hx=ex+S(B)*112,hy=ey+C(B)*112;g.save();g.translate(far?14:-2,-222);
    tap(g,0,0,k==='king'?34:25,ex,ey,18);tap(g,ex,ey,18,hx,hy,12);g.save();g.translate(hx,hy);g.rotate(-B);const h=far?o.hF:o.hN;
    const pr=far?o.pF:o.pN;if(pr)pr(g,B-rd(p.lean||0));
    if(h==='fist')part(g,'M-17 -6C-22 12 -16 32 2 33C22 32 24 8 16 -6Z',3);else part(g,'M-12 -8C-18 14 -14 34 -8 52C-4 62 6 62 8 50L10 26C18 30 24 26 20 18L12 -8Z',3);
    g.restore();if(!far||o.rivF){hole(g,ex,ey,4.5);if(saree){line(g,`M${hx*.94+ex*.06-9} ${hy*.94+ey*.06-3}L${hx*.94+ex*.06+9} ${hy*.94+ey*.06+3}`,4)}}hole(g,0,0,5);g.restore();return[hx,hy]};
  const upper=fn=>{g.save();g.rotate(rd(p.lean||0));fn();g.restore()};
  if(!o.noF)upper(()=>arm(p.aF||0,p.eF||0,1));
  if(md==='stand'){ for(const L of[F,N]){ if(!saree&&k!=='king'){tap(g,0,0,40,L[0],L[1],27);tap(g,L[0],L[1],26,L[2],L[3],15);} foot(L); }
    const lx=Math.min(N[2],F[2],-10),hx=Math.max(N[2],F[2],10),by=Math.max(N[3],F[3]);
    if(saree||k==='king'){const w=p.wind||0;part(g,`M-46 -8C-74 40 -72 90 ${lx-46-w*20} ${by-6}Q${(lx+hx)/2-w*8} ${by+12} ${hx+42} ${by-8}C${hx*.5+66} 180 58 70 42 -8Z`);
      for(let q=0;q<2;q++)dots(g,lx-34-w*18,by-26-q*20,hx+30,by-28-q*20,Math.round(9+(hx-lx)/26),q?3:4.5);
      line(g,`M14 6C26 120 ${hx*.5+30} 240 ${hx*.7+12} ${by-62}M26 6C44 120 ${hx*.5+48} 240 ${hx*.7+30} ${by-62}M2 6C6 130 ${hx*.4+6} 240 ${hx*.5-8} ${by-62}`,2.6);}
    else{const kn=L=>[lp(L[0],L[2],.12),lp(L[1],L[3],.12)],a=kn(N),b=kn(F),l=Math.min(a[0],b[0])-34,r=Math.max(a[0],b[0])+36,y1=Math.max(a[1],b[1]);part(g,`M-46 -10C-60 60 ${l-6} 130 ${l} ${y1}Q${(l+r)/2} ${y1+12} ${r} ${y1-2}C${r+4} 120 54 50 42 -10Z`);dots(g,l+12,y1-18,r-12,y1-20,9,3.6);line(g,`M8 0C18 70 ${r-46} 130 ${r-44} ${y1-32}M20 0C32 70 ${r-28} 130 ${r-28} ${y1-32}`,2.6);}
  } else if(md==='kneel'){part(g,'M-46 -8C-84 40 -190 140 -214 184Q-218 204 -190 204H62C84 204 80 170 74 140C64 80 56 40 42 -8Z');for(let q=0;q<2;q++)dots(g,-186,184-q*20,58,182-q*22,17,q?3:4.5);line(g,'M10 6C22 70 40 110 40 146M24 6C40 70 58 110 58 146M-20 20C-50 90 -110 130 -140 150',2.6);}
  else {part(g,'M-48 -8C-96 20 -112 92 -60 94H196C244 92 238 40 180 34C120 26 74 4 42 -8Z');dots(g,-70,74,200,74,17,4);line(g,'M20 12C60 40 120 52 190 56M-10 14C10 44 60 60 120 62',2.6);}
  upper(()=>{ const w=p.wind||0;
    if(k==='woman'||k==='ajji'){part(g,'M-46 12C-52 -40 -40 -70 -44 -120C-52 -170 -52 -226 -22 -246C0 -256 20 -254 32 -232C44 -206 66 -176 58 -140C52 -112 36 -80 44 12Z');
      part(g,`M22 -244C-10 -262 -50 -248 -56 -200C-66 -130 ${-74-w*60} -40 ${-86-w*110} ${66-w*34}C${-60-w*96} ${78-w*30} ${-40-w*70} ${70-w*20} ${-26-w*40} ${62-w*8}C-24 -40 -14 -150 22 -244Z`,4);
      dots(g,-52,-196,-72-w*96,50-w*30,13,3.4);dots(g,-34-w*46,48-w*8,-74-w*96,52-w*30,5,3.4);dots(g,-2,-240,34,-206,5,3);}
    else if(k==='king'){part(g,'M-60 14C-74 -70 -86 -180 -60 -236C-30 -266 30 -262 50 -234C76 -180 62 -70 56 14Z');dots(g,-50,-2,48,-2,12,5);dots(g,-30,-236,44,-190,8,5);line(g,'M0 -180V-20M14 -180V-20',4);}
    else {part(g,'M-42 12C-56 -60 -66 -150 -54 -208C-42 -250 -14 -258 10 -256C38 -250 54 -214 55 -172C56 -110 40 -60 42 12Z');dots(g,-40,-4,38,-4,10,3.6);part(g,'M8 -256C-30 -262 -58 -230 -58 -190C-60 -130 -72 -70 -80 -20L-46 -14C-40 -90 -24 -190 30 -238Z',4);dots(g,-50,-186,-66,-34,9,3);}
    g.save();g.translate(4,-246);g.rotate(rd(p.head||0));part(g,HEAD,3);
    if(k==='woman'){part(g,'M-40 -120C-66 -132 -96 -112 -94 -82C-92 -54 -62 -46 -42 -62Z',4);cut(g,()=>{for(let i=0;i<7;i++){const a=rd(120+i*24);g.beginPath();g.arc(-67+C(a)*21,-88+S(a)*23,4.6,0,TAU);g.fill()}});line(g,'M-38 -66C-10 -84 0 -112 34 -132',2.6);}
    else if(k==='ajji'){part(g,'M-40 -112C-60 -122 -84 -106 -82 -84C-80 -60 -56 -56 -42 -66Z',4);line(g,'M-38 -66C-10 -84 0 -112 34 -132M-30 -100C-6 -112 4 -126 18 -140',2.4);}
    else if(k==='king'){part(g,'M-62 -96C-80 -150 -40 -196 10 -194C62 -192 78 -150 62 -112C20 -124 -20 -118 -62 -96Z');part(g,'M34 -180C30 -230 50 -262 74 -276C72 -244 70 -214 54 -176Z',3);line(g,'M-54 -120C-20 -150 30 -150 60 -134M-46 -150C-10 -176 30 -174 56 -158',4);hole(g,40,-150,8);}
    else {part(g,'M-10 -146C-24 -178 -56 -180 -58 -154C-60 -136 -44 -122 -30 -122Z',4);line(g,'M-40 -70C-14 -84 6 -110 44 -122',2.6);}
    hole(g,-4,-76,k==='woman'?6:4);g.restore();
    if(!o.noN){const h=arm(p.aN||0,p.eN||0,0);if(o.out)o.out.push(h);}
  });g.restore();}
const walk=ph=>({tN:24*S(ph),kN:Math.max(0,34*S(ph+2.1))+4,tF:-24*S(ph),kF:Math.max(0,34*S(ph+Math.PI+2.1))+4});
// child from behind, about 420 tall
function kid(g,x,y,s,o,t){g.save();g.translate(x,y+(o.walk?-Math.abs(S(t*6))*5:0));g.scale(s,s);const st=o.walk?S(t*6+(o.ph||0)):0;
  for(const d of[-1,1]){const u=Math.max(0,d*st)*26;tap(g,d*22,-130,20,d*23,-14-u,12,3);part(g,`M${d*23-15} ${-18-u}C${d*23-20} ${2-u} ${d*23-12} ${6-u} ${d*23} ${6-u}C${d*23+14} ${6-u} ${d*23+20} ${0-u} ${d*23+14} ${-18-u}Z`,3)}
  const ar=(a,q)=>{const[x1,y1,x2,y2]=q;tap(g,a*50,-262,17,x1,y1,13,4);tap(g,x1,y1,13,x2,y2,10,4)};if(o.aL)ar(-1,o.aL);if(o.aR)ar(1,o.aR);
  if(o.girl){part(g,'M-56 -276C-30 -294 30 -294 56 -276C52 -220 60 -170 92 -112Q0 -88 -92 -112C-60 -170 -52 -220 -56 -276Z');dots(g,-78,-120,78,-120,15,4);dots(g,-66,-138,66,-138,12,3);dots(g,-46,-206,46,-206,9,3)}
  else{part(g,'M-58 -276C-30 -294 30 -294 58 -276L56 -166H-56Z');part(g,'M-56 -176H56L62 -96H6L0 -130L-6 -96H-62Z');line(g,'M0 -270V-190',2.5);dots(g,-50,-108,-16,-108,4,3);dots(g,16,-108,50,-108,4,3)}
  tap(g,0,-280,18,0,-306,18,0);g.save();g.translate(0,-300);g.rotate(rd(o.head||0));part(g,'M-52 -50C-56 -108 -26 -124 0 -124C26 -124 56 -108 52 -50C50 -16 26 0 0 0C-26 0 -50 -16 -52 -50Z',4);part(g,'M-50 -66C-66 -70 -66 -38 -48 -40ZM50 -66C66 -70 66 -38 48 -40Z',2);
  if(o.girl){line(g,'M0 -122V-8',3);for(const d of[-1,1]){part(g,`M${d*26} -14C${d*56} 0 ${d*50} 50 ${d*42} 74C${d*30} 74 ${d*26} 40 ${d*16} -4Z`,4);part(g,`M${d*42} 68L${d*24} 92L${d*42} 86L${d*62} 92Z`,3);hole(g,d*42,76,4)}}else line(g,'M5 -88A6 6 0 1 1 0 -94',2.4);g.restore();g.restore()}
// joined small hands, origin = where they meet; a fingers wrap over
function clasp(g,x,y,s){g.save();g.translate(x,y);g.scale(s,s);part(g,'M-22 -34C-30 -10 -22 20 -4 30C10 34 18 18 14 0L4 -34Z',2);part(g,'M22 -34C30 -10 24 14 8 22C-6 24 -12 8 -8 -6L0 -34Z',2);for(let i=0;i<4;i++)tap(g,13,-10+i*8.5,4.6,-11,-5+i*8.2,4,1.6);g.restore()}
// ---- places
function frond(g,x,y,a,l,t,dr=.9){const A=rd(a),ex=x+C(A)*l,ey=y+S(A)*l+l*dr*Math.abs(C(A))*.62,cx=x+C(A)*l*.55,cy=y+S(A)*l*.75-l*.12,p=new Path2D();p.moveTo(x,y);p.quadraticCurveTo(cx,cy,ex,ey);const n=15,sd=C(A)>=0?1:-1;for(let i=1;i<=n;i++){const k=i/n,q=1-k,px=q*q*x+2*q*k*cx+k*k*ex,py=q*q*y+2*q*k*cy+k*k*ey,le=l*.3*S(k*2.5+.35);p.moveTo(px,py);p.lineTo(px+sd*le*.35+S(t*1.7+i)*2,py+le);p.moveTo(px,py);p.lineTo(px+sd*le*.75,py-le*.35)}g.stroke(p)}
function palm(g,x,y,h,s,t,o={}){const sw=S(t*.9+x)*10+(o.wind||0)*70,tx=x+sw+(o.bend||0);g.save();const w=(o.coco?20:12)*s;const p=new Path2D(`M${x-w} ${y}Q${x-w*.7+(o.bend||0)*.2} ${y-h*.5} ${tx-w*.55} ${y-h}H${tx+w*.55}Q${x+w*.7+(o.bend||0)*.2} ${y-h*.5} ${x+w} ${y}Z`);g.fill(p);if(o.d){let d='';for(let i=1;i<h/46;i++){const k=i*46/h,X=lp(x,tx,k*k);d+=`M${X-w} ${y-i*46}q${w} 6 ${2*w} 0`}line(g,d,2.4)}
  g.lineWidth=5.5*s;for(let i=0;i<9;i++)frond(g,tx,y-h,-200+i*27.5+S(t*1.3+i)*2+(o.wind||0)*22*(i<5?1:.4),(o.coco?250:190)*s,t,o.coco?1:.8);if(o.coco)for(let i=0;i<4;i++){g.beginPath();g.arc(tx-26*s+i*17*s,y-h+18*s,14*s,0,TAU);g.fill()}g.restore()}
function house(g,x,y,s,o={}){g.save();g.translate(x,y);g.scale(s,s);part(g,'M-190 0V-150H190V0Z');part(g,'M-250 -138L-150 -290H150L250 -138Q0 -122 -250 -138Z');let d='';for(let r=0;r<4;r++)for(let i=0;i<=16-r;i++){const w=232-r*28,X=-w+i*2*w/(16-r);d+=`M${X-10} ${-150-r*34}q10 9 20 0`}line(g,d,3);cut(g,()=>{g.fillRect(-120,-108,62,62);g.fillRect(-26,-112,58,112)});g.fillRect(-92,-108,5,62);g.fillRect(-120,-80,62,5);for(const q of[-210,-60+0,60,210])g.fillRect(q-6,-140,12,140);g.fillRect(-240,-8,480,20);g.restore()}
const ground=(g,y,a,f,ph=0)=>{g.beginPath();g.moveTo(-400,2600);for(let x=-400;x<=1500;x+=30)g.lineTo(x,y+S(x*f+ph)*a+S(x*f*2.7+ph*2)*a*.3);g.lineTo(1500,2600);g.fill()};
const grass=(g,y,n,h,seed,t,wd=0)=>{const r=rng(seed);g.beginPath();for(let i=0;i<n;i++){const x=r()*1280-100,q=h*(.4+r()*.8),b=(r()-.5)*34+S(t*2+x*.01)*6+wd*50;g.moveTo(x-7,y+8);g.quadraticCurveTo(x,y-q*.6,x+b,y-q);g.quadraticCurveTo(x+9,y-q*.5,x+8,y+8)}g.fill()};
function chisel(g,x,y,r,s=1){g.save();g.translate(x,y);g.rotate(rd(r));g.scale(s,s);part(g,'M-17 -330H17L20 -90L13 -28L0 0L-13 -28L-20 -90Z');part(g,'M-26 -352Q0 -366 26 -352L22 -322H-22Z');line(g,'M-12 -296H12M-12 -284H12M-9 -100L0 -40L9 -100',4);dots(g,0,-262,0,-150,6,4);g.restore()}
function hammer(g,x,y,r,s=1){g.save();g.translate(x,y);g.rotate(rd(r));g.scale(s,s);part(g,'M-10 40L-13 -210H13L10 40Z');part(g,'M-74 -268H62Q76 -236 62 -204H-74Q-82 -236 -74 -268Z');line(g,'M-54 -262V-210M42 -262V-210',5);dots(g,-26,-236,22,-236,4,5);dots(g,0,14,0,-40,4,3);g.restore()}
// brass lamp, origin = base; returns nothing, flame goes at y-h
function lampS(g,x,y,s,tall){g.save();g.translate(x,y);g.scale(s,s);if(tall){part(g,'M-86 0C-84 -26 -40 -30 -22 -44H22C40 -30 84 -26 86 0Z');part(g,'M-12 -40L-9 -250H9L12 -40Z');for(const q of[-90,-150,-210])part(g,`M-24 ${q}Q0 ${q-18} 24 ${q}Q0 ${q+18} -24 ${q}Z`,3);part(g,'M-104 -276Q0 -300 104 -276C92 -236 40 -230 0 -230C-40 -230 -92 -236 -104 -276Z');dots(g,-66,-258,66,-258,9,4);dots(g,-60,-12,60,-12,9,4)}else{part(g,'M-104 -56C-90 -4 -46 0 0 0C46 0 84 -8 122 -62C70 -46 -50 -44 -104 -56Z');dots(g,-54,-24,54,-24,8,4)}g.restore()}
const pot=(g,s=1)=>{g.save();g.scale(s,s);part(g,'M-34 -96H34L24 -78C70 -62 78 0 40 26H-40C-78 0 -70 -62 -24 -78Z');dots(g,-46,-34,46,-34,9,4);line(g,'M-54 -14Q0 0 54 -14',3);g.restore()};
const bundle=(g,s=1)=>{g.save();g.scale(s,s);part(g,'M-58 -6C-74 40 -40 66 0 66C40 66 74 40 58 -6C40 -26 -40 -26 -58 -6Z');part(g,'M0 -14C-20 -50 -52 -52 -40 -22ZM0 -14C20 -50 52 -52 40 -22Z',3);line(g,'M-52 6Q0 30 52 6M0 -10V62',4);g.restore()};
const finger=(g,x,y,a,l,r,b=0,n=3)=>{let X=x,Y=y,A=a;for(let i=0;i<n;i++){const L=l*(.42-.06*i),x2=X+C(rd(A))*L,y2=Y+S(rd(A))*L;tap(g,X,Y,r*(1-.1*i),x2,y2,r*(.9-.1*i),i?0:5);X=x2;Y=y2;A+=b}};
const garland=(g,x1,y1,x2,y2,sag,n,r)=>{for(let i=0;i<=n;i++){const k=i/n,x=lp(x1,x2,k),y=lp(y1,y2,k)+4*sag*k*(1-k);g.beginPath();g.arc(x,y,r*(i%3?1:1.3),0,TAU);g.fill();hole(g,x,y,r*.32)}};
// ---- text
function title(M,s,x,y,size,t,a,b,o={}){if(t<a||t>b)return;M.save();M.font=`${size}px Alfa`;const w=M.measureText(s).width,mx=o.max||880;if(w>mx){size*=mx/w;M.font=`${size}px Alfa`}const ww=M.measureText(s).width,out=1-sg(t,b-.22,.22);M.textBaseline='alphabetic';M.lineJoin='round';
  for(const ps of[0,1])for(let i=0;i<s.length;i++){const k=sg(t,a+i*.035,.34);if(k<=0)continue;const e=eo(k),X=x-ww/2+M.measureText(s.slice(0,i)).width;M.globalAlpha=e*out;const Y=y+(1-e)*36;if(!ps){M.strokeStyle='#1A0705';M.lineWidth=size*.2;M.shadowColor='rgba(255,170,60,.55)';M.shadowBlur=26;M.strokeText(s[i],X,Y);M.shadowBlur=0}else{M.fillStyle=o.c||CREAM;M.fillText(s[i],X,Y)}}M.restore()}
function pill(M,s,x,y,fs,t,a,b,o={}){if(t<a||t>b)return;const k=eo(sg(t,a,.3))*(1-sg(t,b-.2,.2));M.save();M.globalAlpha=k;M.font=`${fs}px Baloo`;const w=M.measureText(s).width+fs*1.1;M.fillStyle=o.bg||'rgba(22,7,5,.9)';M.beginPath();M.roundRect(x-w/2,y-fs*.78,w,fs*1.42,fs*.24);M.fill();M.fillStyle=o.c||CREAM;M.textAlign='center';M.fillText(s,x,y+fs*.28);M.restore()}
function captions(M,t){const c=CAPS.find(c=>t>=c[0]&&t<c[1]);if(!c)return;M.save();const fs=84;M.font=`${fs}px Baloo`;const sp=M.measureText(' ').width,ws=c[2].map(w=>[w,M.measureText(w[0]).width]);let L=[[]],lw=0;for(const w of ws){if(lw+w[1]>820){L.push([]);lw=0}L[L.length-1].push(w);lw+=w[1]+sp}
  const k=.9+.1*eo(sg(t,c[0],.14));M.translate(540,1405);M.scale(k,k);M.lineJoin='round';L.forEach((l,i)=>{const tw=l.reduce((a,w)=>a+w[1]+sp,-sp);let x=-tw/2,y=(i-(L.length-1)/2)*92+28;for(const w of l){M.strokeStyle='#140605';M.lineWidth=20;M.strokeText(w[0][0],x,y);M.fillStyle=w[0][1]?GOLD:CREAM;M.fillText(w[0][0],x,y);x+=w[1]+sp}});M.restore()}

const BORDER=(()=>{const g=mk(W,H);g.fillStyle=INK;g.strokeStyle=INK;g.lineCap='round';const q=g.createLinearGradient(0,1560,0,1660);q.addColorStop(0,'rgba(16,6,4,0)');q.addColorStop(1,'rgba(16,6,4,.96)');g.fillStyle=q;g.fillRect(0,1560,W,360);g.strokeStyle=g.fillStyle='#C9792B';g.lineWidth=4;
  const D=(x,y,r)=>{g.beginPath();g.arc(x,y,r,0,TAU);g.fill()};for(let x=18;x<W;x+=36){D(x,1652,5);D(x,1886,5)}g.fillRect(0,1672,W,4);g.fillRect(0,1862,W,4);
  for(let i=0;i<6;i++){const x=90+i*180,y=1768;g.beginPath();g.arc(x,y,62,0,TAU);g.stroke();D(x,y,9);for(let j=0;j<8;j++){const a=j*TAU/8;g.beginPath();g.ellipse(x+C(a)*34,y+S(a)*34,18,7.5,a,0,TAU);g.fill()}const X=x+90;for(const d of[-1,1]){g.beginPath();g.moveTo(X,y+d*76);g.quadraticCurveTo(X-24,y+d*44,X,y+d*14);g.quadraticCurveTo(X+24,y+d*44,X,y+d*76);g.stroke();D(X,y+d*46,4)}D(X,y,5)}return g.canvas})();
