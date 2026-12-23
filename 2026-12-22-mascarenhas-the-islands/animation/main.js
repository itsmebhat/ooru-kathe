// Page assembly: scenes, camera flights between cards, label, captions. show(t) is a pure function of time.
const mk=()=>{ const c=document.createElement('canvas'); c.width=1080; c.height=1920; return c.getContext('2d'); }, BA=mk(), BB=mk(), MAIN=x;
const TR={ cut:.01, fly:.62, flip:.5, slide:.45 };
function drawScene(i,t){ SCENES[i][2](t,t-SCENES[i][0]); finish(); }
function into(b,i,t){ const o=x; x=b; x.setTransform(1,0,0,1,0,0); x.globalAlpha=1; drawScene(i,t); x=o; }
function cardImg(c,X,Y,s,r){ x.save(); x.translate(X,Y); x.rotate(r*D); const [a,b]=Array.isArray(s)?s:[s,s]; x.scale(a,b); x.shadowColor='rgba(20,14,40,.55)'; x.shadowBlur=50; x.shadowOffsetY=20; x.drawImage(c.canvas,-540,-960); x.restore(); }
function airmail(){ x.fillStyle='#fbf0d5'; x.fillRect(0,0,1080,1920); for(let i=-4;i<40;i++){ x.fillStyle=i%2?'#d9432f':'#2f6fa8'; x.fill(pl(0,i*110,0,i*110+46,1080,i*110-440+46,1080,i*110-440)); } }
// the camera flies into the next card, or the card is turned over
function FRAME(t){ x.setTransform(1,0,0,1,0,0); x.globalAlpha=1; let i=SCENES.length-1; while(i&&SCENES[i][0]>t) i--; const [t0,tr,,o={}]=SCENES[i], d=TR[tr], k=sg(t,t0,d); if(k>=1||!i||tr==='cut') return drawScene(i,t);
 into(BB,i,t); into(BA,i-1,t0-.01); const u=io(k), [fx,fy]=o.from||[540,900];
 if(tr==='fly'){ const z=1+u*2.2; x.save(); x.translate(540,960); x.scale(z,z); x.translate(-lp(540,fx,u),-lp(960,fy,u)); x.drawImage(BA.canvas,0,0); x.restore(); const s=lp(.1,1,u); cardImg(BB,lp(fx,540,u),lp(fy,960,u),s,(1-u)*-14); }
 else if(tr==='flip'){ airmail(); if(k<.5) cardImg(BA,540,960,[Math.cos(k*PI),1-.06*S(k*PI)],0); else cardImg(BB,540,960,[Math.cos((1-k)*PI),1-.06*S(k*PI)],0); }
 else { x.drawImage(BA.canvas,0,0); cardImg(BB,lp(1720,540,u),960,1,(1-u)*9); } }
function cap(t){ const c=window.CAPS.find(c=>t>=c[0]&&t<c[1]); if(!c) return; let fs=98; x.textAlign='left'; x.textBaseline='alphabetic'; x.lineJoin='round'; const m=()=>{ x.font=fs+'px Baloo'; return c[2].reduce((a,q)=>a+x.measureText(q[0]).width,0)+(c[2].length-1)*fs*.27; }; let T=m(); if(T>860){ fs*=860/T; T=m(); } let X=540-T/2; const Y=1425; for(const [s,p,a] of c[2]){ const w=x.measureText(s).width; if(t>=a-.05){ const k=.72+.28*bk(sg(t,a-.05,.18)); at(X+w/2,Y,k,0,()=>{ x.lineWidth=fs*.28; x.strokeStyle=INK; x.strokeText(s,-w/2,0); x.fillStyle=p?TUR:CREAM; x.fillText(s,-w/2,0); }); } X+=w+fs*.27; } }
function label(){ x.font='29px Baloo'; x.textAlign='left'; x.textBaseline='alphabetic'; x.fillStyle='rgba(26,27,54,.85)'; x.fill(rr(90,222,172,46,8)); x.fillStyle=CREAM; x.fillText('Illustration',107,255); }
window.show=(t,o={})=>{ x=MAIN; x.setTransform(1,0,0,1,0,0); x.globalAlpha=1; if(o.cover){ COVER(); finish(); } else FRAME(t); x.setTransform(1,0,0,1,0,0); x.globalAlpha=1; label(); if(!o.nocap&&!o.cover) cap(t); return 1; };
window.grab=(q=.93)=>cv.toDataURL('image/jpeg',q); document.body.appendChild(cv);
Promise.all(['Baloo','Bowlby','Kalam'].map(f=>document.fonts.load('80px '+f))).then(()=>window.ready=1);
