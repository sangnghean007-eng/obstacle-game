// Ep49 cover: the NO-BOT's first ever YES — Gyökeres in keeper kit, Maresca facepalming, green stamp. Stamp + card on top.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.resolve(__dirname, 'scene.html') + '?render'); await p.evaluate(() => window.CAST_READY || null);
  await p.evaluate(() => { window.NO_HUD = true; render(23.9); ctx.setTransform(1, 0, 0, 1, 0, 0); scorebug(T.END - 0.01);
    card('VAR: NO. NO. NO…', 540, 600, 66, { bg: '#ffd0d0', rot: -0.04 }); stamp('YES ✔ NATURAL!', 540, 1460, 100, 1, GREEN); card('"Natural position for a goalkeeper" 🧤', 540, 1680, 52, { bg: '#fff3b0' });
    ctx.font = '600 24px Inter'; ctx.fillStyle = 'rgba(255,255,255,.85)'; ctx.textAlign = 'left'; ctx.fillText('Cartoon parody', 40, 1890); });
  await p.screenshot({ path: process.argv[2] || path.resolve(__dirname, 'cover.jpg'), type: 'jpeg', quality: 92 }); await b.close(); })();
