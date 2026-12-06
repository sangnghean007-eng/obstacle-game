// Ep58 cover: the MEME FRAME: the four SHHH faces (Bruno, Cunha, Pochettino, Dalot) silencing a booing Old Trafford. Hook card on top.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.resolve(__dirname, 'scene.html') + '?render'); await p.evaluate(() => window.CAST_READY || null);
  await p.evaluate(() => { const t = T.SH4 + 0.75; window.NO_HUD = true; render(t); ctx.setTransform(1, 0, 0, 1, 0, 0);
    card('They booed. Then… 🤫', 540, 110, 74, { bg: '#fff3b0', rot: -0.03 }); card('1 WIN. STILL 18th?', 540, 1810, 66, { bg: '#ffd23f', rot: 0.02 }); });
  await p.screenshot({ path: process.argv[2] || path.resolve(__dirname, 'cover.jpg'), type: 'jpeg', quality: 92 }); await b.close(); })();
