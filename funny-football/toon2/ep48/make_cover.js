// Ep48 cover: Bruno rocketing off the pitch with the sting welt swelling into "1", Wilson + the hive below. Stamp + card on top.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.resolve(__dirname, 'scene.html') + '?render'); await p.evaluate(() => window.CAST_READY || null);
  await p.evaluate(() => { window.NO_HUD = true; render(5.05); ctx.setTransform(1, 0, 0, 1, 0, 0); scorebug(T.END - 0.01); stamp("POKE THE HIVE 🐝", 540, 1500, 104, 1); card('Every sting = a goal. 0-4 😭', 540, 1680, 58, { bg: '#fff3b0' }); });
  await p.screenshot({ path: process.argv[2], type: 'jpeg', quality: 92 }); await b.close(); })();
