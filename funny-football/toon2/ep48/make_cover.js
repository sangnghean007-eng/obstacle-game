// Ep48 cover: the swarm chasing United off their own pitch, 0-4
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.resolve(__dirname, 'scene.html') + '?render'); await p.evaluate(() => window.CAST_READY || null);
  await p.evaluate(() => { window.NO_HUD = true; render(3.7); ctx.setTransform(1, 0, 0, 1, 0, 0); stamp('POKE THE HIVE? 🪵🐝', 540, 1500, 96, 1); card('"Easy home game"… 0-4 😭', 540, 1700, 56, { bg: '#fff3b0' }); });
  await p.screenshot({ path: process.argv[2], type: 'jpeg', quality: 92 }); await b.close(); })();
