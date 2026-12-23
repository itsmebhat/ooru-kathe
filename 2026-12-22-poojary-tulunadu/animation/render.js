// node render.js sheet out.jpg t1 t2 ... | still out.jpg t (t<0 = cover) | video out.mp4 from to   (silent, 30 fps; if out is a folder: jpg frames only)
const {chromium}=require('playwright'),{spawn,execFileSync}=require('child_process'),fs=require('fs'),os=require('os'),path=require('path');
(async()=>{const[mode,out,...a]=process.argv.slice(2),toDir=mode==='video'&&fs.existsSync(out)&&fs.statSync(out).isDirectory(),N=mode==='still'?1:4,dir=toDir?out:fs.mkdtempSync(path.join(os.tmpdir(),'fr')),T0=Date.now();
 const open=async()=>{const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+__dirname+'/index.html');await p.evaluate(()=>Promise.all([document.fonts.load('40px Baloo'),document.fonts.load('40px Alfa')]));return p};
 const ts=mode==='video'?Array.from({length:Math.round((a[1]-a[0])*30)},(_,i)=>+a[0]+i/30):a.map(Number);let j=0;
 await Promise.all(Array.from({length:Math.min(N,ts.length)},async()=>{const p=await open();for(let i;(i=j++)<ts.length;){const s=await p.evaluate(([t,q])=>shot(t,q),[ts[i],.93]);if(s.startsWith('ERR')){console.log(s.slice(0,300));continue}fs.writeFileSync(`${dir}/${String(i).padStart(5,'0')}.jpg`,Buffer.from(s,'base64'))}await p.context().browser().close()}));
 if(toDir)return console.log(ts.length,'frames',(Date.now()-T0)/1000,'s');
 if(mode==='still')fs.copyFileSync(dir+'/00000.jpg',out);
 else if(mode==='video')execFileSync('ffmpeg',['-v','error','-y','-framerate','30','-i',dir+'/%05d.jpg','-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p',out]);
 else{const c=Math.min(+process.env.COL||6,ts.length);execFileSync('ffmpeg',['-v','error','-y','-framerate','1','-i',dir+'/%05d.jpg','-vf',`scale=${ts.length>6?330:ts.length>3?420:640}:-1,tile=${c}x${Math.ceil(ts.length/c)}:padding=6`,'-frames:v','1',out])}
 console.log(ts.length,'frames',(Date.now()-T0)/1000,'s');fs.rmSync(dir,{recursive:true})})();
