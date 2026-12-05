// Ep57 cover: the MEME FRAME: Pochettino blown back by the "GLAZERS OUT" chant wave in front of the bus. Hook card at the bottom.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.resolve(__dirname, 'scene.html') + '?render'); await p.evaluate(() => window.CAST_READY || null);
  await p.evaluate(() => { const t = T.wave + 0.35; render(t); ctx.setTransform(1, 0, 0, 1, 0, 0);
    card('Bus blocked 95 min… then 3–1 😳', 540, 1500, 66, { bg: '#fff3b0', rot: -0.03 }); });
  await p.screenshot({ path: process.argv[2] || path.resolve(__dirname, 'cover.jpg'), type: 'jpeg', quality: 92 }); await b.close(); })();
