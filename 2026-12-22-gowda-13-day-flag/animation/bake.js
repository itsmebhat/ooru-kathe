// Bakes layers to transparent PNGs (1.25x so camera pushes stay sharp) plus the paper grain.
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const open = async () => { const p = await b.newPage({ deviceScaleFactor:1.25 }); p.on('pageerror', e => console.log('ERR', e.message)); await p.goto('file://'+__dirname+'/bake.html'); return p; };
  const p0 = await open(); const names = await p0.evaluate(() => Object.keys(LAYERS)); const only = process.argv.slice(2); const q = names.filter(n => !only.length || only.includes(n)); const boxes = {};
  const work = async p => { let n; while ((n = q.shift())) { const [w,h] = await p.evaluate(n => { const [x,y,w,h,s] = LAYERS[n]; document.body.innerHTML = `<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="${x} ${y} ${w} ${h}"><defs>${K.defs}</defs>${s}</svg>`; return [w,h]; }, n); await p.setViewportSize({ width:w, height:h }); await p.screenshot({ path:`${__dirname}/assets/sprites/${n}.png`, omitBackground:true }); } };
  await Promise.all([p0, await open(), await open()].map(work));
  const p = await b.newPage({ viewport:{ width:1080, height:1920 } }); await p.goto('file://'+__dirname+'/bake.html');
  await p.evaluate(() => document.body.innerHTML = `<svg width="1080" height="1920"><defs>${K.defs}</defs><rect width="1080" height="1920" filter="url(#grainF)" opacity=".34"/></svg>`); await p.screenshot({ path:__dirname+'/assets/sprites/grain.png', omitBackground:true });
  await p.evaluate(() => document.body.innerHTML = `<svg width="1080" height="1920"><defs>${K.defs}</defs><rect width="1080" height="1920" filter="url(#fibreF)" opacity=".2"/></svg>`); await p.screenshot({ path:__dirname+'/assets/sprites/fibre.png', omitBackground:true });
  await b.close(); })();
