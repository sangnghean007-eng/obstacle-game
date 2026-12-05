// Ep56 v2 cover: the MEME FRAME — split screen: Ronaldo on top holding up a "0 / 10" scorecard, Messi below just landed from the 8 Ballon d'Or steps. Hook card on top.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.resolve(__dirname, 'scene.html') + '?render'); await p.evaluate(() => window.CAST_READY || null);
  await p.evaluate(() => { const t = T.card4 + 0.5; render(t); ctx.setTransform(1, 0, 0, 1, 0, 0);
    card('987 vs 937: "Come on up!" 🧱', 540, 960, 64, { bg: '#fff3b0', rot: -0.03 }); });
  await p.screenshot({ path: process.argv[2] || path.resolve(__dirname, 'cover.jpg'), type: 'jpeg', quality: 92 }); await b.close(); })();
