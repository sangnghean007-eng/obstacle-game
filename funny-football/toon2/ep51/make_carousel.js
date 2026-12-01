// Ep51 carousel: one still per era (window.CAROUSEL), 1080×1350 (4:5 for Instagram/Facebook) + 1080×1920 originals, Soccer 365 badge top-left
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.resolve(__dirname, 'scene.html') + '?render'); await p.evaluate(() => window.CAST_READY || null);
  const times = await p.evaluate(() => window.CAROUSEL); const logo = 'data:image/png;base64,' + fs.readFileSync(path.resolve(__dirname, '../brand/out/watermark-160.png')).toString('base64');
  await p.evaluate(src => new Promise(r => { window.__LOGO = new Image(); window.__LOGO.onload = r; window.__LOGO.src = src; }), logo);
  const out = path.resolve(__dirname, 'release/carousel'); let i = 0;
  for (const t of times) { i++; await p.evaluate(t => { render(t); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(window.__LOGO, 28, 28, 150, 150); }, t);
    const n = String(i).padStart(2, '0'); await p.screenshot({ path: `${out}/${n}-9x16.jpg`, type: 'jpeg', quality: 92 });
    await p.screenshot({ path: `${out}/${n}-4x5.jpg`, type: 'jpeg', quality: 92, clip: { x: 0, y: 285, width: 1080, height: 1350 } }); console.log(n, t); }
  await b.close(); })();
