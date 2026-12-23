// ENGINE + 3 STILLS. The voice is not final yet, so only the still scenes exist. Add the full scene list here when it is.
const BL=(M,blur,a,fn,o={})=>layer(M,{blur,a,...o},fn);
const DRAW={aF:92,eF:-2,aN:-74,eN:166,head:-3,tN:-16,kN:0,tF:20,kF:8}; // drawing a bow
// 1 opener: lamp in his hand, bow in his shadow
function s1(M,t,k=1.4,p=.95){cloth(M,'lamp',560,900,1.08,t);
  BL(M,7,.62,g=>fig(g,540,1650,k,{...DRAW,lean:0},{pF:up(g=>bow(g,1.12,258))}));
  BL(M,0,1,g=>{ground(g,1610,5,.004);dots(g,-10,1640,1090,1640,30,5)});
  const a=74,e=44,h=handAt(270,1620,p,a,e);flame(M,h[0]+4,h[1]-32,.92,t,1.05);
  BL(M,0,1,g=>fig(g,270,1620,p,{aN:a,eN:e,aF:62,eF:44,head:-6,tN:2,tF:-3},{pN:up(g=>handLamp(g,.8)),hF:'fist'}),{rim:[6,-4]});motes(M,t,560,900,900,900,26,1);}
// 2 the same hall is a gym
function s2(M,t){cloth(M,'train',540,900,1.16,t);BL(M,0,1,hall);
  BL(M,5,.55,g=>{targetS(g,870,850,92);fig(g,330,1210,.62,{...DRAW,lean:0},{pF:up(g=>bow(g,1,250))})});
  BL(M,0,1,g=>{ground(g,1585,5,.004,1);
    fig(g,250,1620,1.02,{aN:128,eN:-20,aF:78,eF:26,tN:-24,kN:4,tF:34,kF:30,lean:6},{pN:up(sword),pF:up(shield),hN:'fist',hF:'fist'});
    fig(g,810,1620,.98,{aN:164,eN:26,aF:196,eF:-26,tN:-15,kN:10,tF:18,kF:14,head:-8},{hN:'fist',hF:'fist'});g.save();g.translate(820,812);stone(g,1.1);g.restore()});
  dust(M,1,.3,250,1610,3);motes(M,t,540,1000,1000,900,30,4,.8);}
// 3 lamp in one hand, bow in the other: both real
function s3(M,t){cloth(M,'lamp',330,760,1.12,t);const g0=M.createRadialGradient(900,760,40,900,760,900);g0.addColorStop(0,'rgba(255,140,50,.75)');g0.addColorStop(1,'rgba(255,120,40,0)');M.fillStyle=g0;M.fillRect(0,0,W,H);
  const x=560,y=1650,s=1.36,a=100,e=26,h=handAt(x,y,s,a,e,1);
  M.save();M.globalCompositeOperation='lighter';M.translate(x,820);for(let i=0;i<24;i++){M.rotate(TAU/24);M.fillStyle='rgba(255,206,120,.055)';M.beginPath();M.moveTo(0,0);M.lineTo(-90,-1500);M.lineTo(90,-1500);M.fill()}M.restore();
  BL(M,0,1,g=>{ground(g,1630,5,.004,2);dots(g,-10,1652,1090,1652,30,5)});flame(M,h[0]-4,h[1]-44,1.3,t,1.1);
  BL(M,0,1,g=>fig(g,x,y,s,{aN:a,eN:e,aF:-92,eF:-6,head:-4,tN:-9,tF:11},{flip:1,pN:up(g=>handLamp(g,.86)),pF:up(g=>{g.scale(-1,1);bow(g,1.12,0,0)}),hF:'fist'}),{rim:[-7,-4]});motes(M,t,540,900,1000,1000,34,6,.8);}
const SC=[[0,s1],[4,s2],[8,s3]];const X1=mk(W,H);
function FRAME(M,t){let i=SC.length-1;while(i&&t<SC[i][0])i--;const k=i?sg(t,SC[i][0],.3):1;M.setTransform(1,0,0,1,0,0);M.globalAlpha=1;
  if(k<1){SC[i-1][1](M,t);SC[i][1](X1,t);M.globalAlpha=io(k);M.drawImage(X1.canvas,0,0);M.globalAlpha=1}else SC[i][1](M,t);finish(M,t,i===1?.6:1);TEXT(M,t);captions(M,t)}
function label(M){M.save();M.font='27px Baloo';M.fillStyle='rgba(22,7,5,.82)';M.beginPath();M.roundRect(90,222,164,46,8);M.fill();M.fillStyle=CREAM;M.fillText('Illustration',104,254);M.restore()}
function TEXT(M,t){const T=(...a)=>title(M,a[0],a[1],a[2],a[3],t,a[4],a[5],a[6]);
  T('ONLY A PRIEST?',540,440,130,-1,3);T('GARADI',540,415,160,4,7);T('= GYM',540,590,185,4.2,7,{c:GOLD});T('LAMP',300,430,140,8,11,{c:GOLD,max:400});T('+ BOW',780,430,140,8.3,11,{max:420});label(M)}
function COVER(M){s1(M,2,1.26,.86);finish(M,2);title(M,'ONLY A',540,400,140,9,8,12);title(M,'PRIEST?',540,580,190,9,8,12,{c:GOLD});label(M)}
