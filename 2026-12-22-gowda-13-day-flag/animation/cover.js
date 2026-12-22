// Cover: the opener still with the cover words. Writes ../cover.jpg
const { chromium } = require('playwright'); const { execFileSync } = require('child_process');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport:{ width:1080, height:1920 } }); await p.goto('file://'+__dirname+'/stills.html?f=1-flag-opener');
  await p.evaluate(() => { const cap = K.caption, ti = K.title; const s = STILLS['1-flag-opener'](); document.body.innerHTML = s; const svg = document.querySelector('svg'); [...svg.children].filter(e => e.tagName=='text' || (e.tagName=='g' && /^13 DAYS$|^13 DAYS13 DAYS$/.test(e.textContent))).forEach(e => e.remove());
    const g = document.createElementNS('http://www.w3.org/2000/svg','g'); g.innerHTML = ti(540,470,'13 DAYS',206,{edge:'#7d2a1c',sw:24}) + ti(540,1430,'WITHOUT',150,{c:K.C.tur,edge:'#5a1d14',sw:21}) + ti(540,1560,'THE BRITISH',118,{edge:'#5a1d14',sw:19}); svg.appendChild(g);
    const l = [...svg.querySelectorAll('g')].find(e => e.textContent=='as we imagine him' && e.getAttribute('transform')); l.setAttribute('transform','translate(720 1640)'); return Promise.all([document.fonts.load('40px Slab'),document.fonts.load('40px Baloo')]); });
  await p.screenshot({ path:'/tmp/cover.png' }); await b.close(); execFileSync('ffmpeg',['-v','error','-y','-i','/tmp/cover.png','-q:v','2',__dirname+'/../cover.jpg']); })();
