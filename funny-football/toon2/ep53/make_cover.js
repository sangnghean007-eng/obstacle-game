// Ep53 cover: the sad six of United legends standing in the flood, one Newcastle man grinning in his dinghy with two HAPPY stickers. Hook card on top.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.resolve(__dirname, 'scene.html') + '?render'); await p.evaluate(() => window.CAST_READY || null);
  await p.evaluate(() => { window.NO_HUD = true; const t = T.barnes + 0.5; render(t); ctx.setTransform(1, 0, 0, 1, 0, 0); tally(t);
    card('Man Utd legends: happy or sad?', 540, 300, 74, { bg: '#fff3b0', rot: -0.03 }); stamp('3 DEFEATS IN A ROW', 540, 1580, 92, 1, '#c0281c', { rot: -0.05 });
    ctx.font = '600 24px Inter'; ctx.fillStyle = 'rgba(255,255,255,.85)'; ctx.textAlign = 'left'; ctx.textBaseline = 'alphabetic'; ctx.fillText('Cartoon parody', 40, 1890); });
  await p.screenshot({ path: process.argv[2] || path.resolve(__dirname, 'cover.jpg'), type: 'jpeg', quality: 92 }); await b.close(); })();
