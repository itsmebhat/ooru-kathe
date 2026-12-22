const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const names = process.argv.slice(2).length ? process.argv.slice(2) : ['1-flag-opener','2-ramaiah-torchlight','3-prisoner-twist'];
  await Promise.all(names.map(async n => { const p = await b.newPage({ viewport:{ width:1080, height:1920 } }); p.on('pageerror', e => console.log(n, 'ERR', e.message)); await p.goto('file://'+__dirname+'/stills.html?f='+n); await p.evaluate(() => Promise.all([document.fonts.load('40px Slab'),document.fonts.load('40px Baloo')])); await p.screenshot({ path:`${__dirname}/stills/${n}.png` }); console.log(n); }));
  await b.close(); })();
