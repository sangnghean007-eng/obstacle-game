// Ep50 cover: the WHIFF — Vinícius' mega slap swishes under Jude's chin, 1.86 / 1.76 height chart lit behind. Stamp + card on top.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.resolve(__dirname, 'scene.html') + '?render'); await p.evaluate(() => window.CAST_READY || null);
  await p.evaluate(() => { window.NO_HUD = true; render(T.whiff + 0.05); ctx.setTransform(1, 0, 0, 1, 0, 0);
    card('THE PLANK 🪵', 540, 330, 92, { bg: '#fff3b0', rot: -0.03 }); stamp('WHIFF!', 560, 700, 150, 1, '#c0281c', { rot: -0.08 });
    card('1.76 m vs 1.86 m 📏', 540, 1660, 62, { bg: '#fffaf0', rot: 0.02 });
    ctx.font = '600 24px Inter'; ctx.fillStyle = 'rgba(255,255,255,.85)'; ctx.textAlign = 'left'; ctx.textBaseline = 'alphabetic'; ctx.fillText('Cartoon parody', 40, 1890); });
  await p.screenshot({ path: process.argv[2] || path.resolve(__dirname, 'cover.jpg'), type: 'jpeg', quality: 92 }); await b.close(); })();
