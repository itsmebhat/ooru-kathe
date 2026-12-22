// Writes index.html from the scene list, layer boxes and sound cues.
const fs=require('fs'), vm=require('vm'); const doc={getElementById:()=>({style:{}})}; const G={console,document:doc,Math}; G.window=G; G.globalThis=G; vm.createContext(G); for (const x of ['kit','layers','layers2','timing','reel','scenes']) vm.runInContext(fs.readFileSync(__dirname+'/'+x+'.js','utf8'),G);
const S=G.SCENES, LY=G.LAYERS, D=G.TIMING.duration; const n=x=>+x.toFixed(4);
const item = it => { const [k,a,b]=it.split(':'); if (k!='img') return `<div id="${a}" class="live${k=='live'?' l':''}"></div>`; const [x,y,w,h]=LY[a]; const org = a=='boat'||a=='ship' ? `${-x}px ${-y}px` : `${540-x}px ${1000-y}px`; return `<img id="${b}" alt="" src="assets/sprites/${a}.png" style="left:${x}px;top:${y}px;width:${w}px;height:${h}px;transform-origin:${org}">`; };
const scenes = S.map((s,i)=>`  <div id="s-${s.id}" class="scene clip" data-start="${n(s.start)}" data-duration="${n(s.end-s.start)}" data-track-index="${1+i%2}" data-layout-allow-overflow data-layout-allow-overlap><div id="w-${s.id}" class="page">\n    ${s.items.map(item).join('')}\n  </div></div>`).join('\n');
const len=JSON.parse(fs.readFileSync(__dirname+'/sfx.json')), o=t=>t>19.8?t-.55:t; const cues=[['wind',0,.35],['zoom_whoosh',0,.2],['impact',.4,.32],['whoosh',2.4,.16],['pop',2.92,.25],['whoosh',4.1,.14],['bass_impact',6.82,.3],['zoom_whoosh',7.3,.32],['reveal',9.95,.2],
 ['whoosh',11.95,.16],['pop',13.1,.3],['metallic_riser',14.75,.12],['impact',17.5,.3],['bass_impact',o(21.6),.32],['whoosh',o(22.5),.14],['pop',o(25.95),.2],['whoosh',o(26.8),.18],['pop',o(27.75),.25],['pop',o(28.06),.25],['impact',o(28.4),.28],['whoosh',o(28.7),.14],['pop',o(30.36),.32],['pop',o(31.36),.32],['zoom_whoosh',o(32.5),.18],['pop',o(32.65),.28],
 ['bass_impact',o(33.55),.25],['pop',o(33.75),.18],['pop',o(34.2),.18],['impact',o(34.1),.2],['bass_impact',o(38.32),.3],['whoosh',o(39),.14],['whoosh',o(39.75),.14],['impact',o(41.05),.38],['reveal',o(41.5),.16],['whoosh',o(42.35),.14],['pop',o(43.75),.25],['whoosh',o(44.45),.14],['impact',o(45.15),.26],['zoom_whoosh',o(47.2),.16],
 ['bass_impact',o(50.22),.32],['pop',o(52.7),.26],['pop',o(53.65),.26],['pop',o(54.4),.26],['whoosh',o(55.4),.16],['reveal',o(57.2),.16],...[...Array(13)].map((_,i)=>['pop',o(58.12)+i*.112,.16]),['bass_impact',o(60.05),.3],['whoosh',o(61.3),.16],['bass_impact',o(61.75),.24],['reveal',o(62.95),.22],['metallic_riser',o(66.9),.1],['impact',o(68.6),.36],['bass_impact',o(68.95),.3],['bass_impact',o(70.5),.26],['zoom_whoosh',o(72.4),.26],['reveal',o(72.6),.2],['whoosh',o(74.2),.14],['reveal',o(76.6),.12],
 ['whoosh',o(77.7),.14],['impact',o(78.7),.26],['pop',o(81.9),.26],['whoosh',o(83.85),.14],['pop',o(84.25),.24],['pop',o(84.6),.24],['pop',o(85.15),.24],['pop',o(85.55),.24],['reveal',o(90.4),.16],['zoom_whoosh',o(94.2),.2],['impact',o(94.5),.26],['whoosh',o(94.75),.14],...[...Array(8)].map((_,i)=>['pop',o(95.3)+i*.24,.12]),['pop',o(97.65),.28],['whoosh',o(98.95),.16],['whoosh',o(99.35),.12],['whoosh',o(99.7),.12],['zoom_whoosh',o(100.9),.3],['bass_impact',o(101.6),.28]];
const lanes=[]; const audio = [['voice',0,1,D]].concat(cues).map(([f,s,v],i)=>{ const d=Math.min(f=='voice'?D-.8:len[f],D-s); let L=lanes.findIndex(e=>e<=s); if (L<0) L=lanes.length; lanes[L]=s+d+.01; return `  <audio id="a${i}-${f}" src="assets/${f=='voice'?'':'sfx/'}${f}.wav" data-start="${n(s)}" data-duration="${n(d)}" data-volume="${v}" data-track-index="${10+L}"></audio>`; }).join('\n');
fs.writeFileSync(__dirname+'/index.html',`<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>Gowda 13 day flag</title>
<style>
@font-face{font-family:Slab;src:url(assets/fonts/alfa-slab-one-latin-400-normal.woff2)}
@font-face{font-family:Baloo;src:url(assets/fonts/baloo-tamma-2-latin-800-normal.woff2)}
html,body{margin:0;background:#1C1A24}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#1C1A24}
.scene,.live,.page,#overlay{position:absolute;inset:0}
.scene{overflow:hidden}.page{overflow:hidden;background:#1C1A24;box-shadow:0 0 50px #000}
.page img{position:absolute;display:block}
.l{transform-origin:540px 1000px}
.full{position:absolute;left:0;top:0;width:1080px;height:1920px}
svg{display:block}
</style></head>
<body>
<svg width="0" height="0" style="position:absolute"><defs id="defs"></defs></svg>
<div id="root" data-composition-id="main" data-start="0" data-duration="${D}" data-width="1080" data-height="1920">
${scenes}
  <div id="overlay" class="clip" data-start="0" data-duration="${D}" data-track-index="3" data-layout-allow-overflow data-layout-allow-overlap>
    <div id="wipe" class="live"></div>
    <img class="full" alt="" src="assets/sprites/grain.png" style="mix-blend-mode:overlay"><img class="full" alt="" src="assets/sprites/fibre.png" style="mix-blend-mode:soft-light">
    <div id="caps" class="live"></div><div id="ill" class="live"></div>
  </div>
  <img id="keep1" alt="" src="assets/sprites/katteN.png" style="position:absolute;left:-3000px"><img id="keep2" alt="" src="assets/sprites/katteD.png" style="position:absolute;left:-3000px">
${audio}
</div>
<script src="assets/gsap.min.js"></script><script src="kit.js"></script><script src="timing.js"></script><script src="reel.js"></script><script src="scenes.js"></script>
<script>
document.getElementById('defs').innerHTML = K.defs + '<filter id="blur3"><feGaussianBlur stdDeviation="4"/></filter>';
document.getElementById('ill').innerHTML = '<svg width="1080" height="1920">'+K.illus+'</svg>';
const clock = { v:0, get t(){ return this.v; }, set t(x){ this.v = x; drawReel(x); } };
const tl = gsap.timeline({ paused:true });
tl.fromTo(clock, { t:0 }, { t:${D}, duration:${D}, ease:'none' }, 0);
window.__timelines = window.__timelines || {}; window.__timelines['main'] = tl; drawReel(0);
</script>
</body></html>
`); console.log(S.length,'scenes',S.map(s=>s.id+'@'+s.at.toFixed(1)).join(' '));
