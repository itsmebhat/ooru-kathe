// node render.js sheet out.jpg t1 t2 ...   |   node render.js still out.jpg t   |   node render.js video out.mp4 [from] [to]  (silent, 30 fps)
const {chromium}=require('playwright'),{spawn,execFileSync}=require('child_process'),fs=require('fs'),os=require('os'),path=require('path');
(async()=>{ const [mode,out,...a]=process.argv.slice(2); const b=await chromium.launch(); const open=async()=>{ const p=await b.newPage({viewport:{width:1080,height:1920}}); p.on('pageerror',e=>console.log('ERR',e.message)); await p.goto('file://'+__dirname+'/index.html'); await p.evaluate(()=>document.fonts.ready); return p; };
 const dir=fs.mkdtempSync(path.join(os.tmpdir(),'fr')); const shot=async(p,t,f)=>{ const e=await p.evaluate(t=>{try{show(t)}catch(e){return e.stack}},t); if(e) console.log(t,e); await p.screenshot({path:f,type:'jpeg',quality:mode==='video'?93:90}); };
 if(mode==='video'){ const f0=Math.round((+a[0]||0)*30), f1=Math.round((+a[1]||104.6)*30), N=4; let next=f0; const T0=Date.now();
  const w=async()=>{ const p=await open(); for(let i;(i=next++)<f1;) await shot(p,i/30,`${dir}/${String(i-f0).padStart(5,'0')}.jpg`); }; await Promise.all(Array.from({length:N},w));
  execFileSync('ffmpeg',['-v','error','-y','-framerate','30','-i',dir+'/%05d.jpg','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-r','30',out]); console.log(f1-f0,'frames',(Date.now()-T0)/1000,'s'); }
 else if(mode==='still') await shot(await open(),+a[0],out);
 else { const ps=await Promise.all([open(),open(),open(),open()]); let j=0; await Promise.all(ps.map(async p=>{ for(let i;(i=j++)<a.length;) await shot(p,+a[i],`${dir}/${String(i).padStart(3,'0')}.jpg`); })); const c=Math.min(5,a.length); execFileSync('ffmpeg',['-v','error','-y','-framerate','1','-i',dir+'/%03d.jpg','-vf',`scale=${a.length>5?384:a.length>3?400:640}:-1,tile=${c}x${Math.ceil(a.length/c)}:padding=6`,'-frames:v','1',out]); }
 fs.rmSync(dir,{recursive:true}); await b.close(); })();
