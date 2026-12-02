// Ep54 cover: the MEME FRAME — blue Ronaldo in the ice bath, icicle nose, THAT'S MY SON foam finger up, the coach beside him, meter at MAX. Hook card on top.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.resolve(__dirname, 'scene.html') + '?render'); await p.evaluate(() => window.CAST_READY || null);
  await p.evaluate(() => { window.NO_HUD = true; const t = T.finger + 0.4; render(t); ctx.setTransform(1, 0, 0, 1, 0, 0); meter(t);
    card('Dad Mode: MAX 😳', 540, 330, 96, { bg: '#fff3b0', rot: -0.03 }); stamp('ICE BATH. NOW.', 540, 1560, 96, 1, '#c0281c', { rot: -0.05 });
    ctx.font = '600 24px Inter'; ctx.fillStyle = 'rgba(255,255,255,.85)'; ctx.textAlign = 'left'; ctx.textBaseline = 'alphabetic'; ctx.fillText('Cartoon parody', 40, 1890); });
  await p.screenshot({ path: process.argv[2] || path.resolve(__dirname, 'cover.jpg'), type: 'jpeg', quality: 92 }); await b.close(); })();
