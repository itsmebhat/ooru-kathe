// Poojary props: bow, hand lamp, sword and shield, training stone, garadi hall. Hand props are drawn at the hand, upright.
const up=f=>(g,a)=>{g.save();g.rotate(a);f(g);g.restore()};
// bow held at 0,0, opens to the right. pull = how far the string is drawn back
const bow=(g,s=1,pull=0,arrow=1)=>{g.save();g.scale(s,s);const b=pull*.12;part(g,`M${-70-b} -262C${-20-b} -240 26 -130 30 -40L34 0L30 40C26 130 ${-20-b} 240 ${-70-b} 262L${-84-b} 256C${-40-b} 220 4 130 8 40V-40C4 -130 ${-40-b} -220 ${-84-b} -256Z`,4);dots(g,20,-150,24,-70,4,3.4);dots(g,20,150,24,70,4,3.4);g.lineWidth=4.5;g.beginPath();g.moveTo(-76-b,-256);g.lineTo(pull?-pull:-76,0);g.lineTo(-76-b,256);g.stroke();
  if(arrow){const e=pull?-pull:-76;g.lineWidth=6;g.beginPath();g.moveTo(e,0);g.lineTo(96,0);g.stroke();part(g,'M90 -17L138 0L90 17L100 0Z',2);part(g,`M${e} 0l-16 -15h34l16 15l-16 15h-34Z`,2)}g.restore()};
const handLamp=(g,s=1)=>{g.save();g.translate(4,22);g.scale(s,s);part(g,'M-96 -52C-80 -2 -40 6 0 6C40 6 78 -4 118 -58C70 -44 -50 -42 -96 -52Z');part(g,'M-30 4H30L44 26H-44Z',3);dots(g,-52,-22,52,-22,8,4);g.restore()};
const sword=g=>{part(g,'M-9 26V-20H9V26ZM-34 -20H34V-34H-34Z',2);part(g,'M-13 -34C-20 -150 -6 -250 40 -322C36 -220 26 -120 13 -34Z',3);line(g,'M0 -60C0 -150 8 -220 28 -286',3)};
const shield=g=>{g.beginPath();g.arc(0,0,92,0,TAU);cut(g,()=>{g.lineWidth=6;g.stroke()});g.fill();cut(g,()=>{g.lineWidth=4;g.beginPath();g.arc(0,0,70,0,TAU);g.stroke();for(let i=0;i<10;i++){const a=i*TAU/10;g.beginPath();g.arc(C(a)*50,S(a)*50,6,0,TAU);g.fill()}g.beginPath();g.arc(0,0,20,0,TAU);g.lineWidth=5;g.stroke()})};
const stone=(g,s=1)=>{g.save();g.scale(s,s);part(g,'M-120 20C-140 -50 -80 -104 0 -106C84 -104 136 -46 118 22C100 74 -96 76 -120 20Z');line(g,'M-70 -40Q-30 -72 20 -70M-86 10l26 18M50 24l30 -16',4);g.restore()};
// inside of a tiled hall: roof beams, posts, hanging lamps
const hall=(g)=>{part(g,'M-200 -40H1280V520L540 300L-200 520Z',0);let d='';for(let i=0;i<15;i++){const X=-60+i*86;d+=`M${X} 0L${lp(X,540,.12)} ${470-Math.abs(540-X)*-.02}`}line(g,d,3);line(g,'M-200 470L540 250L1280 470M-200 420L540 200L1280 420',5);for(const X of[40,1040]){part(g,`M${X-34} 420H${X+34}V1560H${X-34}Z`);part(g,`M${X-56} 420H${X+56}L${X+36} 480H${X-36}Z`,3);dots(g,X,540,X,1480,14,5)}};
const targetS=(g,x,y,r)=>{g.beginPath();g.arc(x,y,r,0,TAU);g.fill();cut(g,()=>{g.lineWidth=r*.13;for(const q of[.76,.44]){g.beginPath();g.arc(x,y,r*q,0,TAU);g.stroke()}});part(g,`M${x-r*.6} ${y+r*.7}L${x-r*.9} ${y+r*2.6}H${x-r*.7}L${x-r*.3} ${y+r*.9}ZM${x+r*.6} ${y+r*.7}L${x+r*.9} ${y+r*2.6}H${x+r*.7}L${x+r*.3} ${y+r*.9}Z`,2)};
// near-hand position on screen for an upright standing puppet with straight legs
const handAt=(x,y,s,a,e,flip)=>{const A=rd(a),B=rd(a+e);return[x+(flip?-1:1)*s*(-2+S(A)*122+S(B)*112),y+s*(-391-222+C(A)*122+C(B)*112)]};
// warm dawn light for training scenes
MOOD.train=['#FFF0C0','#FFC064','#F2812A','#A63C16','#3A1008'];
