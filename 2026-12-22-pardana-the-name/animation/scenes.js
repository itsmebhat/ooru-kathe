// Scenes. Every scene is fn(t) with t = seconds in voice_clean.m4a. Cue times come from words.json.
(function (G) {
const { C,GL,CH,n1,cl,sg,lp,eo,ei,io,bk,sq,T,CI,EL,R,txt,tag,eyes,mouth,letter,fit,spots,word,drop,popIn,bob,both,pee,bird,note,notes,lamp,person,cast,bundle,grass,hill,rays,cloud,dots,leaves,bg,once } = G.LV;
const { mix,P,L,rng,palm,house } = G.K;
const { gran,tamil,malayalam,telugu,kannada,tulu,ajji } = cast;
const pop=(t,a,d=.32)=>bk(sg(t,a,d));
const pal=(x,y,s,seed,o={})=>once('pal'+[x,y,s,seed,JSON.stringify(o)],()=>T(palm(420,Object.assign({seed,lean:seed%2?34:-30},o)),x,y,{s}));
const hs=(x,y,w,h,o={})=>once('hs'+[x,y,w,h,JSON.stringify(o)],()=>T(house(w,h,o),x,y));
const ribbon=(pts,col,w,t,o={})=>{ // smooth song ribbon through points, wavy
  let d='',n=pts.length; const q=pts.map((p,i)=>[p[0],p[1]+Math.sin(t*2.4+i*1.4)*(o.wv??14)]); d=`M${n1(q[0][0])} ${n1(q[0][1])}`; for(let i=0;i<n-1;i++){ const a=q[Math.max(0,i-1)],b=q[i],c=q[i+1],e=q[Math.min(n-1,i+2)]; d+=`C${n1(b[0]+(c[0]-a[0])/6)} ${n1(b[1]+(c[1]-a[1])/6)} ${n1(c[0]-(e[0]-b[0])/6)} ${n1(c[1]-(e[1]-b[1])/6)} ${n1(c[0])} ${n1(c[1])}`; }
  const k=o.k??1, da=k<1?`pathLength="1000" stroke-dasharray="${n1(1000*k)} 2000"`:''; return k<=0?'':L(d,col,w*2.6,da+' opacity=".18"')+L(d,mix(col,C.ink,.35),w,da+' transform="translate(0 7)" opacity=".5"')+L(d,col,w,da)+L(d,'#fff6d8',w*.28,da+' opacity=".8"'); };

// 1. OPENER: three glowing words crash into one lamp
function s1(t){ const crash=8.0, k=sg(t,crash-.55,.55), hit=t>=crash, fl=hit?Math.exp(-(t-crash)*3.2):0;
  let s=bg(C.brick)+rays(540,1010,'#C9573A',t*.09,.55+fl*.4)+dots('#fff',.05);
  s+=once('s1g',()=>hill(1240,24,1,'#7F2B22')+hill(1420,18,3,'#6A221D'));
  const words=[['PAATTU',450,1.05,-1100,0,C.tur,'Tamil'],['HAADU',665,3.2,1100,0,'#8CC37A','Kannada'],['PAADDANA',868,5.2,0,-1000,C.cream,'Tulu']];
  const surprised=hit||t>5.2&&t<6;
  // grandmother with the lamp
  const gz=t<1.4?-1:t<3?0:t<4.2?1:t<5?0:0;
  s+=person(gran({ e:{sm:hit?1:.9,mo:hit?.55+fl*.3:t>5.25&&t<5.9?.5:t>1.1&&t<1.6||t>3.3&&t<3.8?.25:0,bi:hit?16:6,bo:hit?16:6,gx:gz*.8,gy:-.75,open:hit?1.15:1.05}, aL:[-72,-160+Math.sin(t*2)*3], aR:[72,-160+Math.sin(t*2)*3], bL:-60,bR:60, sy:1+sq(t,crash,.05) }),540,1660,1.42,t);
  s+=lamp(540,1420,1.0,t,{f:hit?1.1+.5*Math.exp(-(t-crash)*1.6):.75,g:hit?1.5+fl*1.6:.75});
  let tags=''; words.forEach(([w,y,at,dx,dy,col,lab],i)=>{ const st=Math.max(-.35,at-1.35), q=eo(sg(t,at-.95,.95)); if(t<at-.95&&i) return; const qq=i===0?lp(.95,1,eo(sg(t,0,.6))):q; if(k>=1) return;
    const ang=k*k; const X=lp(540+dx*(1-qq),540+Math.sin(k*5+i*2)*180*(1-k),ang>0?ang:0), Y=lp(y+dy*(1-qq),1250,k*k), size=fit(w,190,850)*(1-.82*k), wob=t>6.4&&!k?bob(t,16,9):bob(t,6,3.4);
    s+=word(w,X,Y,size,col,both(wob,j=>({sy:1-sq(t,at+j*.03,.24),sx:1+sq(t,at+j*.03,.16),r:(1-qq)*25+k*60,eyes:j===0?{r:80,at:w[0]==='P'?.66:.66,x:w[0]==='P'?25:0,gx:k?0:Math.sin(t*1.3+i),gy:k?1:.2,open:(t*.4+i*.3+.5)%1<.04?0:1}:null})));
    const lk=pop(t,at+.12); if(lk>0&&!k) tags+=tag(lab,540+(i===1?250:-250)*(i===2?1.15:1),y+34,{s:lk,fs:34,r:i%2?3:-3}); });
  s+=tags;
  if(hit){ s+=`<circle cx="540" cy="1230" r="${n1(200+(t-crash)*2400)}" fill="none" stroke="#ffe9b0" stroke-width="${n1(60*fl)}" opacity="${n1(fl)}"/>`;
    s+=word('ONE',540,560,250,C.gold,both(drop(t,crash+.02,.05),bob(t,6,4)))+word('MOTHER',540,800,fit('MOTHER',190,870),C.cream,both(drop(t,crash+.24,.05),bob(t,6,4)));
    const r=rng(5); for(let i=0;i<26;i++){ const a=r()*6.28,v=300+r()*900,q=t-crash; if(q<1.2) s+=CI(540+Math.cos(a)*v*q,1230+Math.sin(a)*v*q+300*q*q,14*(1-q/1.2),[C.gold,C.cream,C.orange][i%3]); } }
  return s; }

// 2. BUS STOP: speech bubbles become threads to her lamp
function s2(t){ const th=11.7; let s=bg('#5FA9A0')+cloud(200+t*8,360,1.1,'#CFE8DC',.9)+cloud(900-t*7,300,.8,'#CFE8DC',.8);
  s+=once('s2b',()=>hill(700,40,2,'#4F8F4E')+T(house(300,240),180,860)+T(house(260,210,{wall:'#D98B5A'}),930,850)+pal(330,880,.95,3)+pal(790,870,1.05,8)+pal(60,900,.8,5)+hill(860,14,1,'#3E7A4A')+R(-10,1090,1100,900,'#A6512F')+R(-10,1090,1100,16,'#C97B4E')+grass(1094,'#2F6A3F',50,4,46));
  // shelter
  s+=once('s2s',()=>R(96,760,26,420,'#5B4636',6)+R(958,760,26,420,'#5B4636',6)+P('M50 770L90 660H990L1030 770Z','#C9573A')+L('M80 720H1000M62 752H1018','#8d3324',5)+R(150,1080,780,28,'#7a5a3f',8)+R(390,690,300,62,C.cream,10)+txt('BUS STOP',540,738,48,C.ink));
  const ps=[[tamil({seed:1}),215,'#EDAE34'],[malayalam({seed:2}),435,'#E77A8A'],[telugu({seed:3}),655,'#8CC37A'],[kannada({seed:4}),865,'#F2EBD8']];
  const lift=sg(t,th,.6);
  ps.forEach(([p,x,col],i)=>{ const talk=t<th?((t*1.9+i*.6)%2<1.1?Math.abs(Math.sin(t*11+i*2)):0):.35; p.e={mo:talk*.6,sm:1,gx:t<th?(i%2?-.7:.7):0,gy:t<th?0:-1,bi:t<th?4:14,bo:t<th?4:12}; p.aL=[-100,-150-40*Math.max(0,Math.sin(t*5+i))]; p.aR=t<th?[120,-240-30*Math.sin(t*6+i)]:[104,-130]; s+=person(p,x,1330,.93,t+i); });
  // bubbles
  ps.forEach(([p,x,col],i)=>{ const b=pop(t,9.3+i*.28); if(b<=0||lift>=1) return; const y=i%2?640:560; const X=[215,440,650,865][i]; s+=T(P('M-105 -62Q-105 -92 -75 -92H75Q105 -92 105 -62V10Q105 40 75 40H20L-4 82L-14 40H-75Q-105 40 -105 10Z',col)+L(`M-66 -48q16 -22 33 0t33 0t33 0t33 0M-66 -6q16 -22 33 0t33 0t33 0`,C.ink,10,'opacity=".75"'),X,y,{s:b*(1-ei(lift)),r:Math.sin(t*4+i)*4}); });
  // threads + grandmother on the hill, up top
  if(t>th-.1){ const g=eo(sg(t,th-.1,.7)); s+=T(`<circle r="560" fill="url(#gw)"/>`,540,440,{s:g});
    const kk=io(sg(t,th+.15,1.0)); ps.forEach(([p,x,col],i)=>{ s+=ribbon([[x,1000],[x+(i%2?66:-66),860],[lp(x,540,.55),690],[540,505]],col,16,t+i,{k:kk,wv:18}); });
    s+=T(person(gran({e:{sm:1,mo:.35,gy:.7,bi:8,bo:8},aL:[-62,-165],aR:[62,-165],bL:-60,bR:60}),0,0,.74,t)+lamp(0,-122,.62,t,{f:1+.25*kk,g:1+.6*kk}),540,640+ (1-g)*260,{s:g});
  } return s; }

// 3. Fall back through forest layers to one night fire
const forest=(seed,col,n)=>once('fo'+seed,()=>{ const r=rng(seed); let s=''; for(let i=0;i<n;i++){ const sd=i%2?1:-1, x=540+sd*(250+r()*420), w=36+r()*50; s+=P(`M${n1(x-w)} 2100L${n1(x-w*.6)} -200H${n1(x+w*.6)}L${n1(x+w)} 2100Z`,mix(col,'#000000',r()*.25)); } for(let i=0;i<34;i++){ const a=i/34*Math.PI*2, d=640+r()*200, x=540+Math.cos(a)*d*.82,y=960+Math.sin(a)*d*1.25; s+=T(P('M0 0C40 -60 130 -70 190 0C130 60 40 50 0 0Z',mix(col,'#5fae6b',r()*.22))+L('M10 0H170',mix(col,'#000',.3),5),x,y,{r:a*57+180+r()*60-30,s:1.2+r()*.6}); } return s; });
function s3(t){ const end=19.6, k=sg(t,14.1,end-14.1); let s=bg(C.night)+once('s3s',()=>{const r=rng(11);let q='';for(let i=0;i<70;i++)q+=CI(r()*1080,r()*900,1.5+r()*3,'#ffeec2',`opacity="${n1(.3+r()*.6)}"`);return q+hill(1130,20,2,'#14301F')+hill(1240,14,4,'#0F2418');});
  const arr=io(sg(t,18.6,1.2));
  s+=T(CI(200,640,58,'#F6E7C8')+CI(224,626,52,C.night),0,0);
  // fire + grandmother
  const fz=lp(.35,1,eo(sg(t,14.1,5.6)));
  let F=`<circle cy="-60" r="${n1(640+Math.sin(t*9)*16)}" fill="url(#gw)"/>`+person(gran({e:{sm:.9,mo:t>19.4&&t<20.9?.25+.2*Math.sin(t*12):0,gx:.4,gy:.3,bi:4,bo:4},aL:[-60,-170],aR:[126,-190+Math.sin(t*2)*8],bR:20}),-190,190,1.12,t)+person(tulu({e:{sm:1,gx:-.7,gy:-.3,bi:9,bo:8},aL:[-104,-150]}),250,190,.78,t);
  F+=T(L('M-90 24L90 -14M-90 -14L90 24M-60 34H70','#5B3A24',26)+T(lampFire(t),0,0,{s:1.35}),30,190);
  s+=T(F,540,1040,{s:fz});
  // layers fly past the camera
  const cols=['#1E4A34','#245A3C','#2A6A44','#317A4C','#3E7A4A'];
  for(let i=0;i<5;i++){ const a=14.1+(4-i)*1.0-1.2, q=sg(t,a,2.6); if(q>=1) continue; const z=Math.pow(2.9,q*2.2)*.62; s+=T(forest(21+i,cols[i],6),540-540*z,960-960*z,{s:z,o:q>.72?1-(q-.72)/.28:1}); }
  // names rush past us, older each time
  [['TULU',15.95,C.gold],['KANNADA',17.1,'#8CC37A'],['TAMIL',18.15,C.orange]].forEach(([w,a,c],i)=>{ const q=(t-a)/1.25; if(q<0||q>1) return; const z=.25+Math.pow(q,2.4)*2.6+.45*eo(cl(q*3)); s+=T(word(w,0,60,fit(w,230,700),c,j=>({r:Math.sin(j*2+t*5)*5})),540+(i%2?60:-60)*q,720-q*120,{s:z,o:q>.72?1-(q-.72)/.28:1}); });
  // "Long, long ago"
  if(t<16.1){ const o=1-sg(t,15.7,.4); s+=T(word('LONG',540,560,210,C.cream,both(popIn(t,14.1,.06),bob(t,7,3)))+(t>14.55?word('LONG',540,790,250,C.gold,both(popIn(t,14.6,.06),bob(t,7,3))):''),0,-60*(1-o),{o}); }
  if(t>19.6&&t<21.5){ s+=word('ONE OLD',540,405,130,C.cream,both(popIn(t,19.65),bob(t)))+word('LANGUAGE',540,570,130,C.gold,both(popIn(t,20.35),bob(t))); }
  if(t>21.3){ const u=eo(sg(t,21.3,.6)); const lf='M-470 0C-400 -92 -240 -104 0 -104C240 -104 400 -92 470 0C400 92 240 104 0 104C-240 104 -400 92 -470 0Z';
    s+=T(P(lf,'#1a120c','transform="translate(8 18)" opacity=".5"')+P(lf,'#D9B777')+L('M-450 0H450','#B58E4E',5)+L('M-400 -40Q0 -76 400 -40M-400 40Q0 76 400 40','#C7A262',4)+CI(-395,0,11,C.night)+CI(395,0,11,C.night)+(t>22.4?word('PROTO',0,-6,72,'#6A3B1C',both(popIn(t,22.45,.03)),{dep:3,sp:1.05})+word('DRAVIDIAN',0,84,76,'#8E2F1E',both(popIn(t,22.85,.03)),{dep:3,sp:1.05}):''),540,430+Math.sin(t*2)*8,{sx:u,sy:.5+.5*u,r:Math.sin(t*1.6)*1.5}); }
  return s; }
function lampFire(t){ const w=a=>Math.sin(t*a)*7; return P(`M-60 6C-100 -70 -40 -110 ${n1(w(7))} -215C40 -120 104 -70 60 6Q0 30 -60 6Z`,'#D9502B')+P(`M-42 6C-66 -50 -24 -80 ${n1(w(9))} -150C28 -84 70 -50 42 6Q0 22 -42 6Z`,'#F29A2E')+P(`M-22 6C-36 -30 -10 -46 ${n1(w(11))} -90C16 -48 38 -30 22 6Q0 14 -22 6Z`,'#FFE9A8'); }

// 4. PAADU, the little bird of light
function s4(t){ const a=26.25; const o=sg(t,24.9,.7); let s=bg('#24506B')+rays(540,840,'#2F6684',t*.06,.6)+dots('#fff',.05)+once('s4h',()=>hill(1300,20,1,'#1D3F52'));
  const up=t>a?1:0, by=lp(1015,850,eo(sg(t,a-.15,.6)))+Math.sin(t*3)*8;
  s+=person(gran({e:{sm:1,mo:t>a?.4:t>25.1&&t<25.5?.2:0,gx:0,gy:t<a?.8:.35,bi:t>a?12:5,bo:t>a?11:5,open:1.08},aL:[-108,-120],aR:[lp(60,0,o),lp(-170,-205,o)],bR:70,seed:0}),540,1640,1.55,t);
  s+=T(`<circle r="${n1(230+70*sg(t,25,1))}" fill="url(#gw)"/>`,540,1300);
  const b=pop(t,25.75,.45); if(b>0) s+=bird(540,lp(1300,1190,eo(sg(t,25.75,.5))),1.0*b,t,{sing:t>a,glow:1});
  if(t>a) s+=notes(t,800,1120,a,5,{h:330});
  if(t>a-.1) s+=word('PAADU',540,560,fit('PAADU',270,850),[C.gold,C.cream,C.cream,C.cream,C.cream],both(drop(t,a,.09),i=>({dy:t>a+.6?-Math.abs(Math.sin((t-a)*5-i*.55))*34:0,eyes:i===0?{r:92,at:.66,x:25,gy:.6,open:(t*.5)%1<.05?0:1}:null})));
  const k=pop(t,26.95); if(k>0) s+=T(word('= TO SING',0,40,110,'#8FD3C1',bob(t,5,5),{dep:6}),540,700,{s:k});
  return s; }

// 5. The children leave home, each on a red mud road
function s5(t){ let s=bg('#8CC3C9')+cloud(240+t*6,330,1,'#EAF4E8')+cloud(860-t*5,420,.8,'#EAF4E8');
  const roads=[[120,1500],[310,1650],[540,1750],[770,1650],[960,1500]];
  s+=once('s5b',()=>{ let q=hill(640,34,1,'#6FAE62')+pal(120,720,.8,5)+pal(960,710,.85,8)+hill(740,20,3,'#4F8F4E'); [[-60,1500],[250,1980],[540,2000],[830,1980],[1140,1500]].forEach(([x,y],i)=>{ const w=[120,150,160,150,120][i]; q+=P(`M520 790Q${(540+x)/2-20} ${(790+y)/2-60} ${x-w} ${y}H${x+w}Q${(540+x)/2+60} ${(790+y)/2-20} 560 790Z`,'#B4512F')+P(`M524 790Q${(540+x)/2-20} ${(790+y)/2-60} ${x-w} ${y}h26Q${(540+x)/2} ${(790+y)/2-50} 530 790Z`,'#D07A4C'); }); return q+T(house(420,330),540,810)+pal(290,830,1,4)+pal(800,830,1.05,9); });
  const grow=t<29.35?0:bk(sg(t,29.35,.4)), go=t<30.2?0:sg(t,30.2,4.0), w=t>30.2&&t<33.7;
  s+=person(gran({e:{sm:t>30.2?.6:1,mo:t>30.3?.18:0,bi:t>30.2?13:5,bo:t>30.2?-2:4,gy:.3},aL:[-90,-140],aR:t>30?[150,-430+Math.sin(t*9)*30]:[100,-150],bR:t>30?40:26}),540,900,.62,t);
  const mk=[tamil,malayalam,tulu,kannada,telugu], order=[0,4,1,3,2], start=[[300,1010],[420,1060],[540,1100],[660,1060],[780,1010]], end=[[165,1245],[330,1290],[560,1330],[760,1290],[925,1240]];
  order.forEach(i=>{ const x=lp(start[i][0],end[i][0],io(go)), y=lp(start[i][1],end[i][1],io(go)), base=i===2?.42:.4, tall=[.74,.76,.6,.7,.74][i]; const sc=lp(base,tall,grow)*(1+go*.22);
    const back=t>31.5&&i===2; const p=mk[i]({walk:w,wsp:11,seed:i*1.3,e:{sm:1,mo:t>29.35&&t<30.1?.5:0,gx:[-.8,-.4,0,.4,.8][i]*go,gy:back?-.6:.1,bi:6,bo:6},aL:[-108,-150+(w?Math.sin(t*11+i)*26:0)],aR:i===2?[70,-190]:[108,-150-(w?Math.sin(t*11+i)*26:0)]});
    if(i===2) p.front=bundle(80,-196,.85);
    s+=person(p,x,y,sc,t);
    const q=sg(t,32.15+i*.12,.6); if(q>0){ const bx=lp(540,x+(i<2||i===2?-132:132)*sc,io(q)), byy=lp(640,y-322*sc,io(q))-Math.sin(q*3.14)*140; s+=bird(bx,byy,.44,t+i,{fly:q<1,sing:q>=1,flip:i<2}); } });
  if(t<30.1&&t>28.7) s+=word('GREW UP',540,470,150,C.cream,both(popIn(t,29.0),bob(t)));
  if(t>30.3&&t<32) s+=word('LEFT HOME',540,470,140,C.gold,both(popIn(t,30.35),i=>({dx:(i-3.5)*sg(t,31.4,.6)*60,o:1-sg(t,31.6,.4)})));
  if(t>32.1) s+=word('PAADU',540,470,150,C.gold,both(popIn(t,32.2),bob(t,10,6)));
  return s; }

// 6. Three quick stops
const stop=(t,c,P1,w,a,lab,cols,deco,extra)=>{ let s=bg(c)+rays(540,900,mix(c,'#ffffff',.14),t*.08,.6)+deco; const b=eo(sg(t,a-.75,.5));
  s+=person(P1({e:{sm:1,mo:t>a?.55:.1,gx:.7*(1-sg(t,a,.2)),gy:t>a?-.5:.1,bi:9,bo:9},aL:[-112,-130],aR:[lp(112,150,b),lp(-130,-285,b)],bR:34}),440,1620,1.42,t);
  const bk1=pop(t,a-.45,.35); if(bk1>0) s+=bird(668,1155,.92*bk1,t,{sing:t>a})+(t>a?notes(t,740,1080,a,4,{h:240}):'');
  if(t>a-.1) s+=word(w,540,650,fit(w,250,860),cols,both(drop(t,a,.05),bob(t,8,5),i=>({eyes:i===0?{r:88,at:.66,x:25,gy:.6,gx:.3,open:(t*.6)%1<.05?0:1}:null})));
  s+=tag(lab,540,372,{s:pop(t,a-1.4),fs:58,bg:mix(c,C.ink,.62)}); return s+(extra||''); };
const s6a=t=>stop(t,'#B2452F',tamil,'PAATTU',35.15,'Tamil',[C.gold,C.cream],once('d6a',()=>hill(1180,24,1,'#8F3426')+pal(120,1240,1.15,3)+pal(960,1240,1.2,8)+grass(1250,'#6A221D',40,2,70)),t>35.85?T(word('= A SONG',0,40,96,'#FFD9A0',bob(t,5,5),{dep:6}),540,770,{s:pop(t,35.85)}):'');
const s6b=t=>stop(t,'#3E7A4A',malayalam,'PAATTU',38.25,'Malayalam',[C.gold,C.cream],once('d6b',()=>hill(1100,20,2,'#2F6A3F')+pal(90,1200,1.3,5)+pal(230,1190,.9,7)+pal(985,1200,1.3,4)+R(-10,1200,1100,800,'#2F7E94')+L('M60 1260h160M420 1300h120M780 1250h180M120 1500h200M700 1540h220','#7FC0C6',9,'opacity=".7"')));
const s6c=t=>stop(t,'#E09A26',telugu,'PAATA',40.35,'Telugu',['#B2452F',C.cream],once('d6c',()=>hill(1130,26,3,'#C47C1C')+hs(170,1210,300,250,{wall:'#F6E7C8'})+pal(960,1230,1.2,6)+grass(1240,'#8a5a12',50,9,90)));

// 7. Kannada steals the P
function s7(t){ const take=45.55, H=46.75, flip=48.65; let s=bg(C.sea)+rays(540,620,'#3A8FA6',t*.07,.6)+dots('#fff',.06)+once('s7h',()=>hill(1290,20,2,'#1F5E70')+pal(80,1290,1.1,5)+pal(1000,1290,1.15,8));
  const reach=t<take-.35?0:t<take?io(sg(t,take-.35,.35)):t<take+.6?1-io(sg(t,take+.15,.45)):0, look=t<44?Math.sin((t-41.7)*3.4):t<take?0:t<H?.0:0, sly=t>43.4;
  const bx=430, by=1650, sc=1.42;
  const pX=spots('PAADU',182,540)[0], pY=640, gone=sg(t,take+.15,.45);
  const e={sm:sly?1:.5,mo:t>H?.45:t>44&&t<45?.12:0,gx:look*1.1,gy:t>45&&t<take+.2?-1:0,bi:sly?-9:6,bo:sly?13:4,open:t>43.4&&t<44.8?.72:1,mw:28};
  const hand=[lp(-112,-(bx-pX)/sc-10,reach),lp(-150,(pY-40-by)/sc,reach)];
  const hide=t>take+.55&&t<49.6;
  if(hide||gone>0&&gone<1){ const X=lp(pX,bx-150*0-215,io(gone)), Y=lp(pY,1440,io(gone)); s+=pee(X,Y,lp(182,190,gone),t,{arms:gone<1?1:.3,gx:.6,gy:-.5,sm:-1,mo:gone<1?.8:0,brow:.6,r:gone<1?Math.sin(t*30)*10:-12+Math.sin(t*5)*4,noLegs:0}); }
  s+=person(kannada({e,aL:gone>=1?[-104,-150]:hand,aR:t>H-.35&&t<H+.3?[150,-560]:t>44&&t<take?[40,-300]:[112,-150],bL:t>take-.35&&t<take+.6?12:-26,bR:t>44&&t<take?60:30,hr:look*5,lean:look*8}),bx,by,sc,t);
  // the word
  const size=182, xs=spots('PAADU',size,540), L5=['P','A','A','D','U'];
  if(t<41.95) {} L5.forEach((c,i)=>{ const x=xs[i], sc1=pop(t,41.75+i*.07); if(sc1<=0) return; const wave=t>flip?-Math.abs(Math.sin((t-flip)*7-i*.6))*46*Math.exp(-(t-flip)*.9):0, scare=t>take&&t<H;
    if(i===0){ if(gone<=0) s+=pee(x,pY,size,t,{s:sc1,sm:t>45?-.6:.9,mo:t>45?.35:0,gx:t>45?.3:look*.8,gy:t>45?.9:.5,brow:t>45?.7:null,r:t>45?Math.sin(t*34)*4:0,noLegs:1,arms:t>45.1?1:0}); 
      if(t>=H-.28){ const k=sg(t,H-.28,.28); s+=letter('H',x,pY-(1-ei(k))*760*(1-k)+wave,size,C.orange,{sy:1+(k<1?.18:-sq(t,H,.34)),sx:1+(k<1?-.1:sq(t,H,.24)),eyes:t>H+.15?{r:62,at:.74,x:0,gx:.4,open:(t*.5)%1<.05?0:1,mouth:0}:null}); } }
    else s+=letter(c,x,pY+wave+(scare?Math.sin(t*40+i)*5:Math.sin(t*3+i)*6)-(t>H&&t<H+.4?Math.sin((t-H)/.4*3.14)*40:0),size,C.cream,{s:sc1,r:t>flip?Math.sin((t-flip)*7-i*.6)*7*Math.exp(-(t-flip)*.9):0,eyes:scare&&i===1?{r:58,at:.3,gx:-1,mouth:0}:null}); });
  if(t>take+.5&&t<H-.2){ s+=L(`M${xs[0]-70} ${pY-size}h140v${size}h-140z`,C.cream,9,'stroke-dasharray="26 22" opacity=".7"')+txt('?',xs[0],pY-size*.24,170,C.cream); }
  s+=tag('Kannada',540,336,{s:pop(t,42.4),fs:44});
  if(t>47.4) s+=T(tag('PAADU',-190,0,{fs:56,bg:'#1F5E70'})+L('M-62 0H42M14 -26L44 0L14 26',C.cream,13)+(t>flip?tag('HAADU',190,0,{fs:56,bg:C.orange,s:pop(t,flip)}):''),540,790,{s:pop(t,47.5)});
  return s; }

// 8. Flower and pig
function pig(x,y,s,t,o={}){ const w=o.walk?Math.sin(t*13)*16:0, c='#6B5A5E', d='#4C3E43', l='#8E7A7D'; // country black pig
  return T(EL(0,8,190,20,'#120d14','opacity=".25"')+L(`M-90 -60V${n1(-4-Math.max(0,w))}M-40 -50V${n1(-4-Math.max(0,-w))}M70 -50V${n1(-4-Math.max(0,w))}M118 -60V${n1(-4-Math.max(0,-w))}`,d,34)+L('M-168 -150q-46 -18 -34 -50q22 -14 26 12q-6 24 -34 14',c,11)+P('M-180 -140C-180 -240 -80 -262 20 -256C120 -252 176 -210 176 -140C176 -60 100 -36 0 -36C-110 -36 -180 -60 -180 -140Z',c)+P('M-150 -90C-90 -40 80 -40 150 -90C120 -40 60 -36 0 -36C-70 -36 -120 -46 -150 -90Z',d,'opacity=".6"')
   +T(P('M-64 -84L-88 -150L-22 -112ZM64 -84L88 -150L22 -112Z',d)+P('M-96 -20C-96 -84 -50 -108 0 -108C50 -108 96 -84 96 -20C96 44 50 70 0 70C-50 70 -96 44 -96 -20Z',l)+EL(0,22,46,33,'#D79A9B')+EL(-16,22,8,12,d)+EL(16,22,8,12,d)+eyes(0,-32,20,{gx:o.gx||0,gy:o.gy||0,open:o.open??1,brow:o.brow})+(o.sm!=null?L(`M-22 ${n1(62-o.sm*2)}Q0 ${n1(62+o.sm*12)} 22 ${n1(62-o.sm*2)}`,d,7):'')+(o.brow>0?L('M-88 -6l-22 -14M-92 12h-26M88 -6l22 -14M92 12h26','#fff',7,'opacity=".8"'):''),150,-176,{r:o.hr||0}),x,y,{s,sx:o.flip?-1:1}); }
const flower=(x,y,k,t)=>T(L('M0 0C-10 -90 14 -180 0 -300','#2F6A3F',22)+T(P('M0 0C40 -60 120 -60 150 -10C100 30 40 30 0 0Z','#3E7A4A'),2,-90)+T(P('M0 0C-40 -60 -120 -60 -150 -10C-100 30 -40 30 0 0Z','#4F8F4E'),-4,-150)+T([0,1,2,3,4].map(i=>T(P('M0 0C-66 -40 -72 -130 0 -156C72 -130 66 -40 0 0Z',i%2?'#E2412F':'#EF5B40')+L('M0 -20V-110','#A6281E',6,'opacity=".5"'),0,0,{r:i*72})).join('')+CI(0,0,34,C.gold)+eyes(0,-4,13,{gy:-.6,open:(t*.45)%1<.05?0:1}),0,-310,{r:Math.sin(t*2)*7,s:1.05}),x,y,{sx:k,sy:k});
function s8(t){ const pg=t>54.35; const fo=eo(sg(t,54.35,.45)); let s=bg('#F0B63F')+rays(540,700,'#F6C861',t*.06,.7)+once('s8h',()=>cloud(180,340,.9,'#FCE6AE')+cloud(930,430,1,'#FCE6AE')+hill(1130,26,1,'#7DAE55')+hs(890,1190,280,230)+pal(700,1200,1,8)+hill(1230,16,3,'#4F8F4E')+grass(1245,'#3E7A4A',60,3,80)+hill(1420,12,2,'#3E7A4A'));
  if(t<51.35){ const q=t-49.45, X=-160+q*760; s+=pee(X+250,1190,210,t,{walk:1,arms:1,gx:-.8,sm:-.7,mo:.6,brow:.6,r:6})+letter('H',X-60,1180-Math.abs(Math.sin(t*11))*46,190,C.orange,{r:10,sy:1+Math.sin(t*22)*.05,eyes:{r:62,at:.74,gx:.8}})+word('NOT ONLY THAT',540,600,120,C.cream,both(popIn(t,49.65,.03),bob(t,7,5),i=>({o:1-sg(t,50.95,.25)}))); }
  const f1=(1-fo); if(f1>0){ const X=-1000*fo; let q=flower(540,1270,pop(t,51.0,.55),t);
    // POO -> HOO
    const a=52.05, h=53.85, xs=spots('POO',235,540); 'POO'.split('').forEach((c,i)=>{ const f=drop(t,a,.08)(i); if(f.hide) return; if(i===0){ const off=sg(t,h-.3,.3); if(off<1) q+=pee(xs[0]-off*340,720-Math.sin(off*3)*140,235,t,Object.assign({noLegs:1,sm:off?-.8:1,mo:off?.7:0,r:-off*120,gx:.5},{sx:f.sx,sy:f.sy})); if(t>h-.05){ q+=letter('H',xs[0],720,235,C.orange,{sy:1-sq(t,h,.34),sx:1+sq(t,h,.22),eyes:{r:62,at:.74,gx:.4}}); } }
      else q+=letter(c,xs[i],720+f.dy+Math.sin(t*4+i)*8-(t>h&&t<h+.4?Math.sin((t-h)/.4*3.14)*40:0),235,'#B2452F',Object.assign({},f,{eyes:{r:60,at:.5,gx:-1+0*i,mouth:0,open:t>h-.3&&t<h+.4?1.2:1}})); });
    q+=tag(t<53.85?'Flower: the old word':'Flower in Kannada',540,372,{s:t<53.85?pop(t,51.2):pop(t,53.85),fs:48}); s+=T(q,X,0); }
  if(pg){ const q=eo(sg(t,54.4,.85)), H=57.35, mad=t>H; const X=lp(1500,540,q); const walk=t<55.2;
    // sign held on two poles behind the pig
    const turn=t>56.5&&t<H?Math.cos(sg(t,H-.45,.45)*Math.PI):1, name=t<H-.22?'PANJI':'HANDI', fl=Math.abs(turn);
    const W=(name==='PANJI'?'PANJI':'HANDI');
    let sg1=L('M-250 90V480M250 90V480','#7a4a2a',30)+T(R(-400,-150,800,290,'#8A5230',34)+R(-400,-150,800,270,'#C98B52',34)+L('M-360 -80H360M-360 0H360M-360 70H360','#B47840',7)+(name==='PANJI'?word(W,0,75,170,[C.gold,C.cream],i=>({eyes:i===0?{r:84,at:.66,x:25,gy:.7}:null})):word(W,0,75,170,[C.orange,C.cream],i=>({sy:1-sq(t,H,.3),sx:1+sq(t,H,.2),eyes:i===0?{r:60,at:.74,gy:.7}:null}))),0,0,{sy:Math.max(.05,fl),sx:pop(t,55.0)||.001});
    s+=T(sg1,X,640+Math.sin(t*2)*4);
    s+=pig(X-40,1262-(mad?Math.abs(Math.sin((t-H)*9))*40*Math.exp(-(t-H)*2.6):0),1.18,t,{walk,flip:false,gx:mad?0:-.2,gy:mad?-.2:-.9,brow:mad?-1.1:null,sm:mad?-1.6:1.2,open:mad?.85:1.05,hr:mad?Math.sin(t*18)*3*Math.exp(-(t-H)*1.4):0});
    s+=tag(t<57.13?'Pig in Tulu':'Pig in Kannada',X,372,{s:t<57.13?pop(t,55.2):pop(t,57.13),fs:48}); }
  return s; }

// 9. The kitchen cupboard full of plastic covers
const cover=(x,y,s,r,c)=>T(P('M-60 -40L-50 60Q0 72 50 60L60 -40Q30 -26 0 -40Q-30 -26 -60 -40Z',c)+L('M-34 -38C-36 -96 -4 -96 -8 -38M8 -38C4 -96 36 -96 34 -38',c,11)+P('M10 -34L18 62Q40 62 50 58L60 -40Q34 -26 10 -34Z',C.ink,'opacity=".13"')+L('M-34 -10L-26 40M-10 0L-8 46','#fff',5,'opacity=".5"'),x,y,{s,r});
const CC=['#E9EEF0','#E77A8A','#7FC0C6','#F6D36B','#8CC37A','#D9C2E8','#F2A26B','#ffffff'];
function s9(t){ const op=59.15, d=io(sg(t,op,.42)); let s=bg('#7FB7A6')+once('s9w',()=>{ let q=''; for(let y=0;y<1200;y+=120) for(let x=(y/120%2)*60-60;x<1100;x+=120) q+=R(x+4,y+4,112,112,'#8BC2B1',10); return q+R(-10,1200,1100,30,'#5B4636')+R(-10,1230,1100,760,'#C9744A')+L('M-10 1380H1100M-10 1560H1100M200 1230V1380M620 1230V1380M400 1380V1560M860 1380V1560','#A8593A',7)+R(30,430,130,14,'#7a4a2a')+T(P('M-44 0C-60 -70 60 -70 44 0Z','#B9C2C6')+R(-50,-6,100,60,'#A3ADB2',12),95,376)+R(930,430,130,14,'#7a4a2a')+R(955,340,36,90,'#C9573A',8)+R(1003,360,36,70,'#EDAE34',8); });
  const x0=230,y0=330,w=620,h=800; s+=R(x0-34,y0-34,w+68,h+68,'#6A3F28',18)+R(x0,y0,w,h,'#3b2418',8);
  // stuffed covers
  s+=once('s9c',()=>{ const r=rng(77); let q=''; for(let row=0;row<8;row++) for(let i=0;i<8;i++){ const x=270+i*78+(row%2)*24-12+r()*16,y=440+row*92+r()*16; q+=cover(x,y,1.02+r()*.15,(r()-.5)*50,CC[Math.floor(r()*8)]); } return K.clip(`M${x0} ${y0}H${x0+w}V${y0+h}H${x0}Z`,q)+R(x0,y0+h*.5-10+190,w,18,'#6A3F28'); });
  if(t>op) s+=pee(540,870,270*lp(.8,1,pop(t,60.0)),t,{glow:1+.12*Math.sin(t*5),arms:t>60?1.2:.2,sm:1,mo:t>60&&t<61?.6:0,gx:Math.sin(t*2)*.4,gy:t<60?0:.5,open:t<op+.45?0:1,r:Math.sin(t*4)*4});
  // front covers tuck P in
  s+=[[300,980,-20,3],[410,1030,14,1],[540,1050,-6,2],[670,1030,18,4],[790,985,-12,6],[330,860,30,5],[760,860,-30,0]].map(([x,y,r,c])=>cover(x,y,1.25,r+Math.sin(t*3+x)*2,CC[c])).join('');
  // doors
  for(const sd of [-1,1]){ const k=lp(1,-.38,d); const hx=sd<0?x0:x0+w, dw=w/2*Math.abs(k), px=k>0?(sd<0?hx:hx-dw):(sd<0?hx-dw:hx); s+=R(px,y0,Math.max(4,dw),h,k>0?'#9A6038':'#7d4a2a',8)+(dw>60?R(px+dw*.14,y0+50,dw*.72,h*.4,k>0?'#B4774A':'#935a36',10)+R(px+dw*.14,y0+90+h*.4,dw*.72,h*.42,k>0?'#B4774A':'#935a36',10):'')+(k>.3?CI(sd<0?hx+dw-26:hx-dw+26,y0+h*.5,15,C.gold):''); }
  // falling covers
  const r=rng(9); for(let i=0;i<13;i++){ const a=(i<7?op+.2+r()*.5:62.7+r()*.5), q=t-a, x=300+r()*480, v=(r()-.5)*420, y1=500+r()*400; if(q<0||q>2.4){r();continue;} s+=cover(x+v*q,y1-260*q+620*q*q,1.15,q*120*(r()-.5)*2,CC[i%8]); }
  s+=person(tulu({e:{sm:1,mo:t>op?.55:.1,gx:.6,gy:-.8,bi:12,bo:12},aL:[-116,-150],aR:t<op+.5?[150,-390]:[128,-330+Math.sin(t*7)*20]}),190,1590,1.02,t);
  const aj=eo(sg(t,61.35,.45)); if(aj>0){ const nod=Math.sin((t-61.6)*8)*14*(t>61.6?1:0); s+=person(ajji({e:{sm:1,mo:0,open:t>61.9?.05:.9,happy:1,bi:8,bo:6},hy:Math.max(-4,nod),aL:[-70,-190],aR:[70,-180],bL:-60,bR:60,hr:-3}),lp(1300,840,aj),1610,1.22,t); if(t>61.8) s+=tag('Ajji',840,lp(1000,930,aj)-50,{s:pop(t,61.75),fs:44,bg:'#8E3B52'}); }
  return s; }

// 10. PAADDANA: the thing that is sung
function s10(t){ const b=67.75; let s=bg('#3F8757')+rays(540,620,'#4C9A66',t*.08,.7)+dots('#fff',.05)+once('s10h',()=>hill(1220,20,1,'#2F6A3F')+pal(90,1260,1.25,5)+pal(990,1260,1.25,8)+grass(1260,'#24543a',50,5,70));
  const big=eo(sg(t,68.6,1.4)); 
  if(t<b-.4){ const xs=spots('PAADU',182,540); const lv=1-sg(t,b-.6,.2); 'PAADU'.split('').forEach((c,i)=>{ const k=pop(t,65.3+i*.05); if(k<=0) return; if(i===0) s+=pee(xs[0],660,182,t,{s:k*lv,noLegs:1,gx:.6,sm:1,r:Math.sin(t*5)*4}); else s+=letter(c,xs[i],660+Math.sin(t*4+i)*7,182,C.cream,{s:k*lv,r:t>66.9?Math.sin(t*30+i)*6:0}); }); s+=tag('the old word',540,372,{s:pop(t,64.6)*lv,fs:50});
    if(t>66.2&&lv>0) s+=tag('Tulu made its own',540,372,{s:pop(t,66.3)*lv,fs:50,bg:'#B2452F'}); }
  else { const sz=fit('PAADDANA',210,890); s+=word('PAADDANA',540,650,sz,[C.gold,C.cream],both(drop(t,b,.05),i=>({dy:t>b+.6?-Math.abs(Math.sin((t-b)*4.6-i*.5))*22:0,col:i===0?C.gold:C.cream,eyes:i===0?{r:98,at:.66,x:25,gy:.7,mouth:0,open:(t*.6)%1<.05?0:1}:null})));
    s+=tag('Tulu',540,372,{s:pop(t,b),fs:54,bg:'#B2452F'}); if(t>69.5) s+=T(word('= THE THING THAT IS SUNG',0,30,56,'#FFE09A',i=>({dy:Math.sin(t*6+i*.4)*5}),{dep:5}),540,760,{s:pop(t,68.75+.8)}); }
  s+=person(tulu({e:{sm:1,mo:t>b?.6*Math.abs(Math.sin(t*5)):.1,gx:.3,gy:-.9,bi:10,bo:10},aL:[-112,-150],aR:[140,-300]}),330,1610,1.22,t);
  s+=bird(lp(560,690,big),lp(1190,1050,big),lp(.7,1.45,big),t,{sing:t>b})+(t>b?notes(t,850,1000,b,5,{h:190,dx:40}):'');
  return s; }

// 11. The twist: a radio and a clock
function s11(t){ const tw=70.95, sp=t<72?eo(sg(t,tw,.9)):1; let s='';
  const c1=sg(t,71.75,.5); s=bg('#E8743B')+rays(540,960,'#C9502A',t*.35+sp*4,.8,10);
  if(t<72.1){ const o=1-sg(t,71.85,.25); let sw=''; for(let i=0;i<4;i++) sw+=`<circle cx="540" cy="780" r="${240+i*130}" fill="none" stroke="${i%2?C.cream:C.gold}" stroke-width="26" stroke-dasharray="${380+i*180} ${220+i*60}" transform="rotate(${n1(t*(i%2?160:-130)+i*40)} 540 780)" opacity=".55"/>`; s+=T(sw+word('THE',540,640,120,C.cream,popIn(t,70.9))+word('TWIST',540,880,270,C.gold,both(popIn(t,71.1,.05),i=>({r:Math.sin((t-71.1)*9+i)*16*Math.exp(-(t-71.1)*1.5),eyes:i===2?{r:52,at:.8,mouth:0}:null}))),0,0,{o}); return s; }
  s+=once('s11t',()=>R(-10,1210,1100,800,'#7a4a2a')+R(-10,1210,1100,24,'#A56B3E')+L('M0 1330H1080M0 1480H1080M0 1640H1080','#653a20',6));
  const beat=1+.03*Math.sin(t*14)*(t<75.6?1:0), k=pop(t,72.05,.4);
  s+=T(T(EL(0,8,330,22,'#120d14','opacity=".3"')+L('M190 -330L330 -560','#C9CED0',12)+CI(330,-560,14,'#C9CED0')+R(-320,-340,640,340,'#8f2f22',40)+R(-320,-350,640,330,'#C9443A',40)+CI(-150,-185,118,'#5a1d18')+CI(-150,-185,100*beat,'#3b1512')+CI(-150,-185,60*beat,'#5a2a22')+CI(-150,-185,24,'#8d5a44')+R(10,-310,270,92,C.cream,12)+L('M30 -240H260M50 -240V-262M90 -240V-256M130 -240V-262M170 -240V-256M210 -240V-262','#8a7a60',6)+R(lp(40,240,(Math.sin(t)+1)/2),-300,8,72,'#E0322B')+CI(70,-130,42,C.gold)+CI(200,-130,42,C.gold)+L('M70 -130V-162M200 -130L222 -152',C.ink,9),0,0,{sy:beat,sx:2-beat}),390,1230,{s:k});
  if(t>73.2) s+=word('SONG',440,650,210,[C.cream,C.gold],both(popIn(t,73.45),bob(t,t<75.6?16:3,9)),{max:640});
  if(t<75.6) s+=notes(t,330,900,72.3,6,{h:300});
  // clock
  const q=pop(t,73.95,.4), n=t<74.85?3:4, a=t<74.85?eo(sg(t,74.05,.45))*3/12*360:lp(90,120,eo(sg(t,74.9,.3))); if(q>0) s+=T(CI(0,8,142,'#120d14','opacity=".3"')+L('M-86 -118L-120 -160M86 -118L120 -160','#7d5a1a',26)+CI(-104,-138,44,C.gold)+CI(104,-138,44,C.gold)+CI(0,0,142,'#8a5a12')+CI(0,0,124,C.cream)+[...Array(12)].map((_,i)=>T(R(-4,-114,8,i%3?14:24,C.ink),0,0,{r:i*30})).join('')+P(`M0 0L0 -96A96 96 0 0 1 ${n1(96*Math.sin(a*Math.PI/180))} ${n1(-96*Math.cos(a*Math.PI/180))}Z`,'#E8743B','opacity=".55"')+T(L('M0 14V-92',C.red,11),0,0,{r:a})+CI(0,0,13,C.ink),850,1070,{s:q*(1+.05*Math.sin(t*20)*(t<75.3?1:0)),r:t<75.3?Math.sin(t*26)*2.4:0})+T(word(n+' MIN',0,0,120,C.cream,i=>({sy:1-sq(t,n===3?74.1:74.88,.25)}),{dep:7,max:360}),800,870,{s:q});
  if(t>75.35) s+=R(-10,-10,1100,1940,'#0f1a2e',0,`opacity="${n1(sg(t,75.35,.5)*.75)}"`);
  return s; }

// 12. The book of light over the paddy fields
const fields=(d='')=>once('fields'+d,()=>{ let s=hill(1010,18,1,'#17344A')+[60,170,860,960,1040].map((x,i)=>pal(x,1040,.75+i%3*.12,3+i,{col:'#143328',hi:'#4a7a78',trunk:'#1b2a2e'})).join('')+hs(300,1052,170,130,{wall:'#C9B88F',roof:'#7A3A32'}); const c=['#1E5047','#255C4D','#2B6852','#327558','#3A8060']; for(let i=0;i<5;i++){ const y=1050+i*i*32+i*40, y2=1050+(i+1)*(i+1)*32+(i+1)*40; s+=P(`M-10 ${y}Q540 ${y-14} 1090 ${y}V1940H-10Z`,c[i])+L(`M-10 ${y}Q540 ${y-14} 1090 ${y}`,'#6B4A35',8+i*4)+L(`M-10 ${y+7+i*2}Q540 ${y-7+i*2} 1090 ${y+7+i*2}`,'#8FD3C1',2+i,'opacity=".35"')+grass(y2-8,mix(c[i],'#9CCB6B',.35),56,30+i,22+i*12); } return s; });
const stars=()=>once('stars',()=>{ const r=rng(33); let s=''; for(let i=0;i<110;i++) s+=CI(r()*1080,r()*1000,1.2+r()*3,'#fff1c9',`opacity="${n1(.3+r()*.7)}"`); return s; });
function book(t,k,o={}){ const w=430*k,h=300, fl=Math.sin(t*1.4)*6; let s=`<circle r="780" fill="url(#gw)" opacity="${n1(.5+.5*k)}"/>`+P(`M0 ${h*.62}C${-w*.4} ${h*.36} ${-w*.8} ${h*.42} ${-w-16} ${h*.6}V${-h*.86}C${-w*.8} ${-h*1.02} ${-w*.4} ${-h*1.06} 0 ${-h*.8}C${w*.4} ${-h*1.06} ${w*.8} ${-h*1.02} ${w+16} ${-h*.86}V${h*.6}C${w*.8} ${h*.42} ${w*.4} ${h*.36} 0 ${h*.62}Z`,'#B4702A');
  for(let i=3;i>=0;i--) s+=P(`M0 ${h*.52-i*3}C${-w*.4} ${h*.24-i*4} ${-w*.8} ${h*.3-i*4} ${-w+i*4} ${h*.46-i*6+fl*.2}V${-h*.92-i*3}C${-w*.8} ${-h*1.08} ${-w*.4} ${-h*1.12} 0 ${-h*.84}C${w*.4} ${-h*1.12} ${w*.8} ${-h*1.08} ${w-i*4} ${-h*.92-i*3}V${h*.46-i*6-fl*.2}C${w*.8} ${h*.3-i*4} ${w*.4} ${h*.24-i*4} 0 ${h*.52-i*3}Z`,i?'#E9C77E':'#FFF1C7');
  return s+L(`M0 ${-h*.84}V${h*.52}`,'#D9A94E',8)+P(`M0 ${-h*.84}C-40 ${-h*.95} -60 ${-h} -90 ${-h*1.02}V${h*.3}C-60 ${h*.32} -30 ${h*.4} 0 ${h*.52}Z`,'#D9A94E','opacity=".3"')+(o.in||''); }
const garland=(x,y,s,k)=>{ let q=''; const n=15; for(let i=0;i<n*k;i++){ const u=i/(n-1)*Math.PI, X=-Math.cos(u)*92, Y=Math.sin(u)*128; q+=CI(X,Y,17,i%2?'#F08A24':'#FBC53C')+CI(X,Y,7,'#C9571A'); } return T(q+(k>=1?CI(0,146,22,'#E2412F')+L('M0 160v34','#E2412F',9):''),x,y,{s}); };
function s12(t){ const op=io(sg(t,76.2,1.5)); let s=bg('#16243F')+once('sky12',()=>R(-10,560,1100,560,'#23425C',0,'opacity=".6"')+R(-10,800,1100,320,'#3C6A74',0,'opacity=".5"'))+stars()+T(CI(0,0,62,'#F6E7C8')+CI(22,-14,54,'#182844'),900,330)+T(fields(),0,40-40*sg(t,75.8,6));
  // ribbon rising from the fields opens into the book
  const y=lp(980,680,op); s+=ribbon([[-40,1240],[200,1150],[420,1200],[600,1080],[540,y+150]],C.gold,20,t,{k:sg(t,75.8,1.1),wv:16});
  let inn=''; const a=t>78.7?garland(-312,-170,.8,sg(t,78.75,.6)):'', b=t>79.7?T(lamp(0,0,.8,t,{g:.7}),-112,-40,{s:pop(t,79.75)}):'', c=t>80.8?T(T(house(190,150),0,0)+T(palm(200,{seed:3,lean:16}),-104,4)+T(palm(170,{seed:8,lean:-14}),100,4),215,70,{s:pop(t,80.95)*1.35}):'';
  inn=a+b+c; if(t>78.8) inn+=T(tag('heroes',-312,66,{fs:38,bg:'#8A5230'}),0,0,{o:sg(t,79,.3)}); if(t>79.8) inn+=T(tag('daivas',-112,66,{fs:38,bg:'#8A5230'}),0,0,{o:sg(t,79.9,.3)}); if(t>81) inn+=tag('ooru',215,122,{fs:38,bg:'#8A5230',s:pop(t,81.1)});
  const up=sg(t,82.6,.9); if(op>0) s+=T(book(t,Math.max(.05,op),{in:inn}),540,y+Math.sin(t*1.5)*8-0,{s:.55+.45*op});
  if(t>77.1&&t<78.75) s+=T(word('OUR',-215,-90,100,'#2F7E94',popIn(t,77.15),{dep:5})+word('HISTORY',-215,40,100,'#A6452E',popIn(t,77.55,.03),{dep:5,max:340})+word('BOOK',215,-10,120,'#A6452E',popIn(t,77.95),{dep:5,max:340}),540,y-20,{o:1-sg(t,78.5,.25)});
  if(t>82) s+=notes(t,540,520,82,8,{h:300,dx:0})+T(bird(0,0,.8,t,{sing:1}),lp(-100,540,eo(sg(t,82,.8))),400);
  return s; }
// 12b. sun and moon pass over a woman who is still singing. 25 hours
function s12b(t){ const T0=83.1,T1=88.2, u=sg(t,85.8,2.3), ph=.62+u*1.04; // ph: 0..1 = one day, .25 noon
  const day=cl(Math.sin(ph*2*Math.PI)*1.6+.45); const top=mix('#111D36','#5FB0C4',day), low=mix('#2A4A63','#F3C98A',day);
  let s=bg(top)+R(-10,420,1100,300,low,0,'opacity=".35"')+R(-10,700,1100,460,low,0,'opacity=".6"')+T(stars(),0,0,{o:1-day});
  const orb=(p,f)=>{ const a=p*2*Math.PI; const x=540-Math.cos(a)*560,y=960-Math.sin(a)*600; return y<1080?T(f,x,y):''; };
  s+=orb(ph,`<circle r="260" fill="url(#gw)"/>`+CI(0,0,88,'#FFD25E')+CI(-20,-20,56,'#FFE79A','opacity=".7"'))+orb(ph+.5,`<circle r="190" fill="url(#gw)" opacity=".5"/>`+CI(0,0,70,'#F6E7C8')+CI(-20,-12,13,'#DCCBA6')+CI(22,18,17,'#DCCBA6'));
  s+=T(fields(),0,60)+R(-10,900,1100,1040,mix('#0c1626','#ffe2a0',day),0,`opacity="${n1(lp(.3,.08,day))}"`);
  s+=ribbon([[545,1085],[660,1010],[760,900],[600,760],[330,790],[180,650],[380,520],[720,560],[1120,400]],C.gold,20,t,{k:.35+.65*sg(t,83.3,3.2),wv:20});
  const mo=.35+.3*Math.sin(t*9)+.15*Math.sin(t*15); s+=T(P('M-330 0C-200 -40 200 -40 330 0C200 30 -200 30 -330 0Z','#5B3A2A'),540,1500)+person({kind:'saree',hs:'bun',skin:G.LV.SK[1],top:'#C9443A',bord:C.gold,ear:1,nose:1,seed:7,e:{sm:.9,mo:mo*1.3,mw:30,gx:.5,gy:-.5,bi:7,bo:5,open:.8+.1*Math.sin(t)},aL:[-60,-200],aR:[142,-300+Math.sin(t*2)*16]},470,1500,1.02,t);
  if(t>84.8&&t<86.3) s+=word('SIRI',540,560,190,C.gold,both(popIn(t,85.6),i=>({dy:Math.sin(t*2.6+i)*8})));
  if(t>84.75&&t<86.3) s+=tag('the paaddana of',540,316,{s:pop(t,84.85),fs:46});
  if(t>86.3){ const n=Math.round(lp(1,25,io(sg(t,86.35,.95)))); s+=word(String(n),540,540,270,C.gold,i=>({sy:1-sq(t,87.3,.18),sx:1+sq(t,87.3,.12)}))+(t>87.4?word('HOURS',540,740,190,C.cream,both(drop(t,87.45,.05),i=>({dy:Math.sin(t*2.6+i)*6}))):''); }
  return s; }

// 13. Mouth to mouth in the paddy field
function s13(t){ let s=bg('#F0C98C')+R(-10,300,1100,500,'#F3B26B',0,'opacity=".5"')+T(`<circle r="420" fill="url(#gw)"/>`+CI(0,0,96,'#FFE08A'),820,430)+cloud(220+t*2,380,1,'#FBE3BB')+once('s13h',()=>hill(720,34,1,'#5E9A6A')+[70,190,940,1030].map((x,i)=>pal(x,800,.85+.1*(i%2),4+i)).join('')+hs(560,800,230,180)+hill(790,14,2,'#7DAE55'));
  s+=once('s13w',()=>{ let q=R(-10,850,1100,1100,'#6FA9A0')+L('M-10 850H1090','#6B4A35',20)+L('M0 930H300M500 960H900M100 1040H420M700 1060H1080M0 1540H400M600 1600H1000','#BFE3D2',7,'opacity=".6"'); for(let r=0;r<4;r++) q+=grass(930+r*70,'#4F8F4E',60,40+r,34+r*8); return q; });
  const cu=t>92.2; const L1=['#C9443A','#7D3C98','#2F7E94','#EDAE34'];
  if(!cu){ const k=t-88.9; // a palm leaf and stylus, crossed out: nobody wrote it
    [0,1,2,3].forEach(i=>{ const x=95+i*250, y=1330, dip=.5+.5*Math.sin(t*3.6+i*.8); const p={kind:'saree',hs:'bun',skin:G.LV.SK[i],top:L1[i],bord:i===3?C.red:C.gold,ear:1,seed:i,bend:44+dip*20,hL:[150,-66+dip*50],hR:[176,-60+dip*50],e:{sm:1,mo:.3+.3*Math.sin(t*9+i),gx:.4,gy:.3,bi:5,bo:4}}; const hy1=-60+dip*50; p.front=L(`M172 ${n1(hy1)}q-14 -50 -30 -66M176 ${n1(hy1)}q0 -56 6 -78M182 ${n1(hy1)}q16 -44 34 -58M176 ${n1(hy1)}v34`,'#7DC04F',9); s+=person(p,x,y,.84,t); });
    s+=grass(1345,'#3E7A4A',70,71,60);
    const q=pop(t,89.0), x1=sg(t,89.7,.3); s+=T(R(-250,-150,500,290,'#120d14',20,'opacity=".25" transform="translate(6 16)"')+R(-250,-150,500,290,'#FBEBCB',20)+L('M-200 -84H200M-200 -24H200M-200 36H200M-200 94H200','#D9C39A',6)+T(L('M0 0L96 -150','#8A5230',22)+P('M0 0L-8 26L20 12Z',C.ink),130,70,{r:Math.sin(t*3)*4})+(x1>0?L(`M-190 -120L${n1(lp(-190,190,x1))} ${n1(lp(-120,112,x1))}`,C.red,30)+(t>89.95?L(`M190 -120L${n1(lp(190,-190,sg(t,89.95,.2)))} ${n1(lp(-120,112,sg(t,89.95,.2)))}`,C.red,30):''):''),540,500,{s:q*(1-ei(sg(t,91.9,.3)))});
    if(t>90.3&&t<91.95) s+=tag('hundreds of years',540,790,{fs:76,s:pop(t,90.4)});
    s+=ribbon([[60,900],[190,860],[330,910],[470,860],[610,910],[750,860],[890,910],[1100,850]],C.gold,14,t,{k:sg(t,89.4,2.6),wv:12});
  } else { const x=[215,565,875], y=[1590,1590,1600]; const who=[ajji({seed:0,top:'#8E3B52'}),{kind:'saree',hs:'bun',skin:G.LV.SK[1],top:'#2F7E94',bord:C.gold,ear:1,seed:3},tulu({seed:5})], sc=[1.2,1.22,1.02], st=[92.3,93.1,94.1];
    s+=grass(1290,'#3E7A4A',60,71,60); const my=[1125,1115,1185];
    who.forEach((p,i)=>{ const on=t>st[i]; p.e={sm:1,mo:on?.35+.25*Math.sin(t*9+i):0,gx:i===2?-.6:.6*(on?1:-1),gy:on?-.3:0,bi:on?9:3,bo:on?8:3}; p.aL=[-100,-150];p.aR=i<2?[118,-215+Math.sin(t*3)*10]:[80,-220]; s+=person(p,x[i],y[i],sc[i],t+i); });
    const k=io(sg(t,92.35,2.0)); s+=ribbon([[236,1172],[390,1112],[545,1168],[592,1164],[735,1205],[872,1242]],C.gold,20,t,{k,wv:10});
    if(t>94.1) s+=ribbon([[878,1240],[985,1150],[940,960],[700,800],[380,820],[240,680],[540,600]],C.gold,20,t,{k:sg(t,94.2,.8),wv:16});
    if(t>92.9) s+=word('CARRIED',540,470,170,'#24667A',both(popIn(t,92.95),bob(t,7,3)));
    if(t>94.0) s+=word('IN THE VOICE',540,640,110,'#B2452F',both(popIn(t,94.1,.04),bob(t,6,3)),{dep:7}); }
  return s; }

// 14. Two doors
function s14(t){ const op=t>100.6?io(sg(t,100.65,.5)):0; let s=bg('#D9705A')+once('s14w',()=>R(-10,240,1100,1010,'#C9573A')+dots('#fff',.05)+P('M-10 180H1090V330H-10Z','#8d3324')+[...Array(19)].map((_,i)=>P(`M${i*60-10} 330a30 34 0 0 0 60 0Z`,i%2?'#A83F2C':'#B8503A')).join('')+R(-10,1236,1100,24,'#6A221D')+R(-10,1260,1100,700,'#9A4A32')+L('M0 1400H1080M0 1580H1080','#7F3826',7));
  const look=t<95.9?-1:t<96.45?0:t<97.4?1:0; const door=(x,w,c,at,cols,on)=>{ const k=pop(t,at), q=sq(t,at,.06); let d=R(-228,-690,456,700,'#5B3422',22)+R(-200,-662,400,672,'#24160f',10); if(op>0) d+=T(`<circle cy="-330" r="380" fill="url(#gw)"/>`,0,0,{o:op}); const kx=lp(1,.16,op); d+=T(R(0,-662,400,672,c,10)+R(40,-430,320,180,mix(c,C.ink,.2),12)+R(40,-210,320,180,mix(c,C.ink,.2),12)+CI(356,-320,17,C.gold),-200,0,{sx:kx}); return T(d,x,1240,{s:1+(on?.03:0),sy:1-q})+T(R(-240,-82,480,150,C.cream,24)+R(-240,54,480,14,'#D9B777',6)+word(w,0,40,fit(w,96,430),cols,i=>({sy:1-sq(t,at+i*.03,.25),dy:on?-Math.abs(Math.sin(t*8+i*.6))*12:0}),{dep:5}),x,470,{s:k,r:x<540?-2:2}); };
  s+=door(280,'PAADDANA','#2F7E94',95.3,['#EDAE34','#2F7E94'],look<0)+door(800,'PAARDANA','#3E7A4A',96.45,['#EDAE34','#3E7A4A'],look>0);
  if(t>97.4&&op<=0){ s+=[[150,820,-14],[540,800,0],[930,820,14]].map(([x,y,r],i)=>letter('?',x,y+Math.sin(t*5+i)*14,170,C.gold,{s:pop(t,97.45+i*.14),r})).join(''); }
  if(op>0){ [[tamil,190,.7],[malayalam,350,.72],[telugu,720,.72],[kannada,890,.68]].forEach(([f,x,sc],i)=>{ const k=eo(sg(t,100.9+i*.12,.6)); s+=person(f({walk:k<1,e:{sm:1,mo:.4,gx:i<2?.5:-.5,bi:8,bo:8},aL:[-112,-300-Math.sin(t*9+i)*30],aR:[112,-300+Math.sin(t*9+i)*30]}),lp(i<2?280:800,x,k),lp(1240,1350,k),sc*lp(.7,1.05,k),t+i); }); 
    s+=bird(lp(540,i2(t),io(sg(t,101.0,.9))),lp(1000,760,sg(t,101.0,.9))-60*Math.sin(t*4),.75,t,{fly:1})+word('SHARE',540,770,170,C.gold,both(popIn(t,100.7),bob(t,9,6))); }
  s+=person(tulu({e:{sm:t>97.4?1:.5,mo:t>97.4&&t<98.8?.35+.2*Math.sin(t*11):op?.5:.1,gx:look*1.1,gy:look?-.4:0,bi:look?10:12,bo:look?-3:10},hr:look*7,lean:look*14,aL:t>97.4&&!op?[-150,-250]:look<0?[-160,-300]:[-108,-140],aR:t>97.4&&!op?[150,-250]:look>0?[160,-300]:[108,-140]}),540,1640,1.3,t);
  return s; }
const i2=t=>540+Math.sin(t*2)*260;
// 15. Follow card
function s15(t){ const a=102.35; let s=bg(C.brick)+rays(540,900,'#C9573A',t*.1,.7)+dots('#fff',.05)+once('s15h',()=>hill(1190,20,1,'#7F2B22')+pal(70,1240,1.3,5)+pal(1010,1240,1.3,8)+hill(1330,14,3,'#6A221D'));
  [[tamil,150,1300,.74],[malayalam,320,1270,.78],[telugu,760,1270,.78],[kannada,930,1300,.7]].forEach(([f,x,y,sc],i)=>{ s+=person(f({e:{sm:1,mo:.4,bi:8,bo:8},aL:[i<2?-130:-100,i<2?-400-Math.sin(t*8+i)*30:-150],aR:[i<2?100:130,i<2?-150:-400-Math.sin(t*8+i)*30]}),x,y+(1-eo(sg(t,a+i*.07-.2,.5)))*600,sc,t+i); });
  s+=person(gran({e:{sm:1,mo:.3,bi:7,bo:7,gy:.1},aL:[-62,-200],aR:[62,-200],bL:-60,bR:60}),540,1330,1.0,t)+lamp(540,1130,.8,t,{f:1.1,g:1.1})+person(tulu({e:{sm:1,mo:.55,bi:10,bo:10},aL:[-120,-160],aR:[136,-420+Math.sin(t*10)*28]}),700,1420,.72,t)+pee(540,1720,210,t,{arms:1.2,sm:1,mo:.4,r:Math.sin(t*6)*6});
  s+=word('FOLLOW',540,470,170,C.cream,both(drop(t,a,.04),bob(t,6,4)))+T(R(-420,-84,840,168,C.gold,84)+R(-420,58,840,26,'#a8690f',13,'opacity=".0"')+txt('@oorukathe',0,40,130,'#6A221D'),540,640,{s:pop(t,102.8)});
  s+=[[230,820,.7],[850,800,.75]].map(([x,y,q],i)=>bird(x,y,q*pop(t,103+i*.15),t+i,{sing:1,flip:i===1})).join('');
  return s; }

const LVS=['#4A1512','#2C5B38','#0B1B14','#14303F','#2F6A3F','#5A1C16','#24543a','#8a5a12','#174654','#2F6A3F',null,'#24543a','#4f2c17','#143A35','#143A35','#2F6A3F','#5a2016','#4A1512'];
const S=[[0,9.22,s1],[9.22,13.75,s2],[13.75,23.7,s3],[23.7,28.3,s4],[28.3,33.62,s5],[33.62,36.75,s6a],[36.75,38.95,s6b],[38.95,41.5,s6c],[41.5,49.45,s7],[49.45,58.0,s8],[58.0,63.8,s9],[63.8,70.65,s10],[70.65,75.85,s11],[75.85,83.05,s12],[83.05,88.95,s12b],[88.95,95.15,s13],[95.15,102.25,s14],[102.25,104.7,s15]];
const TR=[0,'iris','iris','fade','iris','push','push','push','iris','push','push','iris','iris','fade','fade','fade','iris','iris'];
function captions(t){ const c=G.CAPS.find(c=>t>=c[0]&&t<c[1]); if(!c) return ''; const A=G.ADV, wd=(s,f)=>[...s].reduce((a,ch)=>a+(A[ch]||550),0)*f/1000; let fs=92; const tot=f=>c[2].reduce((a,w)=>a+wd(w[0],f),0)+(c[2].length-1)*f*.27; if(tot(fs)>860) fs=fs*860/tot(fs);
  let x=540-tot(fs)/2, s=''; for(const [w,p,at] of c[2]){ const W=wd(w,fs), k=sg(t,at-.05,.12); if(k>0) s+=T(txt(w,0,0,n1(fs),p?C.gold:C.cream,{st:C.ink,sw:18}),x+W/2,1428,{s:lp(.7,1,bk(k,2.4)),o:cl(k*2)}); x+=W+fs*.27; } return s; }
G.FRAME=t=>{ let i=S.findIndex(s=>t<s[1]); if(i<0) i=S.length-1; const [a,,fn]=S[i]; const fin=(f,i,t)=>f(t)+(LVS[i]?T(leaves(LVS[i],3+i),540,1920,{r:Math.sin(t*1.3)*.8}).replace(/^<g transform="translate\(540 1920\)/,'<g transform="translate(540 1920)').replace(/>/,'><g transform="translate(-540 -1920)">')+'</g>':''); let s=fin(fn,i,t); const D={iris:.42,push:.34,fade:.5}[TR[i]], k=TR[i]?sg(t,a,D):1;
  if(k<1){ const p=fin(S[i-1][2],i-1,t); if(TR[i]==='iris'){ const r=io(k)*1250; s=p+`<clipPath id="iris"><circle cx="540" cy="860" r="${n1(r)}"/></clipPath><g clip-path="url(#iris)">${s}</g><circle cx="540" cy="860" r="${n1(r)}" fill="none" stroke="${C.cream}" stroke-width="22"/>`; } else if(TR[i]==='push'){ const x=1080*(1-eo(k)); const C1='<clipPath id="pu"><rect width="1080" height="1920"/></clipPath>', cp=q=>`<g clip-path="url(#pu)">${q}</g>`; s=C1+T(cp(p),x-1080,0)+T(cp(s),x,0); } else s=p+T(s,0,0,{o:k}); }
  return s+R(0,0,1080,1920,'url(#vig)')+T(R(0,0,168,44,C.ink,6,'opacity=".72"')+txt('Illustration',84,31,27,C.cream),90,222)+captions(t); };
G.SCENES=S;
G.COVER=()=>{ const t=8.9; let s=bg(C.brick)+rays(540,1080,'#C9573A',.3,.9)+dots('#fff',.05)+hill(1330,20,1,'#7F2B22');
  s+=word('3 WORDS',540,480,190,C.gold,i=>({r:(i%2?3:-3)}))+word('1 MOTHER',540,700,190,C.cream,i=>({r:(i%2?-3:3)}));
  s+=person(gran({e:{sm:1,mo:.5,bi:14,bo:14,gy:.1},aL:[-72,-160],aR:[72,-160],bL:-60,bR:60}),540,1760,1.55,3)+lamp(540,1500,1.15,t,{f:1.15,g:1.2});
  s+=word('PAATTU',245,960,84,C.gold,i=>({eyes:i?null:{r:86,at:.66,x:25,gx:.6,gy:.6}}),{dep:6,max:290})+word('HAADU',835,960,84,'#8CC37A',i=>({eyes:i?null:{r:80,at:.66,gx:-.6,gy:.6}}),{dep:6,max:290})+word('PAADDANA',540,1690,120,C.cream,i=>({eyes:i?null:{r:86,at:.66,x:25,gy:-.6}}),{dep:6});
  return s+T(leaves('#4A1512',3),0,0)+R(0,0,1080,1920,'url(#vig)')+T(R(0,0,168,44,C.ink,6,'opacity=".72"')+txt('Illustration',84,31,27,C.cream),90,222); };
})(typeof window!=='undefined'?window:globalThis);
