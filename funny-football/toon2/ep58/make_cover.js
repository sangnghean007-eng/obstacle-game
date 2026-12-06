// Ep58 cover (v2): the MEME FRAME: the BOO-WIND storm blowing Bruno, Cunha and Pochettino into the tunnel. Hook card on top.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.resolve(__dirname, 'scene.html') + '?render'); await p.evaluate(() => window.CAST_READY || null);
  await p.evaluate((ct) => { const t = ct || T.RUN + 1.15; window.NO_HUD = true; render(t); ctx.setTransform(1, 0, 0, 1, 0, 0);
    card('They booed. Then… 🤫', 540, 110, 74, { bg: '#fff3b0', rot: -0.03 }); card('1 WIN. STILL 18th?', 540, 1810, 66, { bg: '#ffd23f', rot: 0.02 }); }, +(process.env.CT || 0));
  await p.screenshot({ path: process.argv[2] || path.resolve(__dirname, 'cover.jpg'), type: 'jpeg', quality: 92 }); await b.close(); })();
